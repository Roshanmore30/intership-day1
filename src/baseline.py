import pandas as pd
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the CSV file location relative to the project root
CSV_PATH = BASE_DIR / "data" / "fixtures" / "businesses.csv"


def main():
    try:
        # Read the CSV file
        df = pd.read_csv(CSV_PATH)

        # Clean whitespace and standardize text casing (fixes 'Pune' vs 'pune')
        df["City"] = df["City"].str.strip().str.title()
        df["Industry"] = df["Industry"].str.strip().str.title()

        # Display total businesses
        print("Total Businesses:", df.shape[0])

        # Display city-wise counts
        print("\nBusinesses by City:")
        print(df.groupby("City").size())

        # Display industry-wise counts
        print("\nBusinesses by Industry:")
        print(df.groupby("Industry").size())

    except FileNotFoundError:
        print(f"Error: File not found at {CSV_PATH}")
        print("Please check the file location.")


if __name__ == "__main__":
    main()
