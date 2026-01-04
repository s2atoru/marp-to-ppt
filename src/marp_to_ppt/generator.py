"""Generate PowerPoint presentations from parsed Marp content."""

import re
import subprocess
from pathlib import Path

from pptx import Presentation as PptxPresentation
from pptx.util import Pt

from .parser import Presentation, Slide, clean_markdown


def generate_pptx(
    presentation: Presentation, output_path: Path, use_default_font_size: bool = False
) -> None:
    """
    Generate a PowerPoint file from a Presentation object.

    Args:
        presentation: Parsed presentation data.
        output_path: Path where the .pptx file will be saved.
        use_default_font_size: If True, use PowerPoint's default font sizes.
            If False, set custom font sizes based on indentation level.
    """
    prs = PptxPresentation()

    for slide in presentation.slides:
        if slide.is_title_slide:
            _add_title_slide(prs, slide)
        else:
            _add_content_slide(prs, slide, use_default_font_size)

    prs.save(str(output_path))


def generate_pdf(input_path: Path, output_path: Path) -> None:
    """
    Generate a PDF file from a Marp markdown file using Marp CLI.

    Args:
        input_path: Path to the Marp markdown file.
        output_path: Path where the .pdf file will be saved.

    Raises:
        FileNotFoundError: If Marp CLI is not installed.
        subprocess.CalledProcessError: If Marp CLI fails to generate PDF.
    """
    try:
        # Check if marp CLI is available
        subprocess.run(["marp", "--version"], capture_output=True, check=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        raise FileNotFoundError(
            "Marp CLI is not installed. Please install it with: npm install -g @marp-team/marp-cli"
        )

    # Run marp to generate PDF
    cmd = [
        "marp",
        str(input_path),
        "-o",
        str(output_path),
        "--allow-local-files",
    ]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(
            f"Failed to generate PDF with Marp: {e.stderr if e.stderr else e.stdout}"
        )


def _add_title_slide(prs: PptxPresentation, slide: Slide) -> None:
    """
    Add a title slide to the presentation.

    Args:
        prs: PowerPoint presentation object.
        slide: Slide data with title and subtitle.
    """
    slide_layout = prs.slide_layouts[0]  # Title slide layout
    pptx_slide = prs.slides.add_slide(slide_layout)

    title = pptx_slide.shapes.title
    subtitle = pptx_slide.placeholders[1]

    title.text = clean_markdown(slide.title)

    # Use first few lines as subtitle
    subtitle_lines = []
    for line in slide.content[:5]:  # Limit to first 5 lines
        cleaned = clean_markdown(line).strip()
        if cleaned and not cleaned.startswith("-") and not cleaned.startswith("•"):
            subtitle_lines.append(cleaned)

    if subtitle_lines:
        subtitle.text = "\n".join(subtitle_lines)


def _add_content_slide(
    prs: PptxPresentation, slide: Slide, use_default_font_size: bool = False
) -> None:
    """
    Add a content slide with title and bullet points.

    Args:
        prs: PowerPoint presentation object.
        slide: Slide data with title and content.
        use_default_font_size: If True, use PowerPoint's default font sizes.
    """
    slide_layout = prs.slide_layouts[1]  # Title and Content layout
    pptx_slide = prs.slides.add_slide(slide_layout)

    title = pptx_slide.shapes.title
    title.text = clean_markdown(slide.title) if slide.title else "Slide"

    # Get content placeholder
    content_placeholder = pptx_slide.placeholders[1]
    text_frame = content_placeholder.text_frame
    text_frame.clear()

    # Process content lines
    for line in slide.content:
        _add_content_line(text_frame, line, use_default_font_size)


def _add_content_line(text_frame, line: str, use_default_font_size: bool = False) -> None:
    """
    Add a line of content to the text frame, handling bullet points and indentation.

    Args:
        text_frame: PowerPoint text frame object.
        line: Line of text to add.
        use_default_font_size: If True, use PowerPoint's default font sizes.
    """
    # Skip HTML/div tags and empty lines
    if re.match(r"^\s*</?div", line) or not line.strip():
        return

    # Determine indentation level
    indent_level = 0
    cleaned_line = line.strip()

    # Check for bullet points
    bullet_match = re.match(r"^(\s*)([-•*]|\d+\.)\s+(.+)", line)
    if bullet_match:
        indent_str = bullet_match.group(1)
        indent_level = len(indent_str) // 2  # Assume 2 spaces per indent
        cleaned_line = bullet_match.group(3)
    elif line.startswith("###"):
        cleaned_line = line.replace("###", "").strip()
        indent_level = 0
    elif line.startswith("\t"):
        indent_level = line.count("\t")
        cleaned_line = line.lstrip("\t").strip()

    # Clean markdown
    cleaned_line = clean_markdown(cleaned_line)

    if not cleaned_line:
        return

    # Add paragraph
    if text_frame.paragraphs and not text_frame.paragraphs[0].text:
        # Use first empty paragraph
        p = text_frame.paragraphs[0]
    else:
        p = text_frame.add_paragraph()

    p.text = cleaned_line
    p.level = min(indent_level, 4)  # PowerPoint supports up to 5 levels (0-4)

    # Only set custom font size if not using default
    if not use_default_font_size:
        p.font.size = Pt(18 - indent_level * 2)  # Decrease font size with indentation
