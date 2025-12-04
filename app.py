# app.py
# Entry point for Hugging Face Spaces.
# It just builds the Gradio Blocks from your existing app file.

from app_gradio_music import build_interface
# If you want the dual-provider-only app instead, use:
# from app_gradio_dual_provider import build_interface

demo = build_interface()

if __name__ == "__main__":
    # This lets you still run it locally with: python app.py
    demo.launch()
