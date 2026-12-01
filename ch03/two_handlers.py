import logging
from utils.file_path import generate_file_path

# Create custom logger
logger = logging.getLogger(name="test")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler(generate_file_path("ch03", "two_handlers.log"))
stream_handler = logging.StreamHandler()

# add handler to logger
logger.addHandler(file_handler)
logger.addHandler(stream_handler)
logger.debug("Hello debug")
logger.info("Hello info")
