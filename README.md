Weather Data MapReduce Pipeline

This project implements a data processing pipeline to analyze raw NOAA weather data CSVs. It demonstrates a MapReduce architecture to extract the maximum temperature for each day (and the year) from a dataset of hourly weather readings.

📂 Project Structure

├── 📁 1932/ # Raw data folder (Year 1)
├── 📁 1973/ # Raw data folder (Year 2)
├── run_pipeline.py # 🚀 Entry point: Orchestrates the full pipeline
├── merge_and_cleaning.py # Step 1: Merges raw files and cleans data
├── map_reduce_max_temp.py # Step 2: Performs MapReduce (Max Temp logic)
└── README.md # This file

⚙️ Prerequisites

You need Python 3.x and the pandas library installed.

pip install pandas

🚀 How to Run

Prepare Data: Ensure your raw CSV files are inside folders named by year (e.g., 1932, 1973) in the project root.

Note: If these folders don't exist, the script will create empty dummy folders for you to fill.

Execute: Run the main orchestrator script:

python run_pipeline.py

🛠 Pipeline Workflow

The pipeline runs in two distinct phases:

Phase 1: Merge & Clean (merge_and_cleaning.py)

Input: Scans the 1932 and 1973 folders for all .csv files.

Processing:

Reads the raw NOAA data.

Parses the complex TMP column (e.g., converts +0039,1 to 3.9°C).

Removes missing values (+9999).

Output: Generates cleaned_weather_data.csv.

Phase 2: MapReduce Analysis (map_reduce_max_temp.py)

Input: Reads cleaned_weather_data.csv.

Map Step: Extracts (Date, Temperature) pairs.

Reduce Step: Shuffles data by Date and finds the maximum temperature for each specific date.

Output: Generates final_max_temperatures.csv, including a summary row for the global maximum.

📊 Output Example

The final output file (final_max_temperatures.csv) will look like this:

Date

Max_Temperature_C

1932-01-01

5.2

1932-01-02

4.8

...

...

MAX_OF_YEAR

32.5
