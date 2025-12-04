import os
from gtts import gTTS
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5.1-mini")

# 2. Create OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_story(prompt: str) -> str:
    """
    Use OpenAI text model to generate a story from a prompt.
    """
    print("✨ Asking OpenAI to write a story...")
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=f"Write a short, engaging story for an adult beginner programmer. Prompt: {prompt}",
    )

    # The Responses API returns output in 'output[0].content[0].text' (usually).
    story_text = response.output[0].content[0].text
    return story_text.strip()

def text_to_speech(text: str, filename: str = "story.mp3") -> str:
    """
    Use gTTS to convert text to an MP3 file.
    """
    print("🔊 Converting story to speech with gTTS...")
    tts = gTTS(text=text, lang="en")
    tts.save(filename)
    return filename

def main():
    print("Welcome to the Mistral/gTTS Storyteller (using OpenAI for text).")
    user_prompt = input("Enter a story idea (e.g., 'a brave taxi driver in New York'): ")

    # 1) Generate story with OpenAI
    story = generate_story(user_prompt)
    print("\n===== STORY TEXT =====\n")
    print(story)
    print("\n======================\n")

    # 2) Convert to speech with gTTS
    audio_file = text_to_speech(story)

    print(f"✅ Done! Your story audio is saved as: {audio_file}")
    print("You can play it with any media player.")

if __name__ == "__main__":
    main()
