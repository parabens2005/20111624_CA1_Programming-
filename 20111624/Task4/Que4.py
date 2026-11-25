"""Task 4: download Dublin postal areas, then read HTML -> JSON -> CSV -> terminal."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

from bs4 import BeautifulSoup
import requests


SOURCE_URL = "https://en.wikipedia.org/wiki/List_of_Dublin_postal_districts"
BASE_DIR = Path(__file__).resolve().parent
JSON_FILE = BASE_DIR / "dublin_postal_districts.json"
CSV_FILE = BASE_DIR / "dublin_postal_districts.csv"
CSV_FIELDS = ["Area_Code", "Area_Name"]
EXPECTED_CODES = {f"D{number}" for number in range(1, 19)} | {"D6W", "D20", "D22", "D24"}
USER_AGENT = "CA1Programming/1.0 (https://github.com/parabens2005/20111624_CA1_Programming-)"


def download_page():
    """Perform a real HTTP request; errors never silently use old output files."""
    response = requests.get(SOURCE_URL, headers={"User-Agent": USER_AGENT}, timeout=(10, 30))
    response.raise_for_status()
    if "html" not in response.headers.get("Content-Type", "").lower():
        raise ValueError("The source did not return an HTML page.")
    metadata = {
        "source_url": SOURCE_URL,
        "response_url": response.url,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "http_status": response.status_code,
        "source_mode": "live_http",
        "sha256": hashlib.sha256(response.content).hexdigest(),
    }
    return response.content.decode("utf-8"), metadata


def list_area_names(area_text):
    """Turn the article's geographic lists into names, including unlinked places."""
    # Parentheses contain named subareas, e.g. Rathmines (including Dartry).
    area_text = area_text.replace("(", ", ").replace(")", "")
    names = []
    for part in re.split(r",\s*(?:and\s+)?|\s+and\s+", area_text):
        name = re.sub(r"^(?:including |most of |parts of |central |lower |upper |the )+", "", part.strip())
        # Directional qualifiers describe coverage rather than part of the name.
        name = re.sub(r"\s+(?:east|west) of\s+.*$", "", name)
        name = re.sub(r"\s+areas?$", "", name).strip(" .;,:")
        if name and name not in names:
            names.append(name)
    return names


def parse_districts(html):
    """Read the numbered district sections, avoiding navigation and unrelated tables."""
    soup = BeautifulSoup(html, "html.parser")
    for reference in soup.select("sup.reference, .mw-editsection"):
        reference.decompose()

    districts = {}
    for heading in soup.find_all("h2"):
        heading_text = heading.get_text(" ", strip=True)
        match = re.fullmatch(r"Dublin\s+\d+(?:\s+West)?\s*\((D\d+W?)\)", heading_text)
        if match is None:
            continue
        code = match.group(1)
        if code in districts:
            raise ValueError(f"Duplicate postal district heading: {code}")

        district_paragraph = None
        for element in heading.find_all_next(["h2", "p"]):
            if element.name == "h2":
                break
            text = " ".join(element.stripped_strings)
            if re.match(r"^Dublin\s+\d+(?:\s+West)?\s+includes\s+", text):
                district_paragraph = text
                break
        if district_paragraph is None:
            raise ValueError(f"No area list found beneath {heading_text}.")

        # Use the first geographic list, rather than later buildings/history notes.
        area_text = district_paragraph.split(" includes ", 1)[1]
        if "takes in areas around " in area_text:
            area_text = area_text.split("takes in areas around ", 1)[1]
        elif "city centre" in area_text and ", including " in area_text:
            area_text = area_text.split(", including ", 1)[1]
        area_text = re.sub(r"^areas such as\s+", "", area_text)
        area_text = area_text.split(". ", 1)[0].split(" and contains ", 1)[0]
        names = list_area_names(area_text)

        # Dublin 2 supplies two more areas in an additional coverage sentence.
        for additional in re.findall(r"Dublin\s+\d+\s+also covers\s+(.+?)(?:\.\s|\.$)", district_paragraph):
            for name in list_area_names(additional):
                if name not in names:
                    names.append(name)
        if not names:
            raise ValueError(f"The area list for {code} is empty.")
        districts[code] = names

    validate_districts(districts)
    return districts


