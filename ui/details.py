"""
Generation Details

Author: Vidhi
Project: AI Creative Studio
"""


def format_generation_details(
    style,
    width,
    height,
    steps,
    guidance,
    seed,
):
    return f"""
🎨 Style        : {style}

📏 Resolution   : {width} × {height}

⚡ Steps        : {steps}

🎯 Guidance     : {guidance}

🎲 Seed         : {seed if seed else "Random"}

🤖 Model        : Stable Diffusion v1.5
"""