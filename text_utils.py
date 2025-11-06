from typing import Tuple, List

def to_upper(text: str) -> str:
    return text.upper()

def to_lower(text: str) -> str:
    return text.lower()

def strip_text(text: str) -> str:
    return text.strip()

def replace_text(text: str, old: str, new: str) -> str:
    if old is None:
        old = ""
    if new is None:
        new = ""
    return text.replace(old, new)

def count_substring(text: str, sub: str) -> int:
    if sub is None or sub == "":
        return 0
    return text.count(sub)

def text_stats(text: str) -> Tuple[int, int, int]:
    lines = text.splitlines()
    line_count = len(lines)
    word_count = len(text.split())  # simple whitespace split
    char_count = len(text)
    return line_count, word_count, char_count

def preview_lines(text: str, n: int = 20) -> str:
    lines: List[str] = text.splitlines()
    return "\n".join(lines[:n])
