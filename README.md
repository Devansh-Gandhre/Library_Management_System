# Library Management System

A Python-based Library Management System built using Object-Oriented Programming (OOP), Tkinter, and JSON-based data persistence. The application provides a graphical interface for managing multiple libraries, books, members, and borrowing activities, with borrowing history, overdue fines, logging, and statistical insights.

## Screenshots

### Home Screen
![Library Management System Home Screen](screenshots/home.png)

### Statistics Dashboard
![Library Management System Statistics Dashboard](screenshots/dashboard.png)

## Features

### Library Management
- Create, view, rename, search, display, and delete libraries.
- Manage books across multiple libraries.
- Reject duplicate library names using case-insensitive matching.
- Suggest existing library names in forms, filtered as you type.
- View the books associated with a library.

### Book Management
- Add and remove books.
- Search for books within a library or across the entire system.
- Count the books in a library.
- View all currently available books across libraries, including title, author, ISBN, and library name.
- Track whether books are available or borrowed.
- Reject duplicate ISBNs within the same library.

### Member Management
- Create, search, view, and delete members.
- Reject duplicate member IDs.
- View individual member borrowing histories.
- Prevent deletion of members with active loans.

### Borrowing and Returns
- Borrow and return books through the graphical interface.
- Choose the borrowing duration in days for each loan.
- Calculate due dates based on the selected borrowing duration.
- Prevent borrowing unavailable books or borrowing the same book twice.
- Track borrowing dates, due dates, and return dates.
- Calculate overdue fines at ₹10 per day when a book is returned.
- View currently borrowed books.

### Borrowing History
- Maintain member-level and system-wide borrowing histories.
- View individual member borrowing histories.

### Dashboard and Analytics
- View statistics for total libraries, books, members, available books, and borrowed books.
- Track overdue books.
- Identify the most-borrowed books and most popular genres based on borrowing history.
- Refresh statistics after borrowing activity.

### Input Validation
- Validate required fields and reject empty inputs.
- Handle non-numeric IDs and invalid borrowing durations with user-facing messages.
- Reject invalid values where applicable.

### Data Persistence
- Store library and book data in `library_data.json`.
- Store member information and borrowing records in `member_data.json`.
- Save changes to JSON files as application data is updated.
- Reconstruct application objects from saved JSON data at startup.
- Initialize sample data when starting without existing data files.

On the first run, the application initializes sample data containing:
- **5 libraries**
- **27 books**
- **10 members**

### Logging
- Record application events, warnings, and errors using Python's `logging` module.
- Write runtime log messages to `library.log` to help diagnose problems.

### Graphical User Interface
- Provide a desktop GUI built with Tkinter.
- Navigate features using a sidebar, forms, buttons, tables, and Back buttons.
- Display feedback messages for relevant validation errors and operations.

## Technologies Used

- **Python 3.10+** — application logic and OOP design
- **Tkinter** — graphical user interface
- **JSON** — data serialization and persistence
- **Logging** — runtime event tracking and diagnostics
- **Git and GitHub** — version control and source-code hosting

## Project Structure

```text
Library_Management_System/
├── main.py
├── gui.py
├── models.py
├── operations.py
├── dashboard.py
├── data_manager.py
├── logger_config.py
├── seed_data.py
├── screenshots/
│   ├── home.png
│   └── dashboard.png
├── library_data.json   # Generated at runtime
├── member_data.json    # Generated at runtime
├── library.log         # Generated at runtime
├── .gitignore
└── README.md
```

### File Responsibilities

| File | Description |
|---|---|
| `main.py` | Application entry point; configures startup, loads data, and launches the GUI. |
| `gui.py` | Implements the Tkinter interface and connects user interactions to application operations. |
| `models.py` | Defines the `Library`, `Book`, `Member`, and `BorrowingRecord` classes. |
| `operations.py` | Implements the core library, book, member, borrowing, and return operations. |
| `dashboard.py` | Calculates library statistics and borrowing analytics. |
| `data_manager.py` | Handles JSON serialization, data loading, and object reconstruction. |
| `logger_config.py` | Configures application logging. |
| `seed_data.py` | Provides initial sample libraries, books, and members. |

## Requirements

- Python 3.10 or later.
- Tkinter, which is included with most Python installations. On some Linux distributions, you may need to install `python3-tk`.
- No third-party Python packages are required when running the application with the standard-library dependencies described above.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Devansh-Gandhre/Library_Management_System.git
```

### 2. Navigate to the project directory

```bash
cd Library_Management_System
```

### 3. Run the application

```bash
python main.py
```

The application initializes its data and launches the graphical interface. On the first run, it creates the expected JSON data files and populates them with sample data. On subsequent runs, it loads the saved data.

## Data Files and Persistence

- `library_data.json` stores library and book information.
- `member_data.json` stores member information, active loans, and borrowing history.
- `library.log` stores runtime log messages.

These files are generated at runtime and are not included in the repository.

**Important data-handling notes:**
- Keep both JSON files together to preserve your saved application data.
- Back up the JSON files before modifying them manually.
- If one data file is missing, the application's initialization or recovery behavior may regenerate sample data and overwrite the other file.
- If a data file contains invalid information, such as a malformed date, startup may fail and the error may be recorded in `library.log`.
- Correct invalid data carefully rather than deleting files, because deleting them can result in loss of saved data.

## Known Limitations

- There is no automated test suite; the application has been tested manually through the GUI.
- Data is written directly to JSON files without a backup or transactional recovery mechanism.
- Corrupted or manually modified data files may prevent the application from starting successfully.
- Recovery from inconsistent or corrupted saved data is limited.

## Future Improvements

Potential improvements include:
- Automated tests for core operations and edge cases.
- More robust recovery from corrupted or inconsistent data files.
- More advanced book search and filtering.
- Additional dashboard visualizations.
- AI-powered book recommendations based on borrowing history and book genres.
- Natural-language book search, allowing users to find books using conversational queries.
- An AI librarian assistant to answer questions about the library catalogue and help users discover books.

## Author

**Devansh Gandhre**

B.Tech Computer Engineering Student

GitHub: [Devansh-Gandhre](https://github.com/Devansh-Gandhre)

---

This project was developed as a practical exercise in Object-Oriented Programming, modular Python development, GUI design, file-based persistence, logging, and application-level data management.