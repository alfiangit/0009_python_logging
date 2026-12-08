from loguru import logger
from utils import generate_file_path

@logger.catch
def silly_function(x, y, z):
    return 1 / (x + y + z)

def main():
    fp = generate_file_path("ch11", "exception1.log")
    fmt = "{time:HH:mm:ss} - {name} - {level} - {message}"
    logger.add(fp, format = fmt, level = "INFO")
    logger.info("Application Starting")
    silly_function(5, 1, 2)
    logger.info("Finished")

if __name__ == "__main__": 
    main()