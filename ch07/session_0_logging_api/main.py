import logging
import other_mod as other_mod
from utils.file_path import generate_file_path

def main():
    """
    The main entry poin of the application
    """
    logger = logging.getLogger(name = "test")
    logger.setLevel(logging.DEBUG)
    file_path = generate_file_path('ch07', 'multi.log', True)
    file_handler = logging.FileHandler(file_path)
    logger.addHandler(file_handler)
    formatter = logging.Formatter("%(asctime)s - %(filename)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)

    logger.info("Program Started")
    result = other_mod.add(7, 8)
    logger.info("Done!")
    return result

if __name__ == "__main__" :
    main()