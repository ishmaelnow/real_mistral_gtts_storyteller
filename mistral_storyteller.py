# mistral_storyteller.py
# Logic for generating stories using Mistral API instead of OpenAI.
# This file mirrors storyteller.py but uses plain HTTP requests to Mistral.

import os
import requests
from dotenv import load_dotenv

# --------------------------------------------------------
# 🔐 Load environment variables
# --------------------------------------------------------
load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
MISTRAL_MODEL = os.getenv("MISTRAL_MODEL", "mistral-small")
MISTRAL_ENDPOINT = os.getenv(
    "MISTRAL_ENDPOINT",
    "https://api.mistral.ai/v1/chat/completions",
)

if not MISTRAL_API_KEY:
    raise ValueError("MISTRAL_API_KEY is missing. Please add it to your .env file.")

print(f"[mistral_storyteller] Using Mistral model: {MISTRAL_MODEL}")


# --------------------------------------------------------
# 🧠 Story generation with Mistral
# --------------------------------------------------------
def generate_story_from_idea_mistral(
    idea: str,
    style: str = "romantic",
    length: str = "medium",
) -> str:
    """
    Use Mistral's chat/completions API to generate a story.
    This is similar in spirit to generate_story_from_idea() in storyteller.py.
    """

    # Build the prompt in simple English
    prompt = (
        f"Write a {length} {style} story for an adult beginner programmer.\n"
        f"Story idea: {idea}\n"
        "Use simple, clear language and keep it engaging."
    )

    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MISTRAL_MODEL,
        "messages": [
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.8,
    }

    print("[mistral_storyteller] Sending request to Mistral...")
    response = requests.post(MISTRAL_ENDPOINT, json=payload, headers=headers)
    response.raise_for_status()  # will raise if HTTP status is 4xx/5xx

    data = response.json()

    # Mistral's response format is similar to OpenAI chat:
    # { "choices": [ { "message": { "content": "...." } } ] }
    story_text = data["choices"][0]["message"]["content"]
    return story_text.strip()
