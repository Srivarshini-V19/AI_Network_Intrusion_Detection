
import pandas as pd
import os

dataset_path = "dataset"

files = os.listdir(dataset_path)

for file in files:
    if file.endswith(".csv"):
        print("\n" + "=" * 50)
        print("FILE:", file)

        path = os.path.join(dataset_path, file)

        data = pd.read_csv(path, nrows=5)

        print("\nFirst 5 Rows:")
        print(data.head())

        print("\nColumns:")
        print(data.columns.tolist())

        print("\nNumber of columns:", len(data.columns))
