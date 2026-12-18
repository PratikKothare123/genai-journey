def clean_text(text: str) -> str:
    return text.strip()


def count_words(text: str) -> int:
    return len(text.split()) if text.strip() else 0