"""Tests for the PowerPoint generator module."""

from pathlib import Path

from marp_to_ppt.generator import generate_pptx
from marp_to_ppt.parser import Presentation, Slide


def test_generate_pptx_basic(tmp_path: Path) -> None:
    """Test basic PowerPoint generation."""
    slides = [
        Slide(title="Title Slide", content=["Subtitle"], is_title_slide=True),
        Slide(title="Content", content=["- Bullet 1", "- Bullet 2"], is_title_slide=False),
    ]
    presentation = Presentation(metadata={}, slides=slides)

    output_path = tmp_path / "test.pptx"
    generate_pptx(presentation, output_path)

    assert output_path.exists()
    assert output_path.stat().st_size > 0


def test_generate_pptx_with_default_font_size(tmp_path: Path) -> None:
    """Test PowerPoint generation with default font size option."""
    slides = [
        Slide(title="Content", content=["- Bullet 1", "  - Nested"], is_title_slide=False),
    ]
    presentation = Presentation(metadata={}, slides=slides)

    output_path = tmp_path / "test_default_font.pptx"
    generate_pptx(presentation, output_path, use_default_font_size=True)

    assert output_path.exists()
    assert output_path.stat().st_size > 0
