import logging

# logging_filter_no_subclass.py
class MyFilter():
    def filter(self, record):
        if record.funcName.lower().startswith("a"):
            return False
        return True

# Here is an example function that does the same thing as the class above:
def filter(record: logging.LogRecord):
    if record.funcName.lower().startswith("a"):
        return False
    return True