# Website Screenshot & PDF Generator

This Python script takes a list of website URLs and generates **screenshots (PNG)** and **PDFs** for each. It is built with **Playwright** for browser automation and **Pillow** for converting screenshots to PDFs.

---

## Features

- Loads dynamic web pages, including interactive maps or charts.
- Saves full-page **screenshots** (PNG).
- Converts screenshots to **PDFs**.
- Organizes outputs in **dated folders**, with separate `png` and `pdf` subfolders.
- Automatically appends the date to filenames.

---

## Requirements

- Python 3.12+
- Playwright
- Pillow

Install dependencies:

```bash
pip install -r requirements.txt
playwright install
```

Run with:

```bash
bash run.sh
```