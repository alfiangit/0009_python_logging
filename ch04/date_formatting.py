# log2file.py
import logging
from utils.file_path import generate_file_path


# create custom logger
logger = logging.getLogger(name="datemft")
logger.setLevel(logging.DEBUG)

# creating handler and add handler
filename = generate_file_path("ch04", "datefmt_r1.log")
file_handler = logging.FileHandler(filename)
logger.addHandler(file_handler)

# add formatter
datefmt = "%a %d %b %Y"
fmt = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
# datefmt = "%a %d %b %Y" #0
datefmt = "%d/%m/%y %H:%M:%S"  # 1
formatter = logging.Formatter(fmt=fmt, datefmt=datefmt)
file_handler.setFormatter(formatter)

# add log
logger.debug("Hello debug")
logger.info("Hello info")
