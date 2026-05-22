from src.scraper_coingecko import scrape_coingecko
from src.scraper_yahoo import scrape_yahoo_finance
from src.scraper_worldometers import scrape_worldometers

from src.storage import save_to_hdf5
from src.logger import logger


def main():

    logger.info("=" * 60)
    logger.info("WEB SCRAPING PIPELINE STARTED")
    logger.info("=" * 60)

    scrapers = [
        scrape_coingecko,
        lambda: scrape_yahoo_finance("AAPL"),
        scrape_worldometers
    ]

    for scraper in scrapers:

        result = scraper()

        if result is not None:
            save_to_hdf5(result)

            logger.info(
                f"{result['source']} saved successfully."
            )

        else:
            logger.warning(
                "A scraper returned no data."
            )

    logger.info("=" * 60)
    logger.info("WEB SCRAPING PIPELINE FINISHED")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
