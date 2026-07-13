# Mini Banking System

A simple, terminal-based banking application built in Python. This project utilizes basic programming concepts—including functions, lists, dictionaries, loops, and exception handling—to manage accounts, record transactions, and generate summaries without relying on external libraries.

## Project Structure & Requirements

### Part 1: Simulated Database

All data is stored in a global list named `accounts`.

- **Account Dictionary Structure:**
  - `name` (string)
  - `balance` (float)
  - `transactions` (list of dictionaries)
- **Transaction Dictionary Structure:**
  - `type` (string, e.g., `"Deposit"` or `"Withdrawal"`)
  - `amount` (float)

---

### Part 2: Core Functions

#### 1. Account Creation

`create_account(name: str, initial_balance: float) -> dict`

- **Validation:**
  - Verifies that the `initial_balance` is not negative (raises a `ValueError` if invalid).
  - Prevents duplicate account names (raises a `ValueError` if the name already exists in `accounts`).
- **Storage:** Creates the account dictionary, appends it to the global `accounts` list, and returns the newly created dictionary.

#### 2. Deposits

`deposit(name: str, amount: float) -> float`

- **Validation:** Verifies that the deposit `amount` is greater than `0` (raises a `ValueError` if invalid).
- **Execution:** Finds the account matching `name`, increases the balance, logs a transaction of type `"Deposit"`, and returns the updated balance.

#### 3. Withdrawals

`withdraw(name: str, amount: float) -> float`

- **Validation:**
  - Verifies that the withdrawal `amount` is greater than `0` (raises a `ValueError` if invalid).
  - Verifies that the account has sufficient funds to cover the withdrawal (raises a `ValueError` if an overdraft is attempted).
- **Execution:** Finds the matching account, decreases the balance, logs a transaction of type `"Withdrawal"`, and returns the updated balance.

#### 4. Account Summary

`show_account(name: str) -> None`

- **Execution:** Searches for the specified account and prints:
  - The account holder's name.
  - The current balance.
  - A clear, formatted list of all historical transactions.

---

### Part 3: Testing Section

Your script must include a test section at the bottom (guarded by `if __name__ == "__main__":`) that executes and demonstrates the following scenarios:

1. **Account Creation:** Create at least one new account with a valid balance.
2. **Multiple Deposits:** Perform multiple successful deposit transactions.
3. **Multiple Withdrawals:** Perform multiple successful withdrawal transactions.
4. **Overdraft Protection:** Attempt to withdraw more money than the current balance and handle the resulting `ValueError`.
5. **Duplicate Prevention:** Attempt to create an account using an existing name and handle the resulting `ValueError`.
6. **Summary Output:** Display the final account summary, showing the updated balance and transaction history.

---

## Best Practices & Guidelines

- **Clean Architecture:** Use descriptive variable names and organize your functions logically.
- **Docstrings:** Document every function with a description of its purpose, arguments, and return types.
- **Error Prevention:** Ensure try-except blocks are utilized in your testing section to catch and display validation errors without crashing the program.
- **Formatting:** Maintain standard Python indentation (PEP 8) and avoid redundant or duplicated helper logic.
