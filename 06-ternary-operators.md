# Inline IF Statements

Python’s inline if statements or ternary operators are a handy way to write quick if-else logic without wasting four lines of code. The syntax feels a bit backward at first. Instead of writing the condition first, you start with the result you want if things go right.

You can't skip the `else` part, and `elif` doesn't exist here. But because the whole thing evaluates to a single value, you can assign it straight to a variable or tuck it inside a `print()` statement.

Technically, you can chain these together to mimic an `elif` by nesting a second inline statement inside the first else block and if it gets too long, you can wrap it in parentheses and break it across lines.

Nesting ternary operators is not recommended, as they are incredibly frustrating to read. They might save space, but they ruin readability. If your logic needs more than a single, dead-simple check, just use a standard if-else block.

```python
age = 20

# The syntax: Result if True -> Condition -> Result if False
status = "Adult" if age >= 18 else "Minor"

print(status)  # Output: Adult
```
