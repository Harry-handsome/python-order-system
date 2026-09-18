# Python Order System

A small restaurant ordering system built in Python, backed by SQLite, with a Flask web frontend in progress.

## Features

- `Customer` / `Waiter` / `Menu` classes modeling a simple restaurant ordering flow
- Menu data lives in SQLite (`menu_items` table), grouped by category (Main Course / Drink)
- Order validation — rejects unknown menu items with a friendly message instead of crashing
- 12 passing `pytest` tests covering every class, including terminal-input flows (`monkeypatch`) and printed output (`capsys`)
- Flask web frontend (in progress)

## Tech stack

- Python 3.14
- `sqlite3` (standard library)
- `pytest`
- `Flask`

## Project structure

```
order/
├── menu.py         # Menu class — price catalog, reads from SQLite
├── waiter.py        # Waiter class — takes orders, computes totals
├── customer.py      # Customer class — terminal ordering flow
├── main.py          # CLI entry point
├── setup_db.py       # One-time script to build/seed Menu.db
├── app.py            # Flask web app (in progress)
├── test_*.py         # pytest test suite
└── CHANGES.md         # Full before/after log of bugs found and fixed while building this
```

## Running it

Install dependencies:

```
pip install pytest flask
```

Build the database (creates `Menu.db`, not committed to the repo):

```
python setup_db.py
```

Run the terminal version:

```
python main.py
```

Run the tests:

```
python -m pytest -v
```

## Notes

This project was built as a hands-on learning exercise. [CHANGES.md](CHANGES.md) has a detailed log of the bugs found along the way and how each was diagnosed and fixed — module/class name collisions, SQL injection prevention, dictionary-iteration pitfalls, working-directory-independent file paths, and more.
