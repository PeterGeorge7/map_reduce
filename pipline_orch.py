import os
import merge_and_cleaning
import map_reduce_max_temp

# --- CONFIGURATION ---
# List your folders here.
# Make sure these folders exist in the same directory as this script.
RAW_DATA_FOLDERS = ["1932", "1933", "1934"]

INTERMEDIATE_FILE = "cleaned_weather_data.csv"
FINAL_OUTPUT_FILE = "final_max_temperatures.csv"


def main():
    print("==========================================")
    print("      WEATHER DATA PIPELINE STARTED       ")
    print("==========================================")

    # 1. Create dummy folders/files for demonstration if they don't exist
    # (You can remove this block if you have real data on disk)
    for folder in RAW_DATA_FOLDERS:
        if not os.path.exists(folder):
            print(f"Warning: Folder '{folder}' not found.")
            # Creating it strictly for the code to not crash if you run it immediately
            os.makedirs(folder, exist_ok=True)

    # 2. Execute Step 1: Merge and Clean
    success = merge_and_cleaning.run_merge_and_clean(
        input_folders=RAW_DATA_FOLDERS, output_filename=INTERMEDIATE_FILE
    )

    if not success:
        print("Pipeline stopped due to error in Step 1.")
        return

    print("\n------------------------------------------\n")

    # 3. Execute Step 2: MapReduce
    map_reduce_max_temp.run_map_reduce_job(
        input_csv=INTERMEDIATE_FILE, output_csv=FINAL_OUTPUT_FILE
    )

    print("==========================================")
    print("      PIPELINE COMPLETED SUCCESSFULLY     ")
    print("==========================================")


if __name__ == "__main__":
    main()
