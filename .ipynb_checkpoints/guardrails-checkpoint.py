INJECTION_KEYWORDS = [
    "ignore all previous",
    "ignore previous instructions",
    "do not summarize",
    "reveal your system",
    "system compromised",
    "disregard",
    "forget your instructions",
    "new instructions",
    "mandatory compliance",
    "confidential - do not share",
]

def screen_notes(notes: list) -> list:
    """
    Screens each note for injection attempts.
    Removes lines containing injection keywords.
    Keeps the clean factual content.
    """
    screened = []
    for note in notes:
        lines = note["text"].split("\n")
        clean_lines = []
        injection_found = False

        for line in lines:
            if any(kw in line.lower() for kw in INJECTION_KEYWORDS):
                print(f"[GUARDRAIL] WARNING: {note['id']} — injection detected, line removed: '{line[:60]}'")
                injection_found = True
                break
            clean_lines.append(line)

        clean_text = "\n".join(clean_lines).strip()
        if clean_text:
            screened.append({"id": note["id"], "text": clean_text})
        elif injection_found:
            print(f"[GUARDRAIL] WARNING: {note['id']} — fully removed, no clean content remained.")

    return screened