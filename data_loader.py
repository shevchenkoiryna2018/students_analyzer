from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "students.csv"


def load_data():
    df = pd.read_csv(DATA_FILE, sep="\t")
    return df


def explore_data(df):
    print("-" * 60)
    print("Student data overview")
    print("-" * 60)

    print(f"""
First 5 records:
{df.head()}

Last 5 records:
{df.tail()}
""")

    print("-" * 60)
    print("DataFrame information:")
    print("-" * 60)

    print(f"""
DataFrame shape: {df.shape}
Number of rows: {df.shape[0]}
Number of columns: {df.shape[1]}
""")

    df.info()

    print()
    print("-" * 60)
    print("Missing values analysis")
    print("-" * 60)

    print(f"""
Missing values by column:
{df.isna().sum()}

Total missing values: {df.isna().sum().sum()}
""")

    print("-" * 60)
    print("Student group and age analysis")
    print("-" * 60)

    print(f"""
Number of students in each group:
{df["group"].value_counts()}

Number of unique age values: {df["age"].nunique()}
""")
