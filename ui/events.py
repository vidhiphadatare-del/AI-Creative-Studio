"""
UI Events

Author: Vidhi
Project: AI Creative Studio
"""

from utils.prompt_assistant import (
    enhance_prompt,
    get_random_prompt,
)

from utils.history_manager import save_generation
from ui.gallery import load_gallery
from ui.history_panel import get_history_text
from ui.details import format_generation_details


# ==========================================================
# Generate Image
# ==========================================================

def generate_image(
    generator,
    prompt,
    style,
    negative_prompt,
    width,
    height,
    steps,
    guidance,
    seed,
):

    # -----------------------------
    # Validate Prompt
    # -----------------------------

    if not prompt.strip():

        return (
            None,
            None,
            "❌ Please enter a prompt.",
            "",
            load_gallery(),
            get_history_text(),
        )

    # -----------------------------
    # Enhance Prompt
    # -----------------------------

    final_prompt = enhance_prompt(prompt, style)

    # -----------------------------
    # Generate Image
    # -----------------------------

    image_path = generator.generate_image(
        prompt=final_prompt,
        negative_prompt=negative_prompt,
        width=int(width),
        height=int(height),
        num_inference_steps=int(steps),
        guidance_scale=float(guidance),
        seed=int(seed) if seed else None,
    )

    # -----------------------------
    # Save History
    # -----------------------------

    save_generation(
        prompt=final_prompt,
        negative_prompt=negative_prompt,
        style=style,
        image_path=image_path,
        width=int(width),
        height=int(height),
        steps=int(steps),
        guidance=float(guidance),
    )

    # -----------------------------
    # Refresh Gallery
    # -----------------------------

    gallery = load_gallery()

    # -----------------------------
    # Generation Details
    # -----------------------------

    details = format_generation_details(
        style=style,
        width=width,
        height=height,
        steps=steps,
        guidance=guidance,
        seed=seed,
    )

    # -----------------------------
    # Return Outputs
    # -----------------------------

    return (
        image_path,
        image_path,
        "✅ Image generated successfully!",
        details,
        gallery,
        get_history_text(),
    )


# ==========================================================
# Enhance Prompt
# ==========================================================

def enhance_prompt_text(prompt, style):

    if not prompt.strip():
        return ""

    return enhance_prompt(prompt, style)


# ==========================================================
# Surprise Prompt
# ==========================================================

def surprise_prompt():

    return get_random_prompt()