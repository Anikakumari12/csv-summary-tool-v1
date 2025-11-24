#!/usr/bin/env python3

import argparse
import pandas as pd
import os
import sys

def summarize_csv(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File not found - {file_path}")
        sys.exit(1)

    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)

    print("\n===== CSV SUMMARY =====")
    print(f"File: {file_path}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n===== COLUMN TYPES =====")
    print(df.dtypes)

    print("\n===== MISSING VALUES =====")
    print(df.isnull().sum())

    print("\n===== BASIC STATISTICS =====")
    print(df.describe(include='all'))

    output_file = "summary_output.txt"
    with open(output_file, "w") as f:
        f.write("===== CSV SUMMARY =====\n")
        f.write(f"File: {file_path}\n")
        f.write(f"Rows: {df.shape[0]}\n")
        f.write(f"Columns: {df.shape[1]}\n\n")
        f.write("===== COLUMN TYPES =====\n")
        f.write(str(df.dtypes) + "\n\n")
        f.write("===== MISSING VALUES =====\n")
        f.write(str(df.isnull().sum()) + "\n\n")
        f.write("===== BASIC STATISTICS =====\n")
        f.write(str(df.describe(include='all')) + "\n\n")

    print(f"\nSummary saved to: {output_file}")


def main():
    parser = argparse.ArgumentParser(description="Summarize a CSV file")
    parser.add_argument("filepath", help="Path to the CSV file")

    args = parser.parse_args()
    summarize_csv(args.filepath)


if __name__ == "__main__":
    main()
