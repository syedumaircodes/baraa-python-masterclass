# Writing Clean Functions in Python

Writing a function isn't just about making the code work. It's about making sure your coworkers (or you, in three weeks) don't have to spend ten minutes decoding what it does. Most of this comes from PEP 8, but a lot of it is just unwritten industry standards.

```Python
# A bad function
def DiscPrint(P, R):
    # Calculate discount
    print("Calculating...")
    P = P - (P * R / 100)
    print(P)
```

- DiscPrint uses camel case and lazy abbreviations.
- Nobody knows what P and R are without guessing.
- It prints the final price instead of returning it, making the calculation useless to the rest of the application.
- It overwrites the input parameter P directly, which makes debugging a nightmare in larger functions.

## Writing Pythonic Functions

- Use lowercase words separated by underscores. Since functions do things, always start with a verb.
- Avoid single-letter variables unless you are writing a quick throwaway loop. Give inputs real names.
- Docstrings ("""...""" placed as the first line inside the function) stay attached to the function object. This means anyone using your code can run help or hover over the function to see how it works.
- Keep utility functions pure. They should accept an input, run some logic, and return the output.
- Leave your input arguments alone. If you overwrite price inside the function, you lose the original reference.
- Type hints make it obvious what data types are required.

```python
def calculate_discount(price: float, rate: float) -> float:
    """
    Calculate the final price after applying a discount.

    Args:
        price: The original product price.
        rate: The discount rate as a percentage (e.g., 20 for 20%).

    Returns:
        The final price after applying the discount.
    """
    return price - (price * rate / 100)
```
