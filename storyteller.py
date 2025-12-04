# storyteller.py
# All the "brain" logic lives here: LLM + gTTS.
# No user input or printing UI except status messages.

import os
from gtts import gTTS
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing. Please set it in your .env file.")

print(f"[storyteller] Using model: {OPENAI_MODEL}")

# 2. Create OpenAI client (shared by all functions)
client = OpenAI(api_key=OPENAI_API_KEY)


def generate_story_from_idea(
    idea: str,
    style: str = "romantic",
    length: str = "medium",
) -> str:
    """
    Use the LLM to generate a story from an idea + style + length.
    This is pure logic: no input()/print() here except status.
    """
    prompt = (
        f"Write a {length} {style} story for an adult beginner programmer.\n"
        f"Story idea: {idea}\n"
        "Use simple, clear language and keep it engaging."
    )

    print("✨ [storyteller] Asking OpenAI to write a story...")
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=prompt,
    )

    story_text = response.output[0].content[0].text
    return story_text.strip()


def text_to_speech(text: str, filename: str = "story.mp3") -> str:
    """
    Convert text to speech using gTTS and save as an MP3 file.
    """
    print("🔊 [storyteller] Converting story to speech with gTTS...")
    tts = gTTS(text=text, lang="en")
    tts.save(filename)
    return filename
