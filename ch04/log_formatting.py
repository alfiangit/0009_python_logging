# log2file.py
import logging
from utils.file_path import generate_file_path

# create custom logger
logger = logging.getLogger(name="test")
logger.setLevel(logging.DEBUG)

# creating handler and add handler
filename = generate_file_path('ch04', 'formatted.log')
file_handler = logging.FileHandler(filename)
logger.addHandler(file_handler)

# add formatter
formatter = logging.Formatter(
    ("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
)
file_handler.setFormatter(formatter)

# adding the log
logger.debug("Hello Debug")
logger.info("Hello info")