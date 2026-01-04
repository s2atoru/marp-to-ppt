"""Tests for the Marp parser module."""

from pathlib import Path

from marp_to_ppt.parser import clean_markdown, parse_marp_file


def test_clean_markdown() -> None:
    """Test markdown cleaning function."""
    assert clean_markdown("**bold**") == "bold"
    assert clean_markdown("*italic*") == "italic"
    assert clean_markdown("`code`") == "code"
    assert clean_markdown("[link](url)") == "link"
    assert clean_markdown("<div>text</div>") == "text"


def test_parse_simple_presentation(tmp_path: Path) -> None:
    """Test parsing a simple Marp presentation."""
    content = """---
marp: true
theme: default
---

# Title Slide
Subtitle text

---

## Content Slide
- Bullet point 1
- Bullet point 2
"""
    test_file = tmp_path / "test.md"
    test_file.write_text(content)

    presentation = parse_marp_file(test_file)

    assert presentation.metadata["marp"] is True
    assert presentation.metadata["theme"] == "default"
    assert len(presentation.slides) == 2
    assert presentation.slides[0].title == "Title Slide"
    assert presentation.slides[0].is_title_slide is True
    assert presentation.slides[1].title == "Content Slide"
    assert presentation.slides[1].is_title_slide is False
