"""
AI Creative Studio

Main Application

Author: Vidhi
"""

from models.stable_diffusion import StableDiffusionModel
from services.image_generator import ImageGenerator


def main():
    print("=" * 50)
    print("AI Creative Studio")
    print("=" * 50)

    # Load model
    model = StableDiffusionModel()
    model.load_model()

    # Create image generator
    generator = ImageGenerator(model.pipeline)

    # Get prompt from user
    prompt = input("\nEnter your prompt: ")

    # Generate image
    image_path = generator.generate_image(
        prompt=prompt,
        negative_prompt="blurry, low quality, watermark"
    )

    print("\nImage generated successfully!")
    print(f"Saved at: {image_path}")


if __name__ == "__main__":
    main()