# Identity Operators

In Python, variables are just labels stuck onto objects in memory, not boxes holding values. Because of this, comparing things can get a little tricky. You have two tools for the job, `==` and `is` and they do completely different things.

- `==` compares the actual values.
- `is` Looks for the the same physical object in memory. It compares their unique memory IDs.

If you make two identical lists, say `a = [1, 2]` and `b = [1, 2]`, running `a == b` gives you `True` because the numbers inside match. But `a is b` will be `False`. Python set aside two separate spots in memory for those lists. They are identical twins, not the same person.

However, Python plays some tricks under the hood with simpler data types. To save memory, it caches small integers. If you set `x = 10` and `y = 10`, Python doesn't bother creating two separate integer objects; it just points both variables to the exact same number `10` in memory. In this specific case, `x is y` actually returns `True`.

The only place you should consistently use `is` is when checking for `None` as it is standard Python style because it reads like plain English, but there is a functional reason too, it is faster and prevents bugs if a custom class has a modified `==` behavior that breaks standard comparisons.
