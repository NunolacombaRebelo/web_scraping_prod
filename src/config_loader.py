# Import Path to create dynamic file paths
from pathlib import Path

# Import pandas to read the CSV file
import pandas as pd


# ==========================================================
# PROJECT PATHS
# ==========================================================

# Get project root folder automatically
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Config folder path
CONFIG_DIR = PROJECT_ROOT / "config"

# Configuration file path
CONFIG_FILE = CONFIG_DIR / "Web_Sources.csv"


# ==========================================================
# LOAD FULL CONFIGURATION FILE
# ==========================================================

def load_sources_config() -> pd.DataFrame:
    """
    Load the web scraping configuration CSV file.
    """

    # Check if file exists
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            f"Config file not found: {CONFIG_FILE}"
        )

    # Read CSV
    df_config = pd.read_csv(
        CONFIG_FILE,
        sep=";"
    )
    return df_config


# ==========================================================
# GET SPECIFIC SOURCE CONFIGURATION
# ==========================================================

def get_source_config(source_name: str) -> dict:
    """
    Return the configuration for a specific source.

    Example:
    get_source_config("CoinGecko")
    """

    # Load full config table
    df_config = load_sources_config()

    # Find selected source
    source_row = df_config[
        df_config["source_name"].str.lower()
        == source_name.lower()
    ]

    # Raise error if source not found
    if source_row.empty:
        raise ValueError(
            f"Source not found in config: {source_name}"
        )

    # Convert row to dictionary
    return source_row.iloc[0].to_dict()