# Personal Journal Manager

## 1. Project Description
The **Personal Journal Manager** is a simple Python-based application that allows users to write, view, search, and delete personal journal entries. Each entry is automatically saved with the current date and time in a text file named `journal.txt`.

This project demonstrates the use of file handling, loops, conditional statements, and Python modules.

## 2. Features

- **Add a New Entry:** Write and save a journal entry with the current date and time.
- **View All Entries:** Display all saved journal entries.
- **Search for an Entry:** Search for a keyword or date in the journal.
- **Delete All Entries:** Delete the complete journal after confirmation.
- **Exit:** Close the application safely.

## 3. Technologies Used

- **Programming Language:** Python
- **Modules:** `os` and `datetime`
- **File Handling:** Text file (`journal.txt`)
- **Concepts:** `while` loop, `if-elif-else`, functions of modules, file reading and writing, and user input.

## 4. Requirements

- Python 3.x
- A Python editor, such as IDLE, VS Code, or PyCharm
- No external libraries are required.

## 5. How to Run the Project

1. Save the Python code in a file named `journal_manager.py`.
2. Open a terminal or command prompt.
3. Navigate to the folder containing the file.
4. Run the following command:

```bash
python journal_manager.py
```

5. Select an option from the menu to use the application.

## 6. Menu Options

| Option | Description |
|---|---|
| 1 | Add a new journal entry |
| 2 | View all journal entries |
| 3 | Search for an entry using a keyword or date |
| 4 | Delete all journal entries |
| 5 | Exit the application |

## 7. Sample Output

```text
Welcome to Personal Journal Manager!
1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit

Enter your choice: 1
Enter your journal entry: Today was a good day.
Entry added successfully!
```

### Example of Saved Data

```text
[2026-10-29 17:30:00]
Today was a good day.
```

*Note: The displayed date and time are examples. The program records the actual date and time when an entry is saved.*

## 8. File Structure

```text
Personal-Journal-Manager/
│
├── journal_manager.py
├── journal.txt
└── README.md
```

- `journal_manager.py` — Contains the Python program.
- `journal.txt` — Stores journal entries and timestamps.
- `README.md` — Contains project information and instructions.

The `journal.txt` file is created automatically when the first entry is added.

## 9. Working of the Project

1. The program displays a menu.
2. The user selects an operation.
3. The program performs the selected task.
4. Journal entries are saved in a text file.
5. The program continues until the user selects Exit.

## 10. Advantages

- Easy to use and understand.
- Saves entries permanently in a local text file.
- Automatically records the date and time.
- Allows quick keyword-based searching.
- Does not require an internet connection or external libraries.

## 11. Limitations

- Entries are stored in a plain-text file.
- The search option displays the entire journal if a keyword is found, rather than only the matching entry.
- Deleting all entries permanently removes the journal file.
- The program does not provide password protection or encryption.

## 12. Future Improvements

- Add password protection.
- Display only matching entries during searches.
- Add an option to edit individual entries.
- Organize entries by date.
- Add a graphical user interface (GUI).

## 13. Conclusion

The Personal Journal Manager is a beginner-friendly Python project that demonstrates practical file handling and menu-driven programming. It provides a simple way to maintain personal journal entries and helps develop fundamental Python programming skills.
