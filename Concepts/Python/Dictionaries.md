November 11, 2026

Dove into python dictionaries a little more, from what I understood, dicts are key-value pairs like a list.

For example,

```
dict = {"name": "Hemang", "age": 20}
dict["name"]  # returns the value, "Hemang"
dict["height"] = 180  # adds to dict
dict.get("name", 0)  # lets us check if key is present
```

- `.values()` gives values
- `.keys()` gives keys
- `.items()` gives both

`.get(key, default)` returns the value if the key exists, otherwise the default (0 here) without raising an error. That is what makes the counting pattern work:

```
freq = {}
for x in nums:
    freq[x] = freq.get(x, 0) + 1
```