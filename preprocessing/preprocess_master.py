from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "datasets"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def load_csv_files(folder):
    """Load all CSV files from a dataset folder."""
    files = list(folder.glob("*.csv"))

    if not files:
        print(f"No CSV files found in {folder}")
        return None

    frames = []

    for file in files:
        print(f"Reading: {file.name}")
        df = pd.read_csv(file)
        frames.append(df)

    return pd.concat(frames, ignore_index=True)


def basic_cleaning(df):
    """Perform basic cleaning on a dataset."""
    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove completely empty rows
    df = df.dropna(how="all")

    return df


def main():
    print("AI-Based Surface AQI Prediction and HCHO Hotspot Detection")
    print("-" * 60)

    datasets = {}

    for name in ["Sentinel5P", "ERA5", "CPCB", "MODIS"]:
        folder = DATA_DIR / name
        df = load_csv_files(folder)

        if df is not None:
            df = basic_cleaning(df)
            datasets[name] = df

            print(
                f"{name}: {df.shape[0]} rows × "
                f"{df.shape[1]} columns"
            )

    print("\nDataset discovery and basic preprocessing completed.")

    # Save individual cleaned datasets
    for name, df in datasets.items():
        output_file = OUTPUT_DIR / f"{name.lower()}_cleaned.csv"
        df.to_csv(output_file, index=False)
        print(f"Saved: {output_file}")


if __name__ == "__main__":
    main()

"""from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "datasets"
OUTPUT_DIR = ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


def clean_dataframe(df):
    """
    #Basic cleaning required by the research methodology.
"""

    df = df.copy()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(".", "_")
    )

    # Convert possible date columns
    date_candidates = ["date", "datetime", "timestamp"]

    for col in date_candidates:
        if col in df.columns:
            df["date"] = pd.to_datetime(
                df[col],
                errors="coerce"
            )
            break

    if "date" in df.columns:
        df["date"] = df["date"].dt.floor("D")

    # Convert numeric columns where possible
    for col in df.columns:
        if col not in ["date", "station", "city"]:
            df[col] = pd.to_numeric(df[col], errors="ignore")

    # Replace infinite values
    df = df.replace([np.inf, -np.inf], np.nan)

    return df


def normalize_numeric(df, exclude=None):
    """
    #Min-Max normalization.
"""

    if exclude is None:
        exclude = []

    df = df.copy()

    numeric_cols = df.select_dtypes(
        include=[np.number]
    ).columns

    for col in numeric_cols:
        if col in exclude:
            continue

        min_value = df[col].min()
        max_value = df[col].max()

        if pd.notna(min_value) and pd.notna(max_value):
            if max_value != min_value:
                df[col] = (
                    (df[col] - min_value)
                    / (max_value - min_value)
                )

    return df


def main():

    cpcb_file = DATA_DIR / "CPCB" / "cpcb_air_quality.csv"

    if not cpcb_file.exists():
        print(f"ERROR: CPCB file not found:")
        print(cpcb_file)
        return

    print("Loading CPCB dataset...")

    df = pd.read_csv(cpcb_file)

    print("Original shape:", df.shape)

    df = clean_dataframe(df)

    print("After cleaning:", df.shape)

    # Remove rows with no date
    if "date" in df.columns:
        df = df.dropna(subset=["date"])

    # Fill numerical missing values with median
    numeric_cols = df.select_dtypes(
        include=[np.number]
    ).columns

    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    # Sort chronologically
    if "date" in df.columns:
        df = df.sort_values("date")

    output = OUTPUT_DIR / "cpcb_cleaned.csv"
    df.to_csv(output, index=False)

    print("\nSaved:")
    print(output)

    print("\nFinal shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())


if __name__ == "__main__":
    main()""" 