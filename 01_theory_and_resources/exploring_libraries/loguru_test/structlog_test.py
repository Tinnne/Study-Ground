import structlog
import logging

structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.add_log_level,
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.dev.ConsoleRenderer()
    ]
)

def process_listing(listing_id, proxy_ip):
    # Log with context!
    log.info("processing_listing", id=listing_id, proxy=proxy_ip)
    
    if listing_id == 13:
        # Instead of just an error message, we attach the data
        log.error("bot_block_detected", id=listing_id, action="retrying_with_new_proxy")
        return False
        
    return True

def run_scraper():
    log.info("scraper_started", version="1.0.0", env="development")
    
    for i in range(12, 15):
        success = process_listing(i, "192.168.1.1")
        if success:
            log.info("listing_saved", id=i, duration_ms=150)

if __name__ == "__main__":
    run_scraper()