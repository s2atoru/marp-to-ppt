"""Command-line interface for Marp to PowerPoint converter."""

import argparse
import sys
from pathlib import Path

from .generator import generate_pptx
from .parser import parse_marp_file


def main() -> None:
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description="Convert Marp markdown presentations to PowerPoint files"
    )
    parser.add_argument("input", type=Path, help="Input Marp markdown file (.md)")
    parser.add_argument(
        "output",
        type=Path,
        nargs="?",
        help="Output PowerPoint file (.pptx). Defaults to input name with .pptx extension",
    )
    parser.add_argument(
        "--use-default-font-size",
        action="store_true",
        help="Use PowerPoint's default font sizes instead of custom sizes",
    )

    args = parser.parse_args()

    # Validate input file
    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    if not args.input.suffix == ".md":
        print(f"Warning: Input file does not have .md extension: {args.input}")

    # Determine output file
    if args.output is None:
        args.output = args.input.with_suffix(".pptx")

    # Ensure output has .pptx extension
    if args.output.suffix != ".pptx":
        args.output = args.output.with_suffix(".pptx")

    try:
        print(f"Parsing Marp file: {args.input}")
        presentation = parse_marp_file(args.input)

        print(f"Generating PowerPoint with {len(presentation.slides)} slides...")
        generate_pptx(presentation, args.output, args.use_default_font_size)

        print(f"✓ Successfully created: {args.output}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
