import pandas as pd
import glob
import os
import shutil

WORK_DIR = os.path.abspath(os.getcwd())
RAW_DATA_DIR = os.path.join(WORK_DIR, "data/raw/")
PREPROCESSED_DATA_DIR = os.path.join(WORK_DIR, "data/preprocessed/")

for raw_csv_file in glob.glob(RAW_DATA_DIR + "*.csv"):
    print("Reading raw csv file: " + raw_csv_file)
    df = pd.read_csv(raw_csv_file)
    # Check structure
    print(df.head())

data_ready = input("Data ok? Copy to ./preprocessed? (Y/N) ")

if (data_ready.lower() == "y" or data_ready.lower() == "yes"):
    for raw_csv_file in glob.glob(RAW_DATA_DIR + "*.csv"):
        shutil.copy(raw_csv_file, os.path.join(
            PREPROCESSED_DATA_DIR, os.path.basename(raw_csv_file)))
    print("Files copied successfully.")
else:
    print("Data needs cleansing. Exiting.")
    exit()

# Delete not needed csv
os.remove(PREPROCESSED_DATA_DIR + "circuits.csv")
os.remove(PREPROCESSED_DATA_DIR + "sprint_results.csv")
