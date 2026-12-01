# log2file_handler.py
import logging
from utils.file_path import generate_file_path

# Create custom logger
logger = logging.getLogger(name="test")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler(generate_file_path("ch03", "test_handler.log"))

# add handler to logger
logger.addHandler(file_handler)

logger.debug("Hello debug")
logger.info("Hello info")
