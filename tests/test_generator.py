"""Tests for the PowerPoint generator module."""

import subprocess
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from marp_to_ppt.generator import generate_pdf, generate_pptx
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


def test_generate_pdf_success(tmp_path: Path) -> None:
    """Test PDF generation with Marp CLI when it is installed."""
    # Create a simple markdown file
    input_path = tmp_path / "test.md"
    input_path.write_text("# Test\n\nContent")
    output_path = tmp_path / "test.pdf"

    # Mock subprocess.run to simulate successful Marp CLI execution
    with patch("marp_to_ppt.generator.subprocess.run") as mock_run:
        # First call: marp --version (check if installed)
        # Second call: marp conversion
        mock_run.return_value = MagicMock(returncode=0)

        # Create a dummy PDF file to simulate Marp CLI output
        with patch("marp_to_ppt.generator.subprocess.run") as mock_run:

            def side_effect(*args, **kwargs):
                # First call is version check
                if args[0][1] == "--version":
                    return MagicMock(returncode=0)
                # Second call is PDF generation - create the file
                output_path.write_bytes(b"%PDF-1.4\nDummy PDF content")
                return MagicMock(returncode=0)

            mock_run.side_effect = side_effect

            generate_pdf(input_path, output_path)

            # Verify the function was called correctly
            assert mock_run.call_count == 2
            assert output_path.exists()


def test_generate_pdf_marp_not_installed(tmp_path: Path) -> None:
    """Test PDF generation error handling when Marp CLI is not installed."""
    input_path = tmp_path / "test.md"
    input_path.write_text("# Test")
    output_path = tmp_path / "test.pdf"

    # Mock subprocess.run to simulate Marp CLI not being installed
    with patch("marp_to_ppt.generator.subprocess.run") as mock_run:
        mock_run.side_effect = FileNotFoundError("marp not found")

        with pytest.raises(FileNotFoundError) as exc_info:
            generate_pdf(input_path, output_path)

        assert "Marp CLI is not installed" in str(exc_info.value)
        assert "npm install -g @marp-team/marp-cli" in str(exc_info.value)


def test_generate_pdf_marp_failure(tmp_path: Path) -> None:
    """Test PDF generation error handling when Marp CLI execution fails."""
    input_path = tmp_path / "test.md"
    input_path.write_text("# Test")
    output_path = tmp_path / "test.pdf"

    # Mock subprocess.run to simulate Marp CLI failure
    with patch("marp_to_ppt.generator.subprocess.run") as mock_run:
        # First call succeeds (version check)
        # Second call fails (PDF generation)
        def side_effect(*args, **kwargs):
            if args[0][1] == "--version":
                return MagicMock(returncode=0)
            # Simulate conversion failure
            raise subprocess.CalledProcessError(
                returncode=1,
                cmd=args[0],
                stderr="Error: Invalid markdown syntax",
            )

        mock_run.side_effect = side_effect

        with pytest.raises(RuntimeError) as exc_info:
            generate_pdf(input_path, output_path)

        assert "Failed to generate PDF with Marp" in str(exc_info.value)
