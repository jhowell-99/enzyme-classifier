#!/bin/sh

echo "Running data wrapper script..."
echo "Loading data..."
python3 1_load_data.py
echo "Cleaning data..."
python3 2_data_cleaning.py
echo "Creating features..."
python3 3_create_features.py
echo "Script completed."