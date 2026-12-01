import logging
from utils.file_path import generate_file_path

logger = logging.getLogger(name="formatting")
logger.setLevel(logging.DEBUG)

filename = generate_file_path("ch04", "formatting_r2.log")
file_handler = logging.FileHandler(filename)

# add hander to the logger
logger.addHandler(file_handler)

# add formatter
# previously
# fmt = ("%(asctime)s - %(filename)s - %(lineno)d - %(message)s") #0
# fmt = ("%(asctime)s - %(filename)s - line_number: %(lineno)d - %(message)s") #r1

fmt = "%(asctime)s - %(pathname)s - %(module)s - %(message)s"
formatter = logging.Formatter(fmt)
file_handler.setFormatter(formatter)

# log messages
logger.debug("Hello debug")
logger.info("Hello info")
