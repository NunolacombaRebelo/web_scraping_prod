# ==========================================================
# IMPORTS
# ==========================================================

import requests
from datetime import datetime

from src.config_loader import (
    get_source_config
)

from src.logger import logger


# ==========================================================
# COINGECKO SCRAPER
# ==========================================================

def scrape_coingecko() -> dict | None:

    try:

        logger.info(
            "CoinGecko scraper "
            "started."
        )

        config = get_source_config(
            "CoinGecko"
        )

        url = (
            "https://api.coingecko.com"
            "/api/v3/simple/price"
            "?ids=bitcoin"
            "&vs_currencies=usd"
            "&include_market_cap=true"
            "&include_24hr_vol=true"
        )

        logger.info(
            "Sending CoinGecko "
            "request."
        )

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        logger.info(
            "CoinGecko request "
            "successful."
        )

        data = response.json()

        result = {
            "source":
                config["source_name"],

            "timestamp":
                datetime.now()
                .isoformat(),

            "bitcoin_price_usd":
                data["bitcoin"]["usd"],

            "bitcoin_market_cap":
                data["bitcoin"][
                    "usd_market_cap"
                ],

            "bitcoin_volume_24h":
                data["bitcoin"][
                    "usd_24h_vol"
                ]
        }

        logger.info(
            "CoinGecko scraping "
            "completed."
        )

        return result

    except Exception as error:

        logger.exception(
            f"CoinGecko scraper "
            f"failed: {error}"
        )

        return None