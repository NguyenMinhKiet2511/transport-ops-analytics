"""Thiết lập logging dùng chung: vừa in ra màn hình, vừa ghi vào logs/."""

import logging
from datetime import datetime

from ingestion.config import LOG_DIR


def get_logger(name):
    """Trả về logger tên `name`, ghi vào logs/<name>_<ngày>.log."""
    logger = logging.getLogger(name)
    if logger.handlers:          # đã thiết lập rồi thì dùng lại, tránh in mỗi dòng 2 lần
        return logger

    LOG_DIR.mkdir(exist_ok=True)
    logger.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s | %(levelname)-7s | %(message)s")

    log_file = LOG_DIR / f"{name}_{datetime.now():%Y%m%d}.log"
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(fmt)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(fmt)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger