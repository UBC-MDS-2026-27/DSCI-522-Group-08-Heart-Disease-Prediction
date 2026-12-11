"""Unit tests for the download_and_extract_zip function."""

import io
import os
import sys
import zipfile
from unittest.mock import MagicMock, patch

import pytest

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.download_data import download_and_extract_zip


def _make_zip_bytes(files: dict[str, bytes]) -> bytes:
    """Helper to create an in-memory zip archive from a filename->bytes mapping."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, content in files.items():
            zf.writestr(name, content)
    return buf.getvalue()


# 1. Normal case 1: Extracts single file from zip and saves exact bytes
def test_download_and_extract_normal_single_file(tmp_path):
    sample_content = b"63.0,1.0,1.0,145.0,233.0,1.0,2.0,150.0,0.0,2.3,3.0,0.0,6.0,0\n"
    zip_bytes = _make_zip_bytes({"processed.cleveland.data": sample_content})

    mock_response = MagicMock()
    mock_response.content = zip_bytes
    mock_response.raise_for_status = MagicMock()

    out_file = tmp_path / "raw" / "processed.cleveland.data"

    with patch(
        "src.download_data.requests.get", return_value=mock_response
    ) as mock_get:
        result = download_and_extract_zip(
            url="https://example.com",
            filename_in_zip="processed.cleveland.data",
            write_to=out_file,
        )

    mock_get.assert_called_once_with("https://example.com")
    assert result == out_file
    assert out_file.exists()
    assert out_file.read_bytes() == sample_content


# 2. Normal case 2: Extracts target file when zip contains multiple files and string path is passed
def test_download_and_extract_normal_multiple_files(tmp_path):
    target_content = b"target data content"
    zip_bytes = _make_zip_bytes(
        {
            "README": b"readme text",
            "nested/target.data": target_content,
            "other.csv": b"a,b,c",
        }
    )

    mock_response = MagicMock()
    mock_response.content = zip_bytes
    mock_response.raise_for_status = MagicMock()

    out_file = str(tmp_path / "output.data")

    with patch("src.download_data.requests.get", return_value=mock_response):
        result = download_and_extract_zip(
            url="https://example.com",
            filename_in_zip="nested/target.data",
            write_to=out_file,
        )

    assert result.read_bytes() == target_content


# 3. Edge case: Extracts an empty (0-byte) file inside the zip archive cleanly
def test_download_and_extract_edge_empty_file(tmp_path):
    zip_bytes = _make_zip_bytes({"empty.data": b""})

    mock_response = MagicMock()
    mock_response.content = zip_bytes
    mock_response.raise_for_status = MagicMock()

    out_file = tmp_path / "empty.data"

    with patch("src.download_data.requests.get", return_value=mock_response):
        result = download_and_extract_zip(
            url="https://example.com",
            filename_in_zip="empty.data",
            write_to=out_file,
        )

    assert result.exists()
    assert result.read_bytes() == b""


# 4. Error case 1: Raises ValueError when requested file is missing from zip
def test_download_and_extract_error_missing_file_in_zip(tmp_path):
    zip_bytes = _make_zip_bytes({"existing.data": b"some bytes"})

    mock_response = MagicMock()
    mock_response.content = zip_bytes
    mock_response.raise_for_status = MagicMock()

    with patch("src.download_data.requests.get", return_value=mock_response):
        with pytest.raises(ValueError, match="not found in the zip archive"):
            download_and_extract_zip(
                url="https://example.com",
                filename_in_zip="nonexistent.data",
                write_to=tmp_path / "out.data",
            )


# 5. Error case 2: Raises ValueError when given an empty URL
def test_download_and_extract_error_empty_url(tmp_path):
    with pytest.raises(ValueError, match="`url` must be a non-empty string"):
        download_and_extract_zip(
            url="",
            filename_in_zip="processed.cleveland.data",
            write_to=tmp_path / "out.data",
        )
