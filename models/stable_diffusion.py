import torch
from diffusers import StableDiffusionPipeline


class StableDiffusionModel:

    def __init__(self):

        self.model_name = "runwayml/stable-diffusion-v1-5"
        self.device = "cpu"
        self.pipeline = None


    def load_model(self):

        if self.pipeline is not None:
            return self.pipeline

        print("Loading Stable Diffusion model...")

        self.pipeline = StableDiffusionPipeline.from_pretrained(
            self.model_name,
            torch_dtype=torch.float32
        )

        self.pipeline.to(self.device)

        print("Model loaded successfully!")

        return self.pipeline