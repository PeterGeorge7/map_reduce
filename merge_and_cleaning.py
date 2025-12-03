import pandas as pd
import glob
import os
import numpy as np


def parse_raw_temperature(tmp_str):
    """
    Cleans the raw NOAA 'TMP' string (e.g., '+0039,1').
    Returns float (e.g., 3.9) or NaN.
    """
    try:
        tmp_str = str(tmp_str)
        parts = tmp_str.split(",")
        val_str = parts[0]
        if val_str == "+9999":
            return np.nan
        return float(val_str) / 10.0
    except:
        return np.nan


def run_merge_and_clean(input_folders, output_filename):
    print(f"--- STEP 1: Merging & Cleaning Data from {input_folders} ---")

    all_files = []
    for folder in input_folders:
        # look for csv files in each specified folder
        path = os.path.join(folder, "*.csv")
        files = glob.glob(path)
        all_files.extend(files)
        print(f"Found {len(files)} files in folder '{folder}'")

    if not all_files:
        print("No files found! Check your folder names.")
        return False

    li = []
    for filename in all_files:
        try:
            # Read only essential columns to save memory
            df = pd.read_csv(filename, usecols=["DATE", "TMP"], dtype=str)
            li.append(df)
        except Exception as e:
            print(f"Error reading {filename}: {e}")

    if not li:
        return False

    combined_df = pd.concat(li, axis=0, ignore_index=True)

    # Clean the Data
    print("Cleaning 'TMP' column...")
    combined_df["Temperature_C"] = combined_df["TMP"].apply(parse_raw_temperature)

    # Ensure Date is standard
    # We take the part before 'T' or space to get YYYY-MM-DD
    combined_df["Date_Key"] = (
        combined_df["DATE"].astype(str).apply(lambda x: x.split("T")[0].split(" ")[0])
    )

    # Drop rows where Temp is NaN (cleaning)
    combined_df.dropna(subset=["Temperature_C"], inplace=True)

    # Save clean data
    combined_df[["Date_Key", "Temperature_C"]].to_csv(output_filename, index=False)
    print(f"Cleaned data saved to: {output_filename}")
    print(f"Total rows: {len(combined_df)}")
    return True
