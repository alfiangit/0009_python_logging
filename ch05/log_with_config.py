import logging
import logging.config
import time
from utils.file_path import generate_file_path

def main():
    logging_conf_path = generate_file_path('ch05', 'logging.conf', False)
    
    logging.config.fileConfig(logging_conf_path)
    logger = logging.getLogger("example_app")

    logger.info("Program Started")
    time.sleep(2)
    logger.info("Done")

if __name__ == "__main__" : 
    main()