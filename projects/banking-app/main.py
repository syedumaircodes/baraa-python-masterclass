"""
Mini Banking System

A simple banking system that allows:
- Account creation
- Deposits
- Withdrawals
- Transaction tracking
- Account summary display
"""
from typing import Dict, List, Optional


# -------------------------------------------------
# Simulated Database
# -------------------------------------------------

accounts: List[Dict] = []

# -------------------------------------------------
# Helper Function: Find Account
# -------------------------------------------------


def find_account(name: str) -> Optional[dict]:
    """
    Find an account by name.

    Args:
        name (str): Account holder name.

    Returns:
        dict: Account dictionary if found.
        None: If account does not exist.
    """
    for account in accounts:
        if account["name"].lower() == name.lower():
            return account
    return None

# -------------------------------------------------
# Create Account
# -------------------------------------------------


def create_account(name: str, initial_balance: float) -> dict:
    """
    Create a new bank account.

    Args:
        name (str): Account holder name.
        initial_balance (float): Starting balance.

    Returns:
        dict: Created account dictionary.

    Raises:
        ValueError: If balance is negative or account exists.
    """
    if initial_balance < 0:
        raise ValueError("Initial balance cannot be negative.")

    if find_account(name):
        raise ValueError("Account with this name already exists.")

    account = {
        "name": name,
        "balance": initial_balance,
        "transactions": []
    }

    accounts.append(account)
    return account

# -------------------------------------------------
# Deposit
# -------------------------------------------------


def deposit(name: str, amount: float) -> float:
    """
    Deposit money into an account.

    Args:
        name (str): Account holder name.
        amount (float): Amount to deposit.

    Returns:
        float: Updated balance.

    Raises:
        ValueError: If amount is invalid or account not found.
    """
    if amount <= 0:
        raise ValueError("Deposit amount must be greater than 0.")

    account = find_account(name)
    if not account:
        raise ValueError("Account not found.")

    account["balance"] += amount
    account["transactions"].append({
        "type": "Deposit",
        "amount": amount
    })

    return account["balance"]

# -------------------------------------------------
# Withdraw
# -------------------------------------------------


def withdraw(name: str, amount: float) -> float:
    """
    Withdraw money from an account.

    Args:
        name (str): Account holder name.
        amount (float): Amount to withdraw.

    Returns:
        float: Updated balance.

    Raises:
        ValueError: If insufficient funds or invalid amount.
    """
    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than 0.")

    account = find_account(name)
    if not account:
        raise ValueError("Account not found.")

    if amount > account["balance"]:
        raise ValueError("Insufficient funds.")

    account["balance"] -= amount
    account["transactions"].append({
        "type": "Withdrawal",
        "amount": amount
    })

    return account["balance"]

# -------------------------------------------------
# Show Account Summary
# -------------------------------------------------


def show_account(name: str) -> None:
    """
    Display account summary including transactions.

    Args:
        name (str): Account holder name.
    """
    account = find_account(name)
    if not account:
        print("Account not found.")
        return

    print(f"\nAccount Summary for {account['name']}")
    print(f"Current Balance: ${account['balance']:.2f}")
    print("Transactions:")

    if not account["transactions"]:
        print("No transactions yet.")
    else:
        for transaction in account["transactions"]:
            print(f"- {transaction['type']} : ${transaction['amount']:.2f}")

# -------------------------------------------------
# Testing Section
# -------------------------------------------------


def run_tests() -> None:
    """
    Execute tests demonstrating functional requirements.
    """
    print("--- Running Bank Tests ---")

    # 1. Create a valid account
    try:
        create_account("Syed", 1000.0)
        print("Account created successfully.")
    except ValueError as error:
        print("Error:", error)

    # 2. Perform multiple deposits
    try:
        deposit("Syed", 200.0)
        deposit("Syed", 150.0)
        print("Deposits registered successfully.")
    except ValueError as error:
        print("Error:", error)

    # 3. Perform multiple withdrawals
    try:
        withdraw("Syed", 150.0)
        withdraw("Syed", 50.0)
        print("Withdrawals registered successfully.")
    except ValueError as error:
        print("Error:", error)

    # 4. Attempt an overdraft (should fail)
    try:
        print("\nAttempting an overdraft of $5,000...")
        withdraw("Syed", 5000.0)
    except ValueError as error:
        print("Expected Overdraft Error caught:", error)

    # 5. Attempt creating a duplicate account (should fail)
    try:
        print("\nAttempting to create a duplicate account 'Syed'...")
        create_account("Syed", 500.0)
    except ValueError as error:
        print("Expected Duplicate Account Error caught:", error)

    # 6. Display the final account summary
    show_account("Syed")


if __name__ == "__main__":
    run_tests()
