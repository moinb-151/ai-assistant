from pydantic import BaseModel


class WeatherData(BaseModel):
    temperature: float
    feels_like: float
    condition: str
    humidity: int
    wind_speed: float
    precipitation: float
    pressure: float


class WeatherResponse(BaseModel):
    success: bool
    data: WeatherData | None = None
    error: str | None = None


class CalculationData(BaseModel):
    result: int | float


class CalculationResponse(BaseModel):
    success: bool
    data: CalculationData | None = None
    error: str | None = None


class WikipediaData(BaseModel):
    title: str
    summary: str
    url: str


class WikipediaResponse(BaseModel):
    success: bool
    data: WikipediaData | None = None
    error: str | None = None


class AgentResponse(BaseModel):
    answer: str
