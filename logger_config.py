import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def logs_config():
    logging.basicConfig(
        filename=BASE_DIR / "library.log",
        level = logging.INFO,
        format = "%(asctime)s - %(levelname)s - %(message)s"
    )