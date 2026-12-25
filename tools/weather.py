import requests

from config import WEATHER_BASE_URL

WEATHER_TOOL = {
    "type": "function",
    "name": "get_weather",
    "description": "Gets the current weather for a city.",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The name of the city to get the weather for.",
            }
        },
        "required": ["city"],
    },
}


def get_weather(city: str) -> dict:
    url = f"{WEATHER_BASE_URL}/{city.lower()}?format=j1"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            return {
                "success": False,
                "error": f"Weather information not found for {city}.",
            }

        response.raise_for_status()

        weather_data = response.json()
        current = weather_data["current_condition"][0]

        return {
            "success": True,
            "data": {
                "temperature": current["temp_C"],
                "feels_like": current["FeelsLikeC"],
                "condition": current["weatherDesc"][0]["value"],
                "humidity": current["humidity"],
                "wind_speed": current["windspeedKmph"],
                "precipitation": current["precipMM"],
                "pressure": current["pressure"],
            },
        }

    except requests.Timeout:
        return {"success": False, "error": "Weather service request timed out."}

    except requests.ConnectionError:
        return {"success": False, "error": "Unable to connect to the weather service."}

    except requests.HTTPError:
        return {"success": False, "error": "Weather service returned an HTTP error."}

    except requests.RequestException:
        return {"success": False, "error": "An unexpected weather API error occurred."}

    except (ValueError, KeyError, IndexError, TypeError):
        return {
            "success": False,
            "error": "Weather service returned an invalid response.",
        }
