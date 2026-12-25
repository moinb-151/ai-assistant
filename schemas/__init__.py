from schemas.responses import CalculationResponse, WeatherResponse, WikipediaResponse

SCHEMA_REGISTRY = {
    "get_weather": WeatherResponse,
    "calculate": CalculationResponse,
    "search_wikipedia": WikipediaResponse,
}
