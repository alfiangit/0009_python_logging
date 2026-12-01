# log2file.py
import logging
from utils.file_path import generate_file_path

logging.basicConfig(
    filename=generate_file_path('ch03','test.log'),
    level=logging.DEBUG)

logging.debug("Hello Debug")
logging.info("Hello Info")