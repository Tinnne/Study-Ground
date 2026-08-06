import sys
from loguru import logger


logger.add("test.log", rotation="10 MB", retention="30 days", level="INFO")

@logger.catch
def process_listing(listing_id):
    if listing_id == 13:
        raise ValueError("Simulated OLX ANTI BOT")
    
    logger.info(f"Succesfully processed listing: {listing_id}")
    return True


def run_scraper():
    logger.info("Starting OLX Scraper v1.0.0")
    
    proxies = ["1.1.1.1", "2.2.2.2", "3.3.3.3"]
    
    for i in range(10, 1000):
        try:
            # Using a warning for things that aren't errors but are "suspicious"
            if i % 2 == 0:
                logger.warning(f"Proxy latency high on {proxies[0]}")
            
            process_listing(i)
            
        except Exception:
            # We don't need to print the error; @logger.catch handled it!
            logger.error(f"Failed to process {i}. skipping...")

if __name__ == "__main__":
    run_scraper()
    logger.success("Scraping session completed!")
