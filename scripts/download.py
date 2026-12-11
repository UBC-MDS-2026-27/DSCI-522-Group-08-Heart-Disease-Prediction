"""Download the Cleveland heart disease data from UCI and save it unchanged.

Downloads a zip archive from a URL, extracts one file from it, and writes
that file, exactly as downloaded, to the requested path.
"""

import os
import sys

import click

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.download_data import download_and_extract_zip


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
    out_path = download_and_extract_zip(
        url=url,
        filename_in_zip=filename_in_zip,
        write_to=write_to,
    )
    print(f"Saved raw data to {out_path}")


if __name__ == "__main__":
    main()
