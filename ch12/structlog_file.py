import logging
import structlog
from pathlib import Path

structlog.configure(
    processors=[
        structlog.processors.TimeStamper("%Y-%m-%d %H:%M:%S"),
        structlog.processors.add_log_level,
        structlog.processors.JSONRenderer()
    ],
    wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
    logger_factory=structlog.WriteLoggerFactory(
                        file=Path("ch12/output/app").with_suffix(".log").open("wt")
        )
    )

logger = structlog.get_logger()
logger.info("This is an info message")