import logging
from utils.file_path import generate_file_path

logging.basicConfig(
    filename=generate_file_path('ch02','log_levels_warn.log'),
    level=logging.WARNING)

logging.warning("Hello warning")
logging.error("Hello error")
logging.critical("Hello critical!")
logging.debug("Hello debug")
logging.info("Hello info")