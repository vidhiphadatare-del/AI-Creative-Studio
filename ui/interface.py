"""
Main Interface

Author: Vidhi
Project: AI Creative Studio
"""

from models.stable_diffusion import StableDiffusionModel
from services.image_generator import ImageGenerator
from ui.layout import create_layout
from ui.theme import custom_theme


def main():

    print("Loading Stable Diffusion model...")

    model = StableDiffusionModel()
    model.load_model()

    generator = ImageGenerator(model.pipeline)

    print("Model loaded successfully!")

    demo = create_layout(generator)

    demo.launch(
        theme=custom_theme,
        css=open("ui/style.css", encoding="utf-8").read(),
    )


if __name__ == "__main__":
    main()