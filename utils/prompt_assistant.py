"""
Prompt Assistant

Author: Vidhi
Project: AI Creative Studio
"""

import random


# =====================================================
# Style Keywords
# =====================================================

STYLE_KEYWORDS = {

    "Realistic":
        "ultra realistic, photorealistic, DSLR, 8K, highly detailed, cinematic lighting",

    "Anime":
        "anime style, masterpiece, vibrant colors, studio quality",

    "Fantasy":
        "fantasy art, magical atmosphere, epic, cinematic",

    "Cyberpunk":
        "cyberpunk, neon lights, futuristic city, glowing reflections",

    "Oil Painting":
        "oil painting, textured brush strokes, museum quality",

    "Watercolor":
        "soft watercolor painting, artistic, beautiful colors",

    "Sketch":
        "pencil sketch, black and white, hand drawn",
}


# =====================================================
# Prompt Enhancement
# =====================================================

def enhance_prompt(prompt, style):

    keywords = STYLE_KEYWORDS.get(style, "")

    return f"{prompt}, {keywords}"


# =====================================================
# Random Prompt Generator
# =====================================================

PROMPTS = [

    "A futuristic city floating above the clouds",

    "A magical castle surrounded by dragons",

    "An astronaut riding a horse on Mars",

    "A panda drinking coffee in a cafe",

    "A luxury beach during sunset",

    "A cyberpunk motorcycle on a rainy street",

    "A majestic lion wearing golden armor",

    "A peaceful Japanese village during spring",

    "A fantasy elf standing inside an enchanted forest",

    "A futuristic sports car parked beside a waterfall",

]


def get_random_prompt():

    return random.choice(PROMPTS)