import math

CALCULATOR_TOOL = {
    "type": "function",
    "name": "calculate",
    "description": (
        "Performs arithmetic calculations between two numbers. "
        "Use this tool for mathematical calculations rather than "
        "calculating the result yourself. "
        "For percentages, convert the percentage to a decimal "
        "before multiplying. For example, 25% of 840 means "
        "840 multiplied by 0.25."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "a": {
                "type": "number",
                "description": "The first operand.",
            },
            "b": {
                "type": "number",
                "description": "The second operand.",
            },
            "operation": {
                "type": "string",
                "enum": [
                    "add",
                    "subtract",
                    "multiply",
                    "divide",
                    "power",
                    "modulo",
                ],
                "description": "The arithmetic operation to perform.",
            },
        },
        "required": ["a", "b", "operation"],
    },
}


def calculate(a: float, b: float, operation: str) -> dict:
    if not math.isfinite(a) or not math.isfinite(b):
        return {
            "success": False,
            "error": "Operands must be finite numbers.",
        }
    try:
        match operation:
            case "add":
                result = a + b
            case "subtract":
                result = a - b
            case "multiply":
                result = a * b
            case "divide":
                result = a / b
            case "power":
                result = a**b
            case "modulo":
                result = a % b
            case _:
                return {
                    "success": False,
                    "error": f"Unsupported operation: {operation}",
                }

        if isinstance(result, int) and result.bit_length() > 1024:
            return {
                "success": False,
                "error": "Calculation result is too large.",
            }

        if isinstance(result, float) and not math.isfinite(result):
            return {
                "success": False,
                "error": "Calculation result is too large.",
            }

        return {
            "success": True,
            "data": {
                "result": result,
            },
        }

    except ZeroDivisionError:
        return {
            "success": False,
            "error": "Cannot divide or perform modulo by zero.",
        }

    except OverflowError:
        return {
            "success": False,
            "error": "Result is too large to calculate.",
        }
