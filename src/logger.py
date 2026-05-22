# ==========================================================
# IMPORTS
# ==========================================================

import logging
from pathlib import Path


# ==========================================================
# PROJECT PATHS
# ==========================================================

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Logs folder
LOGS_DIR = PROJECT_ROOT / "logs"

# Log file path
LOG_FILE = LOGS_DIR / "scraper.log"


# ==========================================================
# CREATE LOGS FOLDER
# ==========================================================

# Create logs folder if it does not exist
LOGS_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================================
# LOGGER CONFIGURATION
# ==========================================================

logging.basicConfig(
    level=logging.INFO,

    format=(
        "%(asctime)s "
        "[%(levelname)s] "
        "%(message)s"
    ),

    handlers=[
        logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        ),

        logging.StreamHandler()
    ]
)


# ==========================================================
# LOGGER OBJECT
# ==========================================================

logger = logging.getLogger(__name__)