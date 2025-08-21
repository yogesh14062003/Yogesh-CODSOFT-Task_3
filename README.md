# Contact Management System

A simple, interactive CLI Contact Book written in Python. It lets you add, view, search, update, and delete contacts in-memory during a session.

## Features

- Add new contacts (name, phone, email, address)
- View all saved contacts
- Search by name or phone number
- Update an existing contact (skip fields to keep current values)
- Delete a contact with confirmation

## Requirements

- Python 3.10+

## How to Run

From the project folder:

```powershell
# Run the app
python contact_book.py
```

If you're using the provided virtual environment path from VS Code, you can also run:

```powershell
C:/Users/Hp/Yogesh-codsot-task3/.venv/Scripts/python.exe contact_book.py
```

## Notes

- Data is stored in memory only for the current run (no file/database persistence).
- The program shows helpful messages when the contact list is empty or no results are found.

## Code Structure

- `contact_book.py` — The CLI app containing `Contact` and `ContactManager` classes and a simple menu-driven `main()` loop.
