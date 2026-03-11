import re


def format_note(text: str):

    if not isinstance(text, str):
        return ""

    # Convert Windows line breaks
    text = text.replace("\r\n", "\n")

    # Remove trailing spaces before newline
    text = re.sub(r"[ \t]+\n", "\n", text)

    # Collapse excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()