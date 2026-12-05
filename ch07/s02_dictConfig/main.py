import logging.config
import settings as settings
from utils_07 import minimath

logging.config.dictConfig(settings.LOG_CONFIG)

def main():
    log = logging.getLogger(__name__)
    log.debug("Logging is configured")

    minimath.add(4,5)

if __name__ == "__main__":
    main()