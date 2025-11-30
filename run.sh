#!/usr/bin/env bash
set -e

# Create python venv and install requirements (optional)
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Build index (only first time or if data changed)
python build_index.py

# Run Streamlit UI
streamlit run app.py --server.port 8501