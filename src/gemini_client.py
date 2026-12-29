import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

# Initialize Gemini client
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=30000
    )
)

# Primary and fallback models
MODELS = [
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash-lite",
    "gemini-3.5-flash-lite"
]


def generate_response(prompt):

    last_error = None

    for model in MODELS:

        try:

            print(f"Trying model: {model}", flush=True)

            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            if response.text:
                return response.text

            raise ValueError("Empty model response")

        except Exception as error:

            last_error = error

            print(f"Model failed: {model}")
            print(error)

    raise RuntimeError(
        f"All Gemini models failed: {last_error}"
    )


if __name__ == "__main__":

    try:

        answer = generate_response(
            "Explain artificial intelligence in two sentences."
        )

        print("\nGemini connected successfully!")
        print(answer)

    except Exception as error:

        print("Gemini API Error:", error)