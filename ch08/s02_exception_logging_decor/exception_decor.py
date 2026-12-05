import functools
import logging
from utils import generate_file_path

def create_logger():
    """
    Create logging object and returns it
    """
    logger = logging.getLogger("example_logger")
    logger.setLevel(logging.INFO)

    # create the logging file handler
    fn = generate_file_path('ch08', 'test_session_1.log')
    fh = logging.FileHandler(fn)
    fmt = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    formatter = logging.Formatter(fmt)
    fh.setFormatter(formatter)

    # add handler to logger object
    logger.addHandler(fh)
    return logger

def exception(function):
    """
    A decorator that wraps the passed in function and logs
    exceptions should one occur
    """

    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        logger = create_logger()
        try:
            return function(*args, **kwargs)
        except : 
            # log the exception
            err = "There was an exception in "
            err += function.__name__
            logger.exception(err)

            # re raise the exception
            raise

    return wrapper