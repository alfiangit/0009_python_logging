import sys
from loguru import logger

logger.remove()

fmt = ("<blue>{time}</blue> - "
"<green>{name}</green> - "
"{level} - {message}")

logger.add(sys.stdout, format=fmt, level="DEBUG")
logger.debug("This is a debug message")
logger.info("This is an informational message")