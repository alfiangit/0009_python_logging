# simple_timed_rotation.yp

import logging
import time

from logging.handlers import TimedRotatingFileHandler

from utils import generate_file_path

def created_time_rotating_log(path):
    logger = logging.getLogger("Rotating Log")
    logger.setLevel(logging.INFO)

    handler = TimedRotatingFileHandler(path, 
                                       when="m",
                                       interval=1,
                                       backupCount=5)
    logger.addHandler(handler)

    for i in range(6):
        logger.info("This is a test!")
        time.sleep(75)

if __name__ == "__main__":
    log_file = generate_file_path('ch09', 'timed_test.log')
    created_time_rotating_log(log_file)
