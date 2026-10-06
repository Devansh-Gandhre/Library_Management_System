import logging
def logs_config():
    logging.basicConfig(
        filename = "Course/Projects/Library_Management_System/library.log",
        level = logging.INFO,
        format = "%(asctime)s - %(levelname)s - %(message)s"
    )