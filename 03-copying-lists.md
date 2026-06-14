# Copying Lists

Running experiments or testing logic on raw data is a recipe for headache. But copying in Python can be surprisingly tricky. Depending on how you do it, you might end up with a real duplicate, or you might just be pointing at the exact same data under a different name.

## Equality doesn't mean copying

Using the equals operator (`=`) is the most common trap. It doesn't duplicate your data; it just creates a new label pointing to the existing list in memory. If you write `b = a` and then modify `b`, you are modifying `a` too. They are the exact same object. If you need to change one list without breaking the other, do not use this.

## Shallow copies

To get an actual duplicate, you can use the built-in `.copy()` method. This creates a new list in memory. If you add or remove items from the new list, your original stays safe.

it’s only a shallow copy. It only duplicates the outer container. If you have nested items. like a list of lists, or a list of dictionaries then the inner items are still shared between both lists. If you change a value inside a nested list, that change will show up in both places.

## Deep copies

If you are dealing with nested structures and want total isolation, you need a deep copy. You do this by importing the `copy` module and using `copy.deepcopy()`. This recursively duplicates everything, from the top-level list all the way down to the deepest nested value. It is slower and uses more memory, but it guarantees that the new data structure is completely independent of the original.
