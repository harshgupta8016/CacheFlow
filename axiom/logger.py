"""Centralized logging setup for cacheflow."""
import logging
import sys

_CONFIGURED = False


def get_logger(name: str = "cacheflow", level: int = logging.INFO) -> logging.Logger:
    """Return a configured logger instance shared across the package."""
    global _CONFIGURED
    logger = logging.getLogger(name)

    if not _CONFIGURED:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        root = logging.getLogger("cacheflow")
        root.addHandler(handler)
        root.setLevel(level)
        _CONFIGURED = True

    logger.setLevel(level)
    return logger
