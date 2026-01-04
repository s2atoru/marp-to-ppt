"""Parse Marp markdown files and extract slide content."""

import re
from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass
class Slide:
    """Represents a single slide with title and content."""

    title: str
    content: list[str]
    is_title_slide: bool = False


@dataclass
class Presentation:
    """Represents a complete presentation."""

    metadata: dict[str, str]
    slides: list[Slide]


def parse_marp_file(file_path: Path) -> Presentation:
    """
    Parse a Marp markdown file and extract presentation structure.

    Args:
        file_path: Path to the Marp markdown file.

    Returns:
        Presentation object containing metadata and slides.
    """
    content = file_path.read_text(encoding="utf-8")

    # Extract YAML frontmatter
    metadata = {}
    yaml_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if yaml_match:
        try:
            metadata = yaml.safe_load(yaml_match.group(1)) or {}
        except yaml.YAMLError:
            metadata = {}
        content = content[yaml_match.end() :]

    # Split into slides using --- or ⸻ separator
    # Handle both standard markdown separator and Unicode horizontal bar
    slide_texts = re.split(r"\n(?:---+|⸻+)\s*\n", content)

    slides = []
    for slide_text in slide_texts:
        slide_text = slide_text.strip()
        if not slide_text:
            continue

        slide = _parse_slide(slide_text)
        slides.append(slide)

    return Presentation(metadata=metadata, slides=slides)


def _parse_slide(slide_text: str) -> Slide:
    """
    Parse a single slide's content.

    Args:
        slide_text: Raw text content of the slide.

    Returns:
        Slide object with parsed title and content.
    """
    lines = slide_text.split("\n")
    title = ""
    content: list[str] = []
    is_title_slide = False

    for line in lines:
        line = line.rstrip()

        # Check for title (# or ##)
        if line.startswith("# "):
            title = line[2:].strip()
            is_title_slide = True
        elif line.startswith("## "):
            if not title:
                title = line[3:].strip()
        elif line.startswith("### "):
            # Treat h3 as content
            content.append(line)
        elif line.strip():
            # Add non-empty lines to content
            content.append(line)

    return Slide(title=title, content=content, is_title_slide=is_title_slide)


def clean_markdown(text: str) -> str:
    """
    Remove markdown formatting for plain text output.

    Args:
        text: Text with markdown formatting.

    Returns:
        Plain text without markdown syntax.
    """
    # Remove bold/italic
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"__(.+?)__", r"\1", text)
    text = re.sub(r"_(.+?)_", r"\1", text)

    # Remove inline code
    text = re.sub(r"`(.+?)`", r"\1", text)

    # Remove links but keep text
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)

    # Remove HTML tags (simple approach)
    text = re.sub(r"<[^>]+>", "", text)

    return text
