#!/bin/bash
# run.sh - Run the website screenshot & PDF generator

# Fail if any command fails
set -e

# Run the main Python script
python3 src/main.py

echo "All locations processed! PDFs and PNGs saved in the output folder."
