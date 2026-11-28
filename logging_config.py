import logging
from logging.handlers import RotatingFileHandler

def configure_logging():
    """
    Configure application-wide logging.

    Logs are written to both the console and app.log.
    The log file is rotated when it reaches 5 MB.
    """

    root_logger = logging.getLogger()
    # Avoid adding duplicate handlers if logging is configured again.
    if root_logger.handlers:
        return

    root_logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )    
    
  # Write logs to a rotating file.
    file_handler = RotatingFileHandler(
        filename="app.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=2,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    # Display logs in the terminal.
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

    logging.getLogger(__name__).info("Logging configured successfully.")
