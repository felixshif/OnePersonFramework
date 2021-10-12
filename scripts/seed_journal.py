"""Write a mock weekly journal entry for a chosen template."""

import json
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parents[1] / "templates"
OUTPUT = Path(__file__).resolve().parents[1] / "journal_entries.md"


def load_template(theme: str) -> dict:
    template_path = TEMPLATE_DIR / f"{theme}.json"
    with template_path.open() as fp:
        return json.load(fp)


def write_entry(theme: str) -> None:
    template = load_template(theme)
    lines = [
        f"## {template['title']}\n",
        f"{template['description']}\n",
        "### Notes\n",
    ]
    lines.extend(f"- {item}\n" for item in template["milestones"])
    OUTPUT.write_text("".join(lines))


if __name__ == "__main__":
    write_entry("web2")
