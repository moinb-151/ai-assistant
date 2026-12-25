from urllib.parse import quote

import requests

from config import WIKIPEDIA_BASE_URL

WIKIPEDIA_TOOL = {
    "type": "function",
    "name": "search_wikipedia",
    "description": (
        "Searches Wikipedia for a topic and returns a relevant article "
        "with its summary and URL. Use this tool when the user asks "
        "for factual information that can be researched on Wikipedia."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The topic or subject to search for.",
            }
        },
        "required": ["query"],
    },
}


def search_wikipedia(query: str) -> dict:
    search_url = f"{WIKIPEDIA_BASE_URL}/w/rest.php/v1/search/page"

    headers = {"User-Agent": "AIAssistant/1.0 (educational project)"}

    try:
        search_response = requests.get(
            search_url,
            params={"q": query, "limit": 1},
            headers=headers,
            timeout=10,
        )
        search_response.raise_for_status()

        search_data = search_response.json()
        pages = search_data.get("pages", [])

        if not pages:
            return {
                "success": False,
                "error": f"No Wikipedia articles found for '{query}'.",
            }

        title = pages[0]["title"]

        summary_url = (
            f"{WIKIPEDIA_BASE_URL}/api/rest_v1/page/summary/{quote(title, safe='')}"
        )

        summary_response = requests.get(
            summary_url,
            headers=headers,
            timeout=10,
        )
        summary_response.raise_for_status()

        article = summary_response.json()

        return {
            "success": True,
            "data": {
                "title": article["title"],
                "summary": article["extract"],
                "url": article["content_urls"]["desktop"]["page"],
            },
        }

    except requests.Timeout:
        return {
            "success": False,
            "error": "Wikipedia request timed out.",
        }

    except requests.ConnectionError:
        return {
            "success": False,
            "error": "Unable to connect to Wikipedia.",
        }

    except requests.HTTPError as e:
        if e.response is not None:
            print("HTTP status:", e.response.status_code)
            print("Response:", e.response.text[:500])

            error_message = f"Wikipedia returned HTTP {e.response.status_code}."
        else:
            error_message = "Wikipedia returned an HTTP error."

        return {
            "success": False,
            "error": error_message,
        }

    except (requests.RequestException, ValueError, KeyError):
        return {
            "success": False,
            "error": "Unable to retrieve Wikipedia article information.",
        }
