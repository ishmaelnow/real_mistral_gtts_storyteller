# app_gradio_dual_provider.py
# Gradio app that lets you choose between OpenAI and Mistral
# for story generation, then uses gTTS for audio.

import gradio as gr

from storyteller import generate_story_from_idea, text_to_speech
from mistral_storyteller import generate_story_from_idea_mistral


def generate_story_and_audio_dual(idea, style, length, provider):
    """
    Decide which LLM to use (OpenAI or Mistral),
    generate the story, then convert to audio.
    """
    if not idea:
        return "Please enter a story idea.", None

    try:
        # 1) Pick the LLM "brain"
        if provider == "Mistral":
            story = generate_story_from_idea_mistral(
                idea,
                style=style,
                length=length,
            )
            audio_filename = "story_mistral_gradio.mp3"
        else:  # default to OpenAI
            story = generate_story_from_idea(
                idea,
                style=style,
                length=length,
            )
            audio_filename = "story_openai_gradio.mp3"

        # 2) Convert story to speech (same gTTS for both)
        audio_file = text_to_speech(story, filename=audio_filename)

        return story, audio_file

    except Exception as e:
        # Show a readable error instead of crashing the UI
        return f"⚠️ Error while generating story: {e}", None


def build_interface():
    with gr.Blocks(title="Dual Provider Storyteller") as demo:
        gr.Markdown(
            """
            # 🤖🎧 Dual-Provider Multimodal Storyteller

            - Choose **OpenAI** or **Mistral** as the story brain  
            - Get the story as text **and** audio (gTTS)
            """
        )

        with gr.Row():
            idea = gr.Textbox(
                label="Story Idea",
                placeholder="e.g., a brave taxi driver who meets an alien",
            )

        with gr.Row():
            style = gr.Dropdown(
                ["romantic", "funny", "horror", "sci-fi"],
                value="romantic",
                label="Style",
            )
            length = gr.Dropdown(
                ["short", "medium", "long"],
                value="medium",
                label="Length",
            )
            provider = gr.Dropdown(
                ["OpenAI", "Mistral"],
                value="OpenAI",
                label="Model Provider",
            )

        generate_button = gr.Button("Generate Story & Audio")

        story_output = gr.Textbox(
            label="Generated Story",
            lines=12,
        )
        audio_output = gr.Audio(
            label="Story Audio",
            type="filepath",
        )

        generate_button.click(
            fn=generate_story_and_audio_dual,
            inputs=[idea, style, length, provider],
            outputs=[story_output, audio_output],
        )

    return demo


if __name__ == "__main__":
    demo = build_interface()
    demo.launch()
