"""
History Panel

Author: Vidhi
Project: AI Creative Studio
"""

from utils.history_manager import load_history


def get_history_text(limit=10):
    """
    Returns the latest prompts as formatted text.
    """

    history = load_history()

    if not history:
        return "No generations yet."

    lines = []

    for item in reversed(history[-limit:]):
        prompt = item.get("prompt", "")
        style = item.get("style", "")
        time = item.get("time", "")

        lines.append(
            f"🕒 {time}\n"
            f"🎨 {style}\n"
            f"📝 {prompt}\n"
            "-----------------------------"
        )

    return "\n".join(lines)