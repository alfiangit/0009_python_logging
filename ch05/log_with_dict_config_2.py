import logging
import time
import logging_settings

def main() : 
    logger = logging.getLogger("example_app2")

    logger.info("Program Started")
    time.sleep(3)
    logger.info("Done!")

if __name__ == "__main__" : 
    main()