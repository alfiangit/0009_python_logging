from loguru import logger
from utils import generate_file_path

fp = generate_file_path("ch11", "formatted.log")
fmt = "{time} - {name} - {level} - {message}"

logger.add(fp, format = fmt, level = "INFO")
logger.debug("This is a debug message")
logger.info("This is an informational message")
