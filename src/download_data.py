"""Download and extract a file from a remote zip archive."""

import io
import zipfile
from pathlib import Path

import requests


def download_and_extract_zip(
    url: str, filename_in_zip: str, write_to: str | Path
) -> Path:
    """Download a zip archive from a URL and extract a specific file to disk.

    Parameters
    ----------
    url : str
        Direct URL pointing to the remote zip archive.
    filename_in_zip : str
        Exact name (or relative path) of the target file inside the zip archive.
    write_to : str or pathlib.Path
        Destination file path where the extracted raw file will be saved.

    Returns
    -------
    pathlib.Path
        The resolved Path object pointing to the saved output file.

    Raises
    ------
    ValueError
        If `url`, `filename_in_zip`, or `write_to` is empty, or if
        `filename_in_zip` is not found inside the downloaded zip archive.
    requests.HTTPError
        If the HTTP request to `url` fails with a bad status code.
    zipfile.BadZipFile
        If the downloaded content is not a valid zip archive.
    """
    if not url or not isinstance(url, str):
        raise ValueError("`url` must be a non-empty string.")
    if not filename_in_zip or not isinstance(filename_in_zip, str):
        raise ValueError("`filename_in_zip` must be a non-empty string.")
    if not write_to:
        raise ValueError("`write_to` must be a valid non-empty path.")

    response = requests.get(url)
    response.raise_for_status()

    out_path = Path(write_to)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        if filename_in_zip not in archive.namelist():
            raise ValueError(
                f"File '{filename_in_zip}' not found in the zip archive."
            )
        out_path.write_bytes(archive.read(filename_in_zip))

    return out_path
