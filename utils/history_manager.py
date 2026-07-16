"""
History Manager

Author: Vidhi
Project: AI Creative Studio
"""

import json
import os
from datetime import datetime

# ==========================================================
# History File
# ==========================================================

HISTORY_FILE = "outputs/history/history.json"


# ==========================================================
# Load History
# ==========================================================

def load_history():
    """
    Load generation history.
    """

    os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


# ==========================================================
# Save Generation
# ==========================================================

def save_generation(
    prompt,
    negative_prompt,
    style,
    image_path,
    width,
    height,
    steps,
    guidance,
):
    """
    Save a generation to history.
    """

    history = load_history()

    record = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "style": style,
        "image_path": image_path,
        "width": width,
        "height": height,
        "steps": steps,
        "guidance": guidance,
        "favorite": False,
    }

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


# ==========================================================
# Clear History
# ==========================================================

def clear_history():
    """
    Delete all history.
    """

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)