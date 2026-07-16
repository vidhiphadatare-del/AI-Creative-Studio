"""
Custom Theme

Author: Vidhi
Project: AI Creative Studio
"""

import gradio as gr

custom_theme = (
    gr.themes.Base(
        primary_hue="violet",
        secondary_hue="blue",
        neutral_hue="slate",
        font=[
            gr.themes.GoogleFont("Inter"),
            "Arial",
            "sans-serif",
        ],
    )
    .set(
        body_background_fill="#0b0f19",

        block_background_fill="#111827",

        block_border_width="1px",

        block_border_color="#374151",

        button_primary_background_fill="#7c3aed",

        button_primary_background_fill_hover="#9333ea",

        input_background_fill="#1f2937",

        input_border_color="#374151",

        block_label_text_color="#e5e7eb",
    )
)