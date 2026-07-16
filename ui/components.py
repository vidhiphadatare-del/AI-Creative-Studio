"""
UI Components

Author: Vidhi
Project: AI Creative Studio
"""

import gradio as gr


def create_input_components():
    """
    Creates all input widgets for AI Creative Studio.
    """

    # ==========================================================
    # Prompt
    # ==========================================================

    gr.Markdown("## 📝 Prompt")

    prompt = gr.Textbox(
        label="Describe Your Image",
        placeholder="Example: A futuristic cyberpunk city at sunset",
        lines=4,
    )

    negative_prompt = gr.Textbox(
        label="Negative Prompt",
        placeholder="blurry, watermark, low quality, distorted",
        lines=2,
    )

    # ==========================================================
    # Style
    # ==========================================================

    gr.Markdown("## 🎨 Style")

    style = gr.Dropdown(
        label="Choose Style",
        choices=[
            "Realistic",
            "Anime",
            "Fantasy",
            "Digital Art",
            "Cyberpunk",
            "Oil Painting",
            "Watercolor",
            "Sketch",
            "3D Render",
            "Pixel Art",
        ],
        value="Realistic",
    )

    # ==========================================================
    # Advanced Settings
    # ==========================================================

    with gr.Accordion("⚙ Advanced Generation Settings", open=False):

        with gr.Row():

            width = gr.Dropdown(
                label="Width",
                choices=[256, 512, 768],
                value=512,
            )

            height = gr.Dropdown(
                label="Height",
                choices=[256, 512, 768],
                value=512,
            )

        steps = gr.Slider(
            minimum=10,
            maximum=50,
            value=30,
            step=1,
            label="Inference Steps",
        )

        guidance = gr.Slider(
            minimum=1,
            maximum=15,
            value=7.5,
            step=0.5,
            label="Guidance Scale",
        )

        seed = gr.Number(
            label="Seed (Optional)",
            precision=0,
            value=None,
        )

    # ==========================================================
    # Return Components
    # ==========================================================

    return (
        prompt,
        negative_prompt,
        style,
        width,
        height,
        steps,
        guidance,
        seed,
    )