# Customer Wait Time Simulation Project

This project simulates customer service call records using Python, Faker, SQLAlchemy, SQLite, and Pandas.

The application generates fake customer support interactions and stores them in a SQLite database. The data can then be exported into CSV format for analysis and visualization.

## Features

- Generate 1000 fake customer records
- Store data in a SQLite database
- Simulate:
  - customer names
  - wait times
  - issue categories
  - timestamps
  - resolution status
- Increased wait times on Mondays and Fridays
- Export database tables to CSV files

## Technologies Used

- Python
- SQLAlchemy
- SQLite
- Faker
- Pandas

## Project Structure

```text
project-folder/
│
├── models.py
├── database.py
├── seed.py
├── export.py
├── README.md
└── .gitignore