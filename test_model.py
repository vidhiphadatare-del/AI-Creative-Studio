from models.stable_diffusion import StableDiffusionModel


def main():
    model = StableDiffusionModel()
    model.load_model()

    print("\nModel Details")
    print("----------------------")
    print("Model Name :", model.model_name)
    print("Device     :", model.device)
    print("Pipeline    :", type(model.pipeline))


if __name__ == "__main__":
    main()