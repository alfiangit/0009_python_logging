from loguru import logger
from utils import generate_file_path

fmt = "{time} - {name} - {level} - {message}"
fp = generate_file_path("ch11", "rotated.log")
logger.add(fp, 
           format=fmt,
           level="DEBUG", 
           rotation="50B", 
           compression="zip")
logger.debug("This is a debug message")
logger.info("This is an infromational message")
for i in range(10):
    logger.info(f"Log Message {i}")