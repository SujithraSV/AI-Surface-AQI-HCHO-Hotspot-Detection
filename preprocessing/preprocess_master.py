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