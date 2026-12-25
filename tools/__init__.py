from tools.calculator import CALCULATOR_TOOL, calculate
from tools.weather import WEATHER_TOOL, get_weather
from tools.wikipedia import WIKIPEDIA_TOOL, search_wikipedia

TOOL_REGISTRY = {
    "get_weather": {
        "schema": WEATHER_TOOL,
        "function": get_weather,
    },
    "calculate": {
        "schema": CALCULATOR_TOOL,
        "function": calculate,
    },
    "search_wikipedia": {
        "schema": WIKIPEDIA_TOOL,
        "function": search_wikipedia,
    },
}


def get_tool_schemas() -> list[dict]:
    schemas = []

    for tool in TOOL_REGISTRY.values():
        schema = tool["schema"]

        if isinstance(schema, dict):
            schemas.append(schema)

    return schemas
