# 🎨 AI Creative Studio

A professional AI-powered image generation application built using **Stable Diffusion**, **Hugging Face Diffusers**, **PyTorch**, and **Gradio**.

Generate high-quality AI artwork with customizable prompts, multiple artistic styles, prompt enhancement, image history, and a modern user interface.

---

## 📌 Features

- 🎨 AI Image Generation using Stable Diffusion
- ✨ Prompt Enhancement Assistant
- 🎲 Random Prompt Generator
- 🖌 Multiple Art Styles
- 🚫 Negative Prompt Support
- 📏 Adjustable Image Resolution
- ⚙ Adjustable Inference Steps
- 🎯 Adjustable Guidance Scale
- 🎲 Custom Seed Support
- 🖼 Recent Creations Gallery
- 📜 Prompt History
- ℹ Generation Details Panel
- ⬇ Download Generated Images
- 🌙 Modern Dark Theme
- 📱 Clean and Responsive User Interface

---

## 🛠 Technologies Used

### Programming Language
- Python 3.10

### AI & Machine Learning
- Stable Diffusion
- Hugging Face Diffusers
- PyTorch
- Transformers

### User Interface
- Gradio 6

### Image Processing
- Pillow

### Utilities
- JSON
- OS
- Datetime

---

## 📂 Project Structure

```text
AI-Creative-Studio/
│
├── models/
│   └── stable_diffusion.py
│
├── services/
│   └── image_generator.py
│
├── ui/
│   ├── components.py
│   ├── details.py
│   ├── events.py
│   ├── gallery.py
│   ├── history_panel.py
│   ├── interface.py
│   ├── layout.py
│   ├── style.css
│   └── theme.py
│
├── utils/
│   ├── history_manager.py
│   └── prompt_assistant.py
│
├── outputs/
│   ├── generated_images/
│   └── history/
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Creative-Studio.git
```

### 2. Open the Project

```bash
cd AI-Creative-Studio
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m ui.interface
```

---

## 🎨 How to Use

1. Enter a prompt describing the image you want to generate.
2. (Optional) Add a negative prompt.
3. Choose an art style.
4. Adjust generation settings if required.
5. Click **Generate Artwork**.
6. Download the generated image or view it in the Recent Creations gallery.

---

## 📸 Screenshots

### Home Screen

> Add `screenshots/home.png`

### Generated Image

> Add `screenshots/generated-image.png`

### Recent Creations

> Add `screenshots/gallery.png`

### Prompt History

> Add `screenshots/history.png`

---

## 🔮 Future Improvements

- Support for additional Stable Diffusion models
- Image-to-Image generation
- Inpainting and Outpainting
- Batch image generation
- Advanced prompt templates
- Cloud deployment

---

## 👩‍💻 Author

**Vidhi Phadatare**

Computer Science Engineering Student

AI & Machine Learning Enthusiast

---

## 📄 License

This project is licensed under the MIT License.