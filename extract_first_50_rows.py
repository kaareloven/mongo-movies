#!/usr/bin/env python3
"""
Script to extract the first 50 rows from all CSV files in the movies directory
and save them as new files with the naming pattern: original_name + "50first"
"""

import os
import pandas as pd
from pathlib import Path

def extract_first_50_rows():
    """
    Read all CSV files from the movies directory, extract first 50 rows,
    and save them as new CSV files with '50first' suffix.
    """
    # Define the movies directory path
    movies_dir = Path("movies")
    
    # Check if movies directory exists
    if not movies_dir.exists():
        print(f"Error: Directory '{movies_dir}' not found!")
        return
    
    # Get all CSV files in the movies directory
    csv_files = list(movies_dir.glob("*.csv"))
    
    if not csv_files:
        print(f"No CSV files found in '{movies_dir}' directory!")
        return
    
    print(f"Found {len(csv_files)} CSV files:")
    for file in csv_files:
        print(f"  - {file.name}")
    
    print("\nProcessing files...")
    
    # Process each CSV file
    for csv_file in csv_files:
        try:
            print(f"\nProcessing: {csv_file.name}")
            
            # Read the CSV file
            df = pd.read_csv(csv_file)
            
            # Get the first 50 rows
            first_50 = df.head(50)
            
            # Create new filename with '50first' suffix
            # Remove .csv extension, add '50first', then add .csv back
            base_name = csv_file.stem  # filename without extension
            new_filename = f"{base_name}50first.csv"
            new_filepath = movies_dir / new_filename
            
            # Save the first 50 rows to new file
            first_50.to_csv(new_filepath, index=False)
            
            print(f"  ✓ Saved first 50 rows to: {new_filename}")
            print(f"    Original rows: {len(df)}, Saved rows: {len(first_50)}")
            
        except Exception as e:
            print(f"  ✗ Error processing {csv_file.name}: {str(e)}")
    
    print("\n" + "="*50)
    print("Processing complete!")
    print("="*50)

if __name__ == "__main__":
    extract_first_50_rows()
