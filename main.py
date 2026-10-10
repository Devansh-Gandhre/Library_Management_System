# from datetime import date
import json as j
import logging
import sys
from data_manager import load_library_data, load_member_data, save
# from operations import run_menu
from logger_config import logs_config
from seed_data import seed_system_data, seed_member_data
from gui import run_gui

logs_config()

logging.info("Library Management System started")
# print("\n")
# print(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~WELCOME TO LIBRARY MANAGEMENT SYSTEM~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(f"Todays Date: {date.today()}")

system_data = seed_system_data()
member_data = seed_member_data()

try:
    loaded_system_data = load_library_data()
    loaded_member_data = load_member_data(loaded_system_data)
except Exception as e:
    if isinstance(e,FileNotFoundError):
        save(system_data, member_data)
        logging.info("JSON files not found. Creating initial library data.")
    elif isinstance(e, j.JSONDecodeError):
        logging.error(f"JSON files have been corrupted: {e}")
        sys.exit(f"Exiting program (Reason: Corrupted JSON data - {e})")
    else:
        logging.error(f"Exiting Program - Error occurred {e}")
        sys.exit()
else:
    system_data = loaded_system_data
    member_data = loaded_member_data
    logging.info("JSON files were loaded properly")

# GUI mode:
# run_menu(system_data, member_data)
run_gui(system_data, member_data)