def validate_districts(districts):
    if not isinstance(districts, dict) or set(districts) != EXPECTED_CODES:
        actual = set(districts) if isinstance(districts, dict) else set()
        raise ValueError(f"Unexpected district set. Missing: {sorted(EXPECTED_CODES - actual)}; extra: {sorted(actual - EXPECTED_CODES)}")
    for code, names in districts.items():
        if not isinstance(names, list) or not names or not all(isinstance(name, str) and name.strip() for name in names):
            raise ValueError(f"Invalid area names for {code}.")
        if len(names) != len(set(names)):
            raise ValueError(f"Duplicate area name within {code}.")


def write_json(districts):
    temporary = JSON_FILE.with_suffix(".json.tmp")
    with temporary.open("w", encoding="utf-8") as stream:
        json.dump(districts, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    temporary.replace(JSON_FILE)


def json_to_csv():
    # This stage deliberately reads JSON from disk rather than reusing the scrape.
    with JSON_FILE.open(encoding="utf-8") as stream:
        districts = json.load(stream)
    validate_districts(districts)
    expected_rows = [{"Area_Code": code, "Area_Name": name}
                     for code, names in districts.items() for name in names]
    temporary = CSV_FILE.with_suffix(".csv.tmp")
    with temporary.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(expected_rows)
    temporary.replace(CSV_FILE)
    return expected_rows


def display_csv(expected_rows):
    # The final display is read from the CSV file, as the assignment requires.
    with CSV_FILE.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != CSV_FIELDS:
            raise ValueError("Unexpected CSV column names.")
        rows = list(reader)
    if rows != expected_rows:
        raise ValueError("CSV round-trip validation failed.")
    print(f"{'Area code':<12}Area name")
    print("-" * 60)
    for row in rows:
        print(f"{row['Area_Code']:<12}{row['Area_Name']}")
    print(f"\nDisplayed all {len(rows)} CSV rows across {len({row['Area_Code'] for row in rows})} postal districts.")
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, help="Parse a previously downloaded HTML snapshot for reproducible checking.")
    args = parser.parse_args()
    if args.html is None:
        html, metadata = download_page()
        print(f"Downloaded: {SOURCE_URL}")
    else:
        raw = args.html.read_bytes()
        html = raw.decode("utf-8")
        metadata = {"source_url": SOURCE_URL, "source_mode": "saved_html",
                    "snapshot_file": args.html.name, "sha256": hashlib.sha256(raw).hexdigest(),
                    "processed_at_utc": datetime.now(timezone.utc).isoformat()}
        print(f"Parsed saved HTML snapshot: {args.html.name}")
    revision = re.search(r"Special:Redirect/revision/(\d+)", html)
    if revision:
        metadata["wikipedia_revision_id"] = revision.group(1)
    districts = parse_districts(html)
    write_json(districts)
    expected_rows = json_to_csv()
    print(f"Saved {len(districts)} districts to {JSON_FILE.name}; read JSON and wrote {CSV_FILE.name}.\n")
    row_count = display_csv(expected_rows)
    metadata.update({"district_count": len(districts), "csv_row_count": row_count,
                     "json_sha256": hashlib.sha256(JSON_FILE.read_bytes()).hexdigest(),
                     "csv_sha256": hashlib.sha256(CSV_FILE.read_bytes()).hexdigest()})
    evidence_dir = BASE_DIR / "Evidence"
    evidence_dir.mkdir(exist_ok=True)
    with (evidence_dir / "source_metadata.json").open("w", encoding="utf-8") as stream:
        json.dump(metadata, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    try:
        main()
    except (requests.RequestException, OSError, ValueError) as error:
        print(f"Task 4 could not complete: {error}", file=sys.stderr)
        sys.exit(1)
