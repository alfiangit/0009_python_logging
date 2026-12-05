import logging
import time 
from logging.handlers import RotatingFileHandler

from utils import generate_file_path


def create_rotating_log(path):
	"""
	Create Rotating Logs
	"""
	logger = logging.getLogger("Rotating Log")
	logger.setLevel(logging.INFO)
	
	handler = RotatingFileHandler(path, maxBytes = 20, backupCount = 5)
	logger.addHandler(handler)
	
	for i in range(10) : 
		logger.info("This is test log line %s", i)
		time.sleep(1.5)
		
if __name__ == "__main__" :
	log_file = generate_file_path('ch09', 'test.log')
	create_rotating_log(log_file)
