import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Any
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "weather_locations.json"
OUTPUT_ROOT = ROOT / "weather_forecast_pdfs"


def load_locations() -> list[Dict[str, Any]]:
    with open(JSON_PATH, "r") as f:
        return json.load(f)


def ensure_directory(path: Path) -> None:
    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)


def generate_pdf_from_url(url: str, pdf_path: Path, png_folder: Path) -> Path:
    """
    Loads a URL, takes a screenshot in png_folder, converts it to PDF at pdf_path.
    Returns the screenshot path.
    """
    ensure_directory(png_folder)
    screenshot_path = png_folder / pdf_path.with_suffix(".png").name

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url, wait_until="load", timeout=60000)

        # Optional: wait for dynamic content to render
        page.wait_for_timeout(3000)

        page.screenshot(path=str(screenshot_path), full_page=True)
        browser.close()

    # Convert screenshot to PDF
    image = Image.open(screenshot_path)
    image.save(pdf_path, "PDF", resolution=100.0)

    return screenshot_path


def process_location(entry: Dict[str, Any]) -> None:
    name = entry.get("name")
    url = entry.get("url")
    base_filename = entry.get("filename")

    today_str = datetime.now().strftime("%Y-%m-%d")
    dated_folder = OUTPUT_ROOT / today_str
    pdf_folder = dated_folder / "pdf"
    png_folder = dated_folder / "png"

    ensure_directory(OUTPUT_ROOT)
    ensure_directory(dated_folder)
    ensure_directory(pdf_folder)
    ensure_directory(png_folder)

    pdf_filename = f"{base_filename}_{today_str}.pdf"
    pdf_path = pdf_folder / pdf_filename

    screenshot_path = generate_pdf_from_url(url, pdf_path, png_folder)
    print(f"Saved PDF for {name} → {pdf_path}")
    print(f"Saved screenshot PNG for {name} → {screenshot_path}")


def main():
    json = load_locations()
    for entry in json.get("locations", []):
        process_location(entry)


if __name__ == "__main__":
    main()
