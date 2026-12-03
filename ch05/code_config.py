# log2file.py
import time
import logging
from utils.file_path import generate_file_path

def main():
    """
    The main entry point of the application
    """
    logger = logging.getLogger("example_app")
    logger.setLevel(logging.INFO)

    # create the logging file handler
    filename = generate_file_path('ch05', 'example.log')
    file_handler = logging.FileHandler(filename)
    fmt = ("%(asctime)s - %(name)s - %(levelname)s - %(message)s") 
    formatter = logging.Formatter(fmt=fmt)
    file_handler.setFormatter(formatter)

    # create the stream handler
    stream_handler = logging.StreamHandler()
    stream_fmt = ("%(asctime)s - %(filename)s - %(lineno)d - %(message)s") 
    stream_formatter = logging.Formatter(fmt=stream_fmt)
    stream_handler.setFormatter(stream_formatter)

    # add handler to logger object
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)

    # add log
    logger.info("Program Started")

    # pretend to do somework
    time.sleep(2)

    logger.info("Done!")

if __name__ == "__main__" : 
    main()