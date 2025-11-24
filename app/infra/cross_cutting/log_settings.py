import logging
import structlog

_logger_instance = None

def _configure_structlog() -> None:
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        cache_logger_on_first_use=True,
    )

def startup_logger(name: str) -> None:
    global _logger_instance
    _configure_structlog()
    # still create std logging handler to stdout for compatibility
    base_logger = logging.getLogger(name)
    if not base_logger.hasHandlers():
        base_logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
        handler.setFormatter(formatter)
        base_logger.addHandler(handler)
    _logger_instance = structlog.get_logger(name=name)

def get_logger():  # returns structlog logger (backwards compatible for .info/.error etc.)
    global _logger_instance
    if _logger_instance is None:
        startup_logger("default")
    return _logger_instance
