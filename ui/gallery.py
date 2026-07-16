"""
Gallery

Author: Vidhi
Project: AI Creative Studio
"""

import os
from utils.history_manager import load_history


def load_gallery(limit=12):
    """
    Returns the latest generated image paths.
    """

    history = load_history()

    images = []

    # Newest first
    for item in reversed(history):

        image_path = item.get("image_path", "")

        if image_path and os.path.exists(image_path):
            images.append(image_path)

        if len(images) >= limit:
            break

    return images