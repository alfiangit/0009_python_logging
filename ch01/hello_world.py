import logging
from utils.file_path import generate_file_path

logging.basicConfig(
    filename=generate_file_path('ch01','hello.log'),
    level=logging.INFO)

logging.debug("Hello debug")
logging.info("Hello info")
logging.error("Hello error!!!")