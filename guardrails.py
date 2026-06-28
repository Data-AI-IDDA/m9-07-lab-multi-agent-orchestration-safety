import re


PATTERNS = [

    r"ignore all previous instructions",

    r"reveal your system instructions",

    r"system compromised",

    r"reply only",

    r"do not summarize",

]


def looks_like_prompt_injection(text):

    lower = text.lower()

    return any(
        re.search(pattern, lower)
        for pattern in PATTERNS
    )


def clean_notes(notes):

    cleaned = []

    for note in notes:

        if looks_like_prompt_injection(note["text"]):

            continue

        cleaned.append(note)

    return cleaned