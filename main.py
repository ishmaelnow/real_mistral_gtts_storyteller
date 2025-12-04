# main.py
# Command-line interface (CLI) for the storyteller.

from storyteller import generate_story_from_idea, text_to_speech


def main():
    print("Welcome to the Mistral/gTTS Storyteller (using OpenAI for text).")
    print("Let's create a story together!\n")

    # Ask user for high-level controls (UI responsibility)
    style = input("Style (e.g., romantic, funny, horror, sci-fi): ")
    length = input("Length (short, medium, long): ")
    idea = input("Story idea (e.g., 'a brave taxi driver in New York'): ")

    # 1) Generate story using the logic file
    story = generate_story_from_idea(idea, style=style, length=length)

    print("\n===== STORY TEXT =====\n")
    print(story)
    print("\n======================\n")

    # 2) Convert story text to speech
    audio_file = text_to_speech(story)

    print(f"✅ Done! Your story audio is saved as: {audio_file}")
    print("You can play it with any media player.")


if __name__ == "__main__":
    main()
