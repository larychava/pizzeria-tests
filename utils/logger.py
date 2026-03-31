import logging
from logging.handlers import RotatingFileHandler
import allure
from allure_commons.types import AttachmentType


LOG_FORMAT = "[%(levelname)s][%(asctime)s][%(name)s] %(message)s"


class AllureHandler(logging.Handler):
    """Преобразует INFO‑логи в шаги Allure."""
    def emit(self, record):
        if record.levelno == logging.INFO:
            allure.attach(
                record.getMessage(),
                name="Шаг",
                attachment_type=AttachmentType.TEXT
            )


def setup_logger():
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(LOG_FORMAT)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    file_handler = RotatingFileHandler(
        "test.log", maxBytes=5_000_000, backupCount=3, encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    allure_handler = AllureHandler()
    allure_handler.setLevel(logging.INFO)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.addHandler(allure_handler)

    return logger
