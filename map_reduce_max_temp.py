import pandas as pd
import sys

# Note: This script is now designed to be called by the pipeline,
# but can still run standalone if you point it to the clean file.


def mapper(clean_file_path):
    """
    MAP STEP:
    Reads the CLEANED file line by line (chunked) and yields pairs.
    Input: Clean CSV with columns [Date_Key, Temperature_C]
    Output: List of (Date, Temperature)
    """
    print("Starting Mapper (reading clean data)...")
    mapped_data = []

    # We read the clean file.
    # chunksize is used here to simulate processing a large stream of data
    try:
        for chunk in pd.read_csv(clean_file_path, chunksize=10000):
            for _, row in chunk.iterrows():
                date_key = row["Date_Key"]
                temp = row["Temperature_C"]
                mapped_data.append((date_key, temp))
    except FileNotFoundError:
        print(f"Error: The file {clean_file_path} was not found.")
        return []

    return mapped_data


def reducer(mapped_data):
    """
    REDUCE STEP:
    Group by Date -> Find Max
    """
    print("Starting Reducer...")
    mapped_data.sort(key=lambda x: x[0])  # Shuffle/Sort

    results = {}
    for date, temp in mapped_data:
        if date not in results:
            results[date] = temp
        else:
            if temp > results[date]:
                results[date] = temp

    return results


def run_map_reduce_job(input_csv, output_csv):
    print(f"--- STEP 2: Running MapReduce on {input_csv} ---")

    # 1. Map
    map_output = mapper(input_csv)
    if not map_output:
        print("Mapper produced no data. Aborting Step 2.")
        return

    # 2. Reduce
    final_data = reducer(map_output)

    # 3. Save
    result_df = pd.DataFrame(
        list(final_data.items()), columns=["Date", "Max_Temperature_C"]
    )
    result_df = result_df.sort_values("Date")

    # Add Summary Row
    if not result_df.empty:
        year_max = result_df["Max_Temperature_C"].max()
        summary = pd.DataFrame([{"Date": "MAX_OF_YEAR", "Max_Temperature_C": year_max}])
        result_df = pd.concat([result_df, summary], ignore_index=True)

    result_df.to_csv(output_csv, index=False)
    print(f"MapReduce Results saved to: {output_csv}")
