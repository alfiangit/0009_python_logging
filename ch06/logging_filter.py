# logging_filter.py
import logging

class MyFilter(logging.Filter):
    def filter(self, record):
        if record.funcName.lower().startswith("a"):
            return False
        return True