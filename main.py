from google.genai import Client

from agent import Agent
from config import GEMINI_API_KEY

client = Client(api_key=GEMINI_API_KEY)


def main() -> None:
    agent = Agent(client)

    while True:
        try:
            user_query = input("\nYou: ").strip()

            if user_query.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break

            if not user_query:
                continue

            response = agent.run(user_query)

            print(f"\n🤖: {response}")

        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
