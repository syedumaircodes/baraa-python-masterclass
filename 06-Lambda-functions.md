# Lambda Functions

Python lambdas are basically throwaway, one-line functions you write on the fly. If you need a simple calculation or quick check and don't want to clutter your code with a full def block, a lambda gets the job done.

In the wild, you'll often see them used to clean up or filter data but for basic mapping and filtering, most devs prefer list comprehensions.

Where lambdas are still incredibly in custom sorting. If you have a list of dictionaries and want to sort them by a nested key, you can pass a quick lambda to the key parameter of sorted(). It’s much faster than writing a dedicated function just to tell Python which value to look at.

```python

# A list of dictionaries representing products
products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 25},
    {"name": "Monitor", "price": 300},
    {"name": "Keyboard", "price": 75}
]

# Use a lambda as the sorting key to look at the 'price' value
sorted_products = sorted(products, key=lambda item: item["price"])

# Print the result
for product in sorted_products:
    print(product)
```

```python

# The goal: Get a list of products that cost more than $50

# Method A: Using filter() and a lambda function
# (Requires casting back to a list, which feels a bit clunky)
expensive_lambda = list(filter(lambda item: item["price"] > 50, products))

# Method B: Using a List Comprehension
# (More readable, more idiomatic Python)
expensive_comprehension = [item for item in products if item["price"] > 50]

print(expensive_comprehension)
```
