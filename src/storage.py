import os
from pathlib import Path

import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
HDF5_FILE = DATA_DIR / "web_scraping_data.h5"


def normalize_source_name(source: str) -> str:
    """
    Normalize the source name to create a clean HDF5 key.
    Example: 'Yahoo Finance' -> 'yahoo_finance'
    """
    return source.lower().replace(" ", "_").replace("-", "_")


def prepare_dataframe(data: dict) -> pd.DataFrame:
    """
    Convert a scraper result dictionary into a one-row DataFrame.
    """
    values = {
        key: value
        for key, value in data.items()
        if key not in ["source", "timestamp"]
    }

    df = pd.DataFrame([{
        "timestamp": data["timestamp"],
        **values
    }])

    df["timestamp"] = df["timestamp"].astype(str)

    for col in df.columns:
        if col != "timestamp":
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def save_to_hdf5(data: dict) -> None:
    """
    Save one scraper result into the HDF5 file.
    Each source is stored under its own key.
    """

    if data is None:
        print("No data to save.")
        return

    if "source" not in data or "timestamp" not in data:
        raise ValueError("Data must contain 'source' and 'timestamp' fields.")

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    source = normalize_source_name(data["source"])
    store_key = f"/{source}"

    df_new = prepare_dataframe(data)

    if HDF5_FILE.exists():
        try:
            df_existing = pd.read_hdf(HDF5_FILE, key=store_key)
            df_combined = pd.concat(
                [df_existing, df_new],
                ignore_index=True
            )
        except KeyError:
            df_combined = df_new
    else:
        df_combined = df_new

    df_combined["timestamp"] = df_combined["timestamp"].astype(str)

    for col in df_combined.columns:
        if col != "timestamp":
            df_combined[col] = pd.to_numeric(df_combined[col], errors="coerce")

    df_combined.to_hdf(
        HDF5_FILE,
        key=store_key,
        mode="a",
        complevel=4,
        complib="blosc"
    )

    print(f"Saved {source} | {data['timestamp']}")


def load_from_hdf5(source: str) -> pd.DataFrame:
    """
    Load data from a specific source stored in the HDF5 file.
    Example: load_from_hdf5("Yahoo Finance")
    """

    source = normalize_source_name(source)
    store_key = f"/{source}"

    if not HDF5_FILE.exists():
        raise FileNotFoundError(f"HDF5 file not found: {HDF5_FILE}")

    return pd.read_hdf(HDF5_FILE, key=store_key)