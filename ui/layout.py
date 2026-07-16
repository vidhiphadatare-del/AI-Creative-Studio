"""
UI Layout

Author: Vidhi
Project: AI Creative Studio
"""

import gradio as gr

from ui.components import create_input_components
from ui.events import (
    generate_image,
    enhance_prompt_text,
    surprise_prompt,
)

from ui.gallery import load_gallery
from ui.history_panel import get_history_text
from ui.details import format_generation_details


def create_layout(generator):

    with gr.Blocks(
        title="AI Creative Studio",
    ) as demo:

        # =====================================================
        # HEADER
        # =====================================================

        gr.HTML(
            """
            <div style="
                background: linear-gradient(135deg,#4f46e5,#7c3aed,#9333ea);
                padding:30px;
                border-radius:18px;
                text-align:center;
                margin-bottom:20px;
                box-shadow:0 10px 25px rgba(0,0,0,.35);
            ">

                <h1 style="
                    color:white;
                    font-size:40px;
                    margin-bottom:10px;
                ">
                    🎨 AI Creative Studio
                </h1>

                <p style="
                    color:#e2e8f0;
                    font-size:18px;
                ">
                    Generate Professional AI Artwork using Stable Diffusion
                </p>

            </div>
            """
        )

        # =====================================================
        # BODY
        # =====================================================

        with gr.Row(equal_height=True):

            # =================================================
            # LEFT PANEL
            # =================================================

            with gr.Column(scale=1):

                (
                    prompt,
                    negative_prompt,
                    style,
                    width,
                    height,
                    steps,
                    guidance,
                    seed,
                ) = create_input_components()

                gr.Markdown("## ✨ AI Tools")

                with gr.Row():

                    enhance_btn = gr.Button(
                        "✨ Enhance Prompt",
                        scale=1,
                    )

                    surprise_btn = gr.Button(
                        "🎲 Surprise Me",
                        scale=1,
                    )

                generate_btn = gr.Button(
                    "🚀 Generate Artwork",
                    variant="primary",
                    size="lg",
                )

            # =================================================
            # RIGHT PANEL
            # =================================================

            with gr.Column(scale=1):

                gr.Markdown("## 🖼 Generated Image")

                output = gr.Image(
                    type="filepath",
                    height=520,
                )

                download = gr.File(
                    label="⬇ Download Image",
                    interactive=False,
                )

                status = gr.Textbox(
                    label="Status",
                    interactive=False,
                )

                details = gr.Textbox(
                    label="ℹ Generation Details",
                    value=format_generation_details(
                        "Realistic",
                        512,
                        512,
                        30,
                        7.5,
                        None,
                    ),
                    lines=8,
                    interactive=False,
                )

                gr.Markdown("## 🖼 Recent Creations")

                gallery = gr.Gallery(
                    value=load_gallery(),
                    columns=4,
                    rows=2,
                    height=250,
                )

                gr.Markdown("## 📜 Prompt History")

                history = gr.Textbox(
                    value=get_history_text(),
                    lines=10,
                    interactive=False,
                )

        # =====================================================
        # EVENTS
        # =====================================================

        enhance_btn.click(
            fn=enhance_prompt_text,
            inputs=[
                prompt,
                style,
            ],
            outputs=prompt,
        )

        surprise_btn.click(
            fn=surprise_prompt,
            outputs=prompt,
        )

        generate_btn.click(
            fn=lambda *args: generate_image(generator, *args),
            inputs=[
                prompt,
                style,
                negative_prompt,
                width,
                height,
                steps,
                guidance,
                seed,
            ],
            outputs=[
                output,
                download,
                status,
                details,
                gallery,
                history,
            ],
        )

    return demo