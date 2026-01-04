"""Tests for CLI PDF generation functionality."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

from marp_to_ppt.cli import main


def test_cli_with_pdf_option(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Test CLI execution with --pdf option."""
    # Create a test markdown file
    input_file = tmp_path / "test.md"
    input_file.write_text("# Test\n\nContent")

    # Set up command line arguments
    monkeypatch.setattr(
        sys,
        "argv",
        ["marp-to-ppt", str(input_file), "--pdf"],
    )

    # Mock the generate functions
    with (
        patch("marp_to_ppt.cli.parse_marp_file") as mock_parse,
        patch("marp_to_ppt.cli.generate_pptx") as mock_pptx,
        patch("marp_to_ppt.cli.generate_pdf") as mock_pdf,
    ):
        # Set up mock return values
        from marp_to_ppt.parser import Presentation, Slide

        mock_presentation = Presentation(
            metadata={},
            slides=[Slide(title="Test", content=["Content"], is_title_slide=True)],
        )
        mock_parse.return_value = mock_presentation

        # Run the CLI
        main()

        # Verify that both PowerPoint and PDF generation were called
        assert mock_pptx.call_count == 1
        assert mock_pdf.call_count == 1

        # Verify the PDF output path
        pdf_call_args = mock_pdf.call_args
        assert pdf_call_args[0][1].suffix == ".pdf"


def test_cli_pdf_output_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that PDF output path is correctly derived from input file."""
    input_file = tmp_path / "presentation.md"
    input_file.write_text("# Test")

    monkeypatch.setattr(
        sys,
        "argv",
        ["marp-to-ppt", str(input_file), "--pdf"],
    )

    with (
        patch("marp_to_ppt.cli.parse_marp_file") as mock_parse,
        patch("marp_to_ppt.cli.generate_pptx"),
        patch("marp_to_ppt.cli.generate_pdf") as mock_pdf,
    ):
        from marp_to_ppt.parser import Presentation, Slide

        mock_parse.return_value = Presentation(
            metadata={},
            slides=[Slide(title="Test", content=[], is_title_slide=True)],
        )

        main()

        # Verify PDF output path
        pdf_output_path = mock_pdf.call_args[0][1]
        assert pdf_output_path.name == "presentation.pdf"
        assert pdf_output_path.parent == tmp_path


def test_cli_without_pdf_option(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that PDF is not generated when --pdf option is not provided."""
    input_file = tmp_path / "test.md"
    input_file.write_text("# Test")

    monkeypatch.setattr(
        sys,
        "argv",
        ["marp-to-ppt", str(input_file)],
    )

    with (
        patch("marp_to_ppt.cli.parse_marp_file") as mock_parse,
        patch("marp_to_ppt.cli.generate_pptx"),
        patch("marp_to_ppt.cli.generate_pdf") as mock_pdf,
    ):
        from marp_to_ppt.parser import Presentation, Slide

        mock_parse.return_value = Presentation(
            metadata={},
            slides=[Slide(title="Test", content=[], is_title_slide=True)],
        )

        main()

        # Verify PDF generation was NOT called
        assert mock_pdf.call_count == 0
