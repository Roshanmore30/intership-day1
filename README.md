
# Business Data Baseline Analysis

## Project Overview

This project performs basic analysis of business data
using Python and Pandas.

It reads business records from a CSV file and provides
information about the dataset.

## Technologies Used

- Python
- Pandas
- CSV

## Project Structure

```text
Intership/
├── src/
│   └── baseline.py
├── data.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## Features

- Read business records from CSV.
- Display dataset columns.
- Check dataset dimensions.
- Identify data types.
- Identify missing values.
- Count businesses by city.
- Count businesses by industry.

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Execution

Run the following command from the project root:

```bash
python src/baseline.py
```

## Dataset Schema

| Column | Description |
|---|---|
| Business | Business name |
| City | Business location |
| Industry | Business category |
| Domain | Example business domain |

## Limitations

- Uses a local CSV file.
- Currently performs basic descriptive analysis.
- Does not connect to a live business database.
