from exception_logger import logger
from exception_decor import exception

@exception(logger)
def zero_divide():
    1 / 0

if __name__ == "__main__" : 
    zero_divide()