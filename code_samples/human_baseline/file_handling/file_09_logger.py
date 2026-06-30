import logging
import os


def get_logger(log_file_path: str) -> logging.Logger:
    logger = logging.getLogger(log_file_path)
    if not logger.handlers:
        handler = logging.FileHandler(log_file_path, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


def write_log(message: str, log_file_path: str) -> None:
    get_logger(log_file_path).info(message)
