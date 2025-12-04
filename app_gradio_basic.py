# app_gradio_basic.py
# Simple web UI for your storyteller using Gradio.
# Run with:  python app_gradio_basic.py

import gradio as gr
from storyteller import generate_story_from_idea, text_to_speech


def generate_story_and_audio(idea, style, length):
    if not idea:
        return "Please enter a story idea.", None

    # 1) Get story text from the LLM
    story = generate_story_from_idea(idea, style=style, length=length)

    # 2) Convert to speech (overwrite same file each time)
    audio_file = text_to_speech(story, filename="story_gradio.mp3")

    return story, audio_file


def build_interface():
    with gr.Blocks(title="Storyteller") as demo:
        gr.Markdown("# 🎧 Multimodal Storyteller\nEnter an idea and get a story + audio.")

        with gr.Row():
            idea = gr.Textbox(
                label="Story Idea",
                placeholder="e.g., a brave taxi driver in New York",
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

        generate_button = gr.Button("Generate Story & Audio")

        story_output = gr.Textbox(
            label="Generated Story",
            lines=10,
        )
        audio_output = gr.Audio(
            label="Story Audio",
            type="filepath",
        )

        generate_button.click(
            fn=generate_story_and_audio,
            inputs=[idea, style, length],
            outputs=[story_output, audio_output],
        )

    return demo


if __name__ == "__main__":
    demo = build_interface()
    demo.launch()
