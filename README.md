# User Payout Management System

## Introduction

This is a backend application built using **Python, Flask, SQLAlchemy, and SQLite**. It manages users, sales, payouts, withdrawals, and payout recovery. The project follows a simple layered architecture by separating routes and business logic.

## Features

* Add Users
* Generate Sales
* Process 10% Advance Payouts
* Approve/Reject Sales (Reconciliation)
* Withdraw Available Balance
* Recover Failed Payouts
* Prevent Duplicate Advance Payouts
* 24-Hour Withdrawal Restriction

## Tech Stack

* Python
* Flask
* Flask-SQLAlchemy
* SQLite
* Postman

## Project Structure

```text
payout-management/
│
├── app.py
├── models.py
├── config.py
├── requirements.txt
├── README.md
│
├── routes/
│   ├── users.py
│   ├── sales.py
│   └── payouts.py
│
└── services/
    ├── advance_service.py
    ├── reconciliation_service.py
    ├── withdrawal_service.py
    └── recovery_service.py
```

## Installation

### Clone the Repository

```bash
git clone <https://github.com/Karansri123/payout-management>
cd payout-management
```

### Create and Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

The server will start at:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint                |
| ------ | ----------------------- |
| POST   | `/users`                |
| POST   | `/sales`                |
| POST   | `/advance-payout`       |
| PUT    | `/sales/<id>/reconcile` |
| POST   | `/withdraw`             |
| POST   | `/recover/<id>`         |

