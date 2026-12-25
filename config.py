from decouple import config

GEMINI_API_KEY = config("GEMINI_API_KEY")
GEMINI_MODEL = config("GEMINI_MODEL", default="gemini-3.1-flash-lite")
WEATHER_BASE_URL = config("WEATHER_BASE_URL", default="https://wttr.in")
WIKIPEDIA_BASE_URL = config("WIKIPEDIA_BASE_URL", default="https://en.wikipedia.org")
