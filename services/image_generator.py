"""
Image Generator Service

Author: Vidhi
Project: AI Creative Studio

Responsibilities:
1. Generate images from text prompts.
2. Save generated images.
3. Return the saved image path.
"""

from datetime import datetime
from pathlib import Path


class ImageGenerator:
    """
    Handles image generation using a loaded Stable Diffusion pipeline.
    """

    def __init__(self, pipeline):
        """
        Initialize the image generator.

        Args:
            pipeline: Loaded Stable Diffusion pipeline.
        """
        self.pipeline = pipeline

        # Output folder
        self.output_dir = Path("outputs/generated_images")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_image(
        self,
        prompt: str,
        negative_prompt: str = "",
        width: int = 512,
        height: int = 512,
        num_inference_steps: int = 30,
        guidance_scale: float = 7.5,
        seed: int = None,
    ):
        """
        Generate an image from a text prompt.

        Args:
            prompt: Positive prompt.
            negative_prompt: Things to avoid.
            width: Image width.
            height: Image height.
            num_inference_steps: Number of diffusion steps.
            guidance_scale: Prompt guidance strength.
            seed: Random seed (optional).

        Returns:
            str: Saved image path.
        """

        # Create generator (for reproducible images)
        generator = None

        if seed is not None:
            import torch

            generator = torch.Generator(device=self.pipeline.device).manual_seed(seed)

        # Generate image
        result = self.pipeline(
            prompt=prompt,
            negative_prompt=negative_prompt,
            width=width,
            height=height,
            num_inference_steps=num_inference_steps,
            guidance_scale=guidance_scale,
            generator=generator,
        )

        image = result.images[0]

        # Create unique filename
        filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

        image_path = self.output_dir / filename

        # Save image
        image.save(image_path)

        print(f"Image saved to: {image_path}")

        return str(image_path)