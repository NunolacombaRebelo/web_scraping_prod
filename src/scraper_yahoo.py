# ==========================================================
# IMPORTS
# ==========================================================

from datetime import datetime

import yfinance as yf

from src.config_loader import (
    get_source_config
)

from src.logger import logger


# ==========================================================
# YAHOO FINANCE SCRAPER
# ==========================================================

def scrape_yahoo_finance(
    ticker: str = "AAPL"
) -> dict | None:
    """
    Collect stock market data
    from Yahoo Finance.

    Args:
        ticker: stock ticker
        symbol.

    Returns:
        Dictionary with stock
        metrics or None.
    """

    try:

        logger.info(
            "Yahoo Finance "
            "scraper started."
        )

        # Load config
        config = get_source_config(
            "Yahoo Finance"
        )

        # Create ticker object
        stock = yf.Ticker(
            ticker
        )

        logger.info(
            f"Requesting Yahoo "
            f"Finance data "
            f"for {ticker}"
        )

        # Get latest history
        hist = stock.history(
            period="1d"
        )

        # Empty dataframe check
        if hist.empty:

            logger.warning(
                f"No Yahoo data "
                f"returned for "
                f"{ticker}"
            )

            return None

        # Latest row
        latest = hist.iloc[-1]

        result = {
            "source":
                config["source_name"],

            "timestamp":
                datetime.now()
                .isoformat(),

            "ticker":
                ticker,

            "open_price":
                latest["Open"],

            "high_price":
                latest["High"],

            "low_price":
                latest["Low"],

            "close_price":
                latest["Close"],

            "volume":
                latest["Volume"]
        }

        logger.info(
            "Yahoo Finance "
            "scraping completed."
        )

        return result

    except Exception as error:

        logger.exception(
            f"Yahoo Finance "
            f"scraper failed: "
            f"{error}"
        )

        return None