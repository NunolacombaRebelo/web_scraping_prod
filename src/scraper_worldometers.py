# ==========================================================
# IMPORTS
# ==========================================================

from datetime import datetime

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from src.config_loader import (
    get_source_config
)

from src.logger import logger


# ==========================================================
# CONSTANTS
# ==========================================================

TIMEOUT = 15
MAX_RETRIES = 3
BACKOFF = 2


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/124.0.0.0 "
        "Safari/537.36"
    ),
    "Accept-Language":
        "en-US,en;q=0.9",
    "Connection":
        "keep-alive"
}


# ==========================================================
# SESSION WITH RETRY LOGIC
# ==========================================================

def build_session() -> requests.Session:

    session = requests.Session()

    retry_strategy = Retry(
        total=MAX_RETRIES,
        backoff_factor=BACKOFF,
        status_forcelist=[
            429, 500, 502, 503, 504
        ],
        allowed_methods=["GET"]
    )

    adapter = HTTPAdapter(
        max_retries=retry_strategy
    )

    session.mount(
        "https://",
        adapter
    )

    session.headers.update(
        HEADERS
    )

    return session


# ==========================================================
# FETCH HTML
# ==========================================================

def fetch_html(
    url: str,
    session: requests.Session
) -> str:

    logger.info(
        "Sending Worldometers request."
    )

    response = session.get(
        url,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    logger.info(
        f"Worldometers request "
        f"successful "
        f"(HTTP {response.status_code})"
    )

    return response.text


# ==========================================================
# CLEAN NUMBER
# ==========================================================

def clean_number(
    text: str
) -> float | None:

    text = (
        text.strip()
        .replace(",", "")
        .replace("+", "")
        .replace(" ", "")
    )

    try:
        return float(text)

    except ValueError:
        return None


# ==========================================================
# SCRAPER
# ==========================================================

def scrape_worldometers() -> dict | None:

    try:

        logger.info(
            "Worldometers "
            "scraper started."
        )

        config = get_source_config(
            "Worldometers"
        )

        session = build_session()

        html = fetch_html(
            config["url"],
            session
        )

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        table = soup.find(
            "table",
            id="main_table_countries_today"
        )

        if table is None:

            logger.warning(
                "Worldometers table "
                "not found."
            )

            return None

        tbody = table.find(
            "tbody"
        )

        rows = (
            tbody.find_all("tr")
            if tbody
            else []
        )

        for row in rows:

            cols = row.find_all(
                "td"
            )

            if (
                len(cols) > 8
                and "World"
                in cols[1]
                .text.strip()
            ):

                result = {
                    "source":
                        config[
                            "source_name"
                        ],

                    "timestamp":
                        datetime.now()
                        .isoformat(),

                    "total_cases":
                        clean_number(
                            cols[2].text
                        ),

                    "total_deaths":
                        clean_number(
                            cols[4].text
                        ),

                    "total_recovered":
                        clean_number(
                            cols[6].text
                        ),

                    "active_cases":
                        clean_number(
                            cols[8].text
                        )
                }

                logger.info(
                    "Worldometers "
                    "scraping completed."
                )

                return result

        logger.warning(
            "World row "
            "not found."
        )

        return None

    except Exception as error:

        logger.exception(
            f"Worldometers "
            f"scraper failed: "
            f"{error}"
        )

        return None