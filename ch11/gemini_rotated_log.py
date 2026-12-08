from loguru import logger
from utils import generate_file_path

fmt = "{time} - {name} - {level} - {message}"
fp = generate_file_path("ch11", "app.log")

logger.add(
    fp,
    format=fmt,
    level="INFO",
    rotation="1 week",       # Rotates every 1 week (also supports "1 day", "1 month", "00:00", etc.)
    retention="4 weeks",     # Deletes archives older than 4 weeks (or pass an integer like 10 to keep 10 files)
    compression="zip",       # Compresses each rotated log file into a .zip
)

logger.debug("This is a debug message")
logger.info("This is an infromational message")
for i in range(10):
    logger.info(f"Log Message {i}")