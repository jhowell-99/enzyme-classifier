#!/bin/sh

echo "Running data wrapper script..."
echo "Loading data..."
uv run python3 1_load_data.py
echo "Cleaning data..."
uv run python3 2_data_cleaning.py
echo "Creating features..."
uv run python3 3_create_features.py
echo "Script completed."