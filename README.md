# Congressional Trade Disclosure Analysis Tool (CLI Prototype – Assignment 5)

## Overview

This project is a command-line prototype for a Congressional Trade Disclosure Analysis Tool. The purpose of the application is to allow users to record and review publicly disclosed congressional stock trades in a structured format.

In this version of the application, the internal data structure has been refactored to improve data organization and integrity. Each trade record is now represented as a Python dictionary, and all records are stored in a master list. The external behavior of the program remains identical to the previous version, maintaining the same menu-driven command-line interface.

This assignment demonstrates how an application's internal data model can be improved without changing how users interact with the program.

---

## Features

The CLI application provides three primary actions through a menu-driven interface.

### 1. Add a Trade

Users can enter details for a new congressional trade disclosure. The application prompts the user for the following fields:

* Representative name
* Trade date
* Disclosure date
* Ticker symbol
* Asset type
* Transaction type
* Amount minimum
* Amount maximum
* Data source

The entered information is stored as a dictionary and appended to the application's master list.

---

### 2. List All Trades

The program displays all stored trades in a clear, human-readable format. Each trade is printed with its associated fields, making it easy to review the stored data.

---

### 3. Exit

The user can safely terminate the program using the exit option. The menu continuously loops until the user chooses to exit.

---

## Data Structure

All trade records are stored in a global list called `TRADES`.

Each trade is represented as a dictionary with keys corresponding to the fields defined in the project plan.

Example structure:

```python
{
    "representative": "Nancy Pelosi",
    "trade_date": "2024-01-10",
    "disclosure_date": "2024-01-20",
    "ticker": "NVDA",
    "asset_type": "Stock",
    "transaction_type": "Purchase",
    "amount_min": "1000",
    "amount_max": "5000",
    "source": "Public Disclosure"
}
```

The `list_trades()` function iterates through the list of dictionaries and prints the contents in a readable format.

---

## Running the Application

1. Ensure Python is installed on your system.
2. Open a terminal in the project directory.
3. Run the script:

```bash
python app.py
```

The program will display an interactive menu allowing you to add trades, view stored trades, or exit the application.

---

## Project Structure

```
project-folder/
│
├── app.py
└── README.md
```

---

## Purpose of This Assignment

This assignment focuses on improving the internal structure of the application by:

* Representing each data record as a Python dictionary
* Managing all records through a list of dictionaries
* Refactoring the listing function to iterate over structured data
* Maintaining identical behavior from the user’s perspective

This refactor prepares the application for future enhancements such as persistent storage and a web-based interface.
