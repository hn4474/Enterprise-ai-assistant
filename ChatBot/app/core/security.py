import html


MAX_MESSAGE_LENGTH = 4000  # server-side cap, independent of any client-side limit


def sanitize_input(raw_text: str) -> str:
    """Strip control characters and enforce a max length on user input."""
    if not raw_text:
        return ""

    # Remove control characters except newline/tab
    cleaned = "".join(ch for ch in raw_text if ch == "\n" or ch == "\t" or ord(ch) >= 32)
    cleaned = cleaned.strip()

    if len(cleaned) > MAX_MESSAGE_LENGTH:
        cleaned = cleaned[:MAX_MESSAGE_LENGTH]

    return cleaned


def escape_for_display(text: str) -> str:
    """Escape text before it's ever interpolated into an HTML/markdown string."""
    return html.escape(text)