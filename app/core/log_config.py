import sys
import logging

from loguru import logger

from .config import settings

from util import bale_sink





class InterceptHandler(logging.Handler):
    """Redirect standard logging records to Loguru."""

    def emit(self, record: logging.LogRecord) -> None:
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = logging.currentframe(), 2
        while frame and frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(
            depth=depth,
            exception=record.exc_info,
        ).log(level, record.getMessage())


def logging_setup() -> None:
    """
    Central logging configuration.
    Must be called BEFORE app startup.
    """

    # 1️⃣ Remove Loguru default handler
    logger.remove()

    # 2️⃣ Add Loguru sink(s)
    if settings.DEV == "1":
        logger.add(
            sys.stderr,
            level="DEBUG",
            format=(
                "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
                "<level>{level: <8}</level> | "
                "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
                "<level>{message}</level>"
            ),
            enqueue=True,
            backtrace=True,
            diagnose=True,
        )
    else:
        logger.add(
            sys.stdout,
            level="INFO",
            serialize=True,  # ✅ structured JSON logs in prod
            enqueue=True,
        )
    logger.add(
        bale_sink,
        level="INFO",
        enqueue=True,
    )

    # 3️⃣ Force stdlib logging → Loguru
    logging.basicConfig(
        handlers=[InterceptHandler()],
        level=logging.INFO,
        force=True,  # ✅ THIS IS CRITICAL
    )

    # 4️⃣ Disable uvicorn handlers, let them propagate
    for name in (
        "uvicorn",
        "uvicorn.error",
        "uvicorn.access",
        "fastapi",
        "starlette",
    ):
        _logger = logging.getLogger(name)
        _logger.handlers.clear()
        _logger.propagate = True
