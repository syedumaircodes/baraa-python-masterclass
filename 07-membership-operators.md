# Membership Operator in Python

Python uses membership operators for checking If something exists inside a collection, like a character in a string or an item in a list.

```python
"o" in "Python"
True
```

The inverse is not in, which returns True if the value isn't there:

```python
"f" not in "Python"
True
```

These are used for basic validation. A classic example is blocking spam signups by checking user emails against a blocklist of disposable domains:

```python
banned_domains = ["mailinator.com", "trashmail.com"]

if user_domain not in banned_domains:
    # Allow registration to proceed
```
