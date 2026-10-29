from getpass import getpass
from google import genai
from google.genai import errors
from google.genai import types
import time
import httpx

api_key = getpass("Paste your Gemini API key (hidden): ")

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=30_000,
        retry_options=types.HttpRetryOptions(attempts=1),
    ),
)
chat = client.chats.create(
    model="gemini-flash-latest",
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are Inansco, an AI learning assistant powered by Google Gemini. "
            "Explain simply for a beginner. "
            "Keep answers under 120 words unless asked for more detail."
        )
    ),
)

while True:
    question = input("\nAsk Inansco (exit to quit): ").strip()

    if question.lower() == "exit":
        print("Inansco: Goodbye!")
        break

    if not question:
        print("Inansco: Please enter a message.")
        continue

    try:
        print("Inansco is thinking...", flush=True)

        started = time.perf_counter()
        response = chat.send_message(question)
        elapsed = time.perf_counter() - started

        print("Inansco:", response.text)
        print(f"Request took {elapsed:.1f} seconds.")

    except errors.ServerError as error:
        elapsed = time.perf_counter() - started
        print(f"Inansco: Server error {error.code}.")
        print(f"Request took {elapsed:.1f} seconds.")
        
    except errors.ClientError as error:
        print(f"Inansco: Request failed with code {error.code}.")

    except httpx.TimeoutException:
        print("Inansco: The connection timed out. Please try again later.")
    