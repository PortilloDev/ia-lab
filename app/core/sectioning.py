import re

SECTION_REGEX = re.compile(r"^\d+(\.\d+)?\s")

def split_by_sections(text: str) -> list[str]:
    sections = []
    current = []

    for line in text.splitlines():
        if SECTION_REGEX.match(line.strip()):
            if current:
                sections.append("\n".join(current))
                current = []
        current.append(line)

    if current:
        sections.append("\n".join(current))

    return sections
