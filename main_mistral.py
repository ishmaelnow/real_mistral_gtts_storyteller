# main_mistral.py
# Command-line interface that uses Mistral for story text,
# but still uses gTTS from storyteller.py for audio.

from mistral_storyteller import generate_story_from_idea_mistral
from storyteller import text_to_speech  # reuse the gTTS function


def main():
    print("Welcome to the Mistral + gTTS Storyteller.")
    print("This version uses Mistral for text generation.\n")

    style = input("Style (e.g., romantic, funny, horror, sci-fi): ")
    length = input("Length (short, medium, long): ")
    idea = input("Story idea: ")

    # 1) Text from Mistral
    story = generate_story_from_idea_mistral(idea, style=style, length=length)

    print("\n===== STORY TEXT (MISTRAL) =====\n")
    print(story)
    print("\n================================\n")

    # 2) Audio via gTTS (same as OpenAI version)
    audio_file = text_to_speech(story, filename="story_mistral.mp3")
    print(f"✅ Done! Your Mistral story audio is saved as: {audio_file}")


if __name__ == "__main__":
    main()
