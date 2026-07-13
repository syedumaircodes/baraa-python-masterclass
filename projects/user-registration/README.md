# User Registration and Validation System

A Python-based user registration system that manages input validation, duplicate checks, database simulation, and error logging for failed registration attempts.

This project focuses on clean code structure, error propagation, orchestrator design patterns, and handling unexpected input gracefully.

## Architectural Design

### 1. Simulated Database

The system uses two global lists to persist state during execution:

- **`registered_users`**: Stores dictionaries of successfully registered users.
  - Structure: `{"name": str, "email": str, "password": str, "status": "active"}`
- **`failed_registrations`**: Stores dictionaries recording registration attempts that failed.
  - Structure: `{"email": str, "error_message": str}`

---

## Technical Specifications

### Part 1: Individual Validation Helpers

#### `validate_name(name)`

- **Conditions:** The name must contain at least 3 characters.
- **Return:** `True` if valid, `False` otherwise.

#### `validate_email(email)`

- **Conditions:** The email string must contain both the `@` symbol and a `.` character.
- **Return:** `True` if valid, `False` otherwise.

#### `validate_password(password)`

- **Conditions:** The password must meet three requirements:
  1. Minimum length of 8 characters.
  2. At least one uppercase letter.
  3. At least one digit.
- **Return:** `True` if valid, `False` otherwise.

---

### Part 2: Orchestration and Registration

#### `validate_user_data(name, email, password)`

- **Responsibility:** Acts as a central orchestrator. Calls all three individual validation functions.
- **Exceptions:** Raises a descriptive `ValueError` specifying exactly which check failed if any return `False`.
- **Return:** `True` if all validation passes successfully.

#### `create_user_account(name, email, password)`

Processes user registration through the following steps:

1. **Validation:** Runs `validate_user_data()`.
2. **Duplicate Check:** Ensures the provided email does not already exist within the `registered_users` list. Raises a `ValueError` if a duplicate is found.
3. **Success Routine:**
   - Formulates a user dictionary with the keys `name`, `email`, `password`, and `status` (set to `"active"`).
   - Appends the dictionary to `registered_users`.
   - Returns the created dictionary.
4. **Exception Routine:**
   - Catches any `ValueError` raised during validation or duplicate checking.
   - Appends a dictionary containing the `email` (or a fallback message if the email itself was missing/invalid) and the corresponding `error_message` to `failed_registrations`.
   - Returns `None`.

## Testing Requirements

Your code should include a testing section at the bottom of the script. This suite must call `create_user_account()` and log the status of the database lists for the following distinct scenarios:

| Test Case              | Purpose                                          | Expected Result                                     |
| :--------------------- | :----------------------------------------------- | :-------------------------------------------------- |
| **Valid Registration** | Tests standard success flow.                     | Added to `registered_users` with status `"active"`. |
| **Duplicate Email**    | Tests registration block on pre-existing emails. | Fails, logged in `failed_registrations`.            |
| **Invalid Name**       | Tests short names (< 3 chars).                   | Fails, logged in `failed_registrations`.            |
| **Invalid Email**      | Tests basic format issues (missing `@` or `.`).  | Fails, logged in `failed_registrations`.            |
| **Weak Password**      | Tests complexity constraints.                    | Fails, logged in `failed_registrations`.            |

After each test execution, the suite should output:

1. The return value of the function call (`user_dict` or `None`).
2. The current contents of `registered_users`.
3. The current contents of `failed_registrations`.

---

## Project Coding Standards

- **PEP 8 Alignment:** Follow proper Python formatting, indentation, and casing.
- **Inline Documentation:** Add clear docstrings explaining arguments, returns, and raised exceptions for all functions.
- **Robust Error Handling:** Do not allow unexpected failures to crash the application; ensure validation errors are caught and logged gracefully.
- **Modularity:** Ensure code logic is decoupled cleanly into their respective helper functions instead of containing nested, repetitive conditional blocks.
