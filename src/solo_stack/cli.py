"""CLI helpers for SoloStack Dashboard."""

import argparse
from . import VERSION
from .templates import TEMPLATE_MAP


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="solo-stack",
        description="Lightweight dashboard generator for solo project storyboards.",
    )
    parser.add_argument("--theme", choices=TEMPLATE_MAP.keys(), default="web2", help="Which template to summarize.")
    parser.add_argument("--details", action="store_true", help="Show the narrative details for the chosen template.")
    return parser.parse_args()


def summarize_template(theme: str, show_details: bool) -> None:
    template = TEMPLATE_MAP[theme]
    base = template["summary"]
    print(f"SoloStack {theme.upper()} Snapshot v{VERSION}")
    print(f"  Focus: {base['focus']}")
    print(f"  Stack: {', '.join(base['stack'])}")
    if show_details:
        print("  Narrative:")
        for line in template["story"]:
            print(f"    - {line}")


def main() -> None:
    args = parse_args()
    summarize_template(args.theme, args.details)
