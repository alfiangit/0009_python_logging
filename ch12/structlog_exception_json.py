import logging
import structlog

structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="%Y-%m-%d %H:%M:%S"),
        structlog.processors.add_log_level,
        structlog.processors.JSONRenderer(),

    ],
    wrapper_class=structlog.make_filtering_bound_logger(logging.INFO)
)

logger = structlog.get_logger()
logger.info("A message before exception")

try : 
    10 / 0
except : 
    logger.exception("You can't divide by zero")