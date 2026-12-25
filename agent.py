import json

from google.genai import Client, errors
from google.genai.interactions import Interaction

from config import GEMINI_MODEL
from schemas import SCHEMA_REGISTRY
from schemas.responses import AgentResponse
from tools import TOOL_REGISTRY, get_tool_schemas


class Agent:
    def __init__(self, client: Client):
        self.client = client
        self.tools = get_tool_schemas()
        self.system_instruction = """
        You are a helpful AI assistant that uses tools when appropriate.

        Tool result handling:
        - Use successful tool results to answer the corresponding requests.
        - If a tool returns success=False, do not attempt to solve that
          operation independently.
        - Do not calculate, estimate, approximate, infer, or fabricate
          the result of a failed tool.
        - You are not obligated or expected to provide any answer
          for a tool failure.
        - When some tools succeed and others fail, answer only the
          successful parts of the request.
        - Do not contradict or override tool results.
        """

    def run(self, user_query: str) -> str:
        try:
            response = self.client.interactions.create(
                model=GEMINI_MODEL,
                input=user_query,
                tools=self.tools,
                system_instruction=self.system_instruction,
                stream=False,
            )
        except errors.APIError as e:
            raise RuntimeError(f"Gemini API error ({e.code}): {e.message}") from e

        if not isinstance(response, Interaction):
            raise TypeError("Expected a non-streaming Interaction")

        function_calls = [
            step for step in response.steps or [] if step.type == "function_call"
        ]

        if not function_calls:
            if response.output_text is None:
                raise ValueError("Gemini returned an empty response.")

            return response.output_text

        function_results = []
        tool_errors = []
        successful_operations = []

        for call in function_calls:
            tool = TOOL_REGISTRY.get(call.name)
            response_schema = SCHEMA_REGISTRY.get(call.name)

            if not tool or not response_schema:
                raise ValueError(f"Tool or response schema not registered: {call.name}")

            result = tool["function"](**call.arguments)  # ty: ignore

            validated_result = response_schema.model_validate(result)

            if validated_result.success:
                successful_operations.append(
                    {
                        "tool": call.name,
                        "arguments": call.arguments,
                        "result": validated_result.model_dump(mode="json"),
                    }
                )

                function_results.append(
                    {
                        "type": "function_result",
                        "name": call.name,
                        "call_id": call.id,
                        "result": validated_result.model_dump(mode="json"),
                    }
                )
            else:
                tool_errors.append(
                    f"{call.name}: {validated_result.error or 'Unknown tool error.'}"
                )
                continue

        if not successful_operations:
            return "I couldn't complete the request. " + "; ".join(tool_errors)

        try:
            if tool_errors:
                safe_input = json.dumps(
                    successful_operations,
                    ensure_ascii=False,
                )

                final_response = self.client.interactions.create(
                    model=GEMINI_MODEL,
                    input=(
                        "Summarize the following successfully completed tool "
                        "operations for the user. Use only the supplied results. "
                        "Do not infer or calculate anything beyond them.\n\n"
                        f"{safe_input}"
                    ),
                    system_instruction=(
                        "You summarize successful tool executions. "
                        "Only report information supported by the supplied results. "
                        "Do not attempt to complete any other operations."
                    ),
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": AgentResponse.model_json_schema(),
                    },
                    stream=False,
                )

            else:
                final_response = self.client.interactions.create(
                    model=GEMINI_MODEL,
                    previous_interaction_id=response.id,
                    input=function_results,
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": AgentResponse.model_json_schema(),
                    },
                    stream=False,
                )

        except errors.APIError as e:
            raise RuntimeError(f"Gemini API error ({e.code}): {e.message}") from e

        if not isinstance(final_response, Interaction):
            raise TypeError("Expected a non-streaming Interaction")

        if final_response.output_text is None:
            raise ValueError("Gemini returned an empty response.")

        validated_response = AgentResponse.model_validate_json(
            final_response.output_text
        )

        answer = validated_response.answer

        if tool_errors:
            error_message = "\n\nSome operations could not be completed:\n"
            error_message += "\n".join(f"- {error}" for error in tool_errors)

            answer += error_message

        return answer
