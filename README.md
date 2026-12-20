# Bank Transaction Management System

## 📌 Project Overview

The **Bank Transaction Management System** is a menu-driven Python application designed to manage basic banking operations such as account creation, deposits, withdrawals, and fund transfers.

The main objective of this project is to demonstrate the practical implementation of Python programming concepts and data structures such as **Stack, Lists, Dictionaries, and Object-Oriented Programming (OOP)**.

An important feature of this system is its transaction management mechanism, which allows users to undo the most recent transaction or selectively roll back a particular transaction while considering dependent transactions.

## ✨ Features

- **Account Creation:** Create new bank accounts with account holder details and an initial balance.
- **Deposit:** Add money to an existing account.
- **Withdrawal:** Withdraw money from an account.
- **Fund Transfer:** Transfer money between two accounts.
- **Undo Last Transaction:** Reverse the most recently completed transaction.
- **Selective Rollback:** Cancel a selected transaction while handling dependent transactions.
- **Account Balance Display:** View the current balances of all accounts.
- **Successful Transaction History:** View all successfully completed transactions.
- **Rejected Transaction History:** View rejected transactions along with their reasons.
- **Transaction Validation:** Validate transaction amounts and account details.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Concepts Used:**
  - Object-Oriented Programming (OOP)
  - Stack Data Structure
  - Lists and Dictionaries
  - Functions and Modules
  - Exception Handling
  - Conditional Statements and Loops

## 📂 Project Structure

```text
my_python_project/
│
├── main.py
├── account.py
├── transaction.py
├── transaction_stack.py
├── history.py
├── rollback.py
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| `main.py` | Main program and menu-driven interface. |
| `account.py` | Handles bank account information and balance display. |
| `transaction.py` | Manages deposit, withdrawal, transfer, and transaction processing. |
| `transaction_stack.py` | Maintains the transaction stack for undo operations. |
| `history.py` | Stores and displays successful and rejected transactions. |
| `rollback.py` | Implements selective transaction rollback and dependency handling. |

## ⚙️ How to Run the Project

### Prerequisites

- Python 3.x installed on your computer.
- Any Python-supported code editor, such as VS Code.

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/Saptarshi1404/my_python_project.git
```

**2. Navigate to the project directory**

```bash
cd my_python_project
```

**3. Run the application**

```bash
python main.py
```

## 📋 Main Menu Options

When the program runs, the following menu is displayed:

1. Create Account
2. Deposit / Withdraw / Transfer
3. Undo Last Transaction
4. Selective Rollback
5. Display Account Balances
6. Successful Transaction History
7. Rejected Transaction History
8. Exit

Select the desired option and follow the instructions displayed on the screen.

## 🧠 Key Learning Outcomes

Through this project, the following concepts are demonstrated:

- Understanding and implementing Stack Data Structures.
- Applying Object-Oriented Programming in Python.
- Managing banking transactions using modular programming.
- Implementing undo operations.
- Understanding transaction dependencies.
- Handling invalid inputs and rejected transactions.
- Organizing a Python project using multiple modules.

## 🚀 Future Improvements

- Add a graphical user interface (GUI).
- Implement permanent data storage using a database.
- Add user authentication and account security.
- Generate transaction reports.
- Improve transaction tracking and management.

## 👨‍💻 Author

**Saptarshi Mondal**

GitHub: [@Saptarshi1404](https://github.com/Saptarshi1404)

---

⭐ If you find this project useful, consider giving the repository a star!
