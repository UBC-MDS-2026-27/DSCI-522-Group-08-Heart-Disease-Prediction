"""Download UCI Cleveland heart disease zip file, extract processed.cleveland.data, save raw file."""
import click
import requests
import zipfile
import io
from pathlib import Path


@click.command()
@click.option("--url", required=True, help="URL of the zip archive containing raw dataset")
@click.option("--filename-in-zip", required=True, help="Name of target file inside zip to extract")
@click.option("--write-to", required=True, help="Path to save the unmodified raw data file")
def main(url, filename_in_zip, write_to):
    response = requests.get(url)
    response.raise_for_status()
    out_path = Path(write_to)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        out_path.write_bytes(z.read(filename_in_zip))


if __name__ == "__main__":
    main()

