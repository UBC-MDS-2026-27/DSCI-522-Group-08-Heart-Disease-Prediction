"""Download the Cleveland heart disease data from UCI and save it unchanged.

Downloads a zip archive from a URL, extracts one file from it, and writes
that file, exactly as downloaded, to the requested path.
"""

import io
import zipfile
from pathlib import Path

import click
import requests


@click.command()
@click.option(
    "--url",
    required=True,
    help="URL of the zip archive containing the raw data.",
)
@click.option(
    "--filename-in-zip",
    required=True,
    help="Name of the file to extract from the zip archive.",
)
@click.option(
    "--write-to",
    required=True,
    help="File path to save the raw data to (e.g. data/raw/processed.cleveland.data).",
)
def main(url, filename_in_zip, write_to):
    """Download URL, extract FILENAME_IN_ZIP, and save it unchanged to WRITE_TO."""
    response = requests.get(url)
    response.raise_for_status()

    out_path = Path(write_to)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        out_path.write_bytes(z.read(filename_in_zip))

    print(f"Saved raw data to {out_path}")


if __name__ == "__main__":
    main()

