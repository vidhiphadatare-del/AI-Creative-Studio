from utils.history_manager import (
    save_generation,
    load_history,
)

save_generation(

    prompt="A tiger",

    negative_prompt="",

    style="Realistic",

    image_path="outputs/generated_images/test.png",

    width=512,

    height=512,

    steps=30,

    guidance=7.5,

)

history = load_history()

print(history)