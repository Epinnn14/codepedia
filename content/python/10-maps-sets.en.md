---
title: Maps, dictionaries and sets
level: intermediate
minutes: 30
summary: Dictionaries that map keys to values, looking things up safely, looping over items, counting with dicts and Counter, and sets for uniqueness and fast membership.
---

## Dictionaries

A dictionary (`dict`) maps **keys** to **values**: a word to its meaning, a product code to its price, a username to a profile. You look values up by key, not by position.

```python run
stock = {"rice": 25, "sugar": 10, "salt": 4}
print(stock["rice"])
stock["coffee"] = 7          # add a new key
stock["salt"] -= 1           # change an existing value
del stock["sugar"]
print(stock)
print(len(stock), "coffee" in stock, "tea" in stock)
```
```output
25
{'rice': 25, 'salt': 3, 'coffee': 7}
3 True False
```

Dictionaries keep the order in which keys were inserted. `in` checks the **keys**, not the values.

## How a dictionary finds a key

<!-- diagram: hash-buckets -->

A dict computes a *hash* of each key, a number derived from its value, and uses it to jump almost directly to the right slot. That is why looking up, adding and deleting take about the same time whether the dict has ten keys or ten million. It is also why keys must be **hashable**: immutable values such as strings, numbers and tuples. A list cannot be a key, because its contents, and so its hash, could change.

## Looking up safely

`d[key]` raises a `KeyError` when the key is missing. `d.get(key, default)` returns a default instead, and `setdefault` inserts a value if the key is not there yet.

```python run
prices = {"tea": 5_000, "coffee": 8_000}
print(prices.get("juice"))
print(prices.get("juice", 0))
print(prices.setdefault("juice", 9_000), prices)
print(prices["milk"])
```
```output
None
0
9000 {'tea': 5000, 'coffee': 8000, 'juice': 9000}
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print(prices["milk"])
          ~~~~~~^^^^^^^^
KeyError: 'milk'
```

## Looping over a dictionary

Looping over a dict gives its keys. Use `.items()` for key and value together, `.values()` for values only.

```python run
population = {"Jakarta": 10.7, "Surabaya": 2.9, "Bandung": 2.5}
for city, millions in population.items():
    print(f"{city:<10}{millions:>5.1f} M")
print("total:", round(sum(population.values()), 1))
biggest = max(population, key=population.get)
print("biggest:", biggest)
```
```output
Jakarta    10.7 M
Surabaya    2.9 M
Bandung     2.5 M
total: 16.1
biggest: Jakarta
```

## Building dictionaries

Dict comprehensions work like list comprehensions with a `key: value` pair. `zip` pairs two lists into a dict, and `|` merges two dicts (the right side wins on duplicate keys).

```python run
words = ["apple", "banana", "kiwi"]
lengths = {w: len(w) for w in words}
print(lengths)
codes = dict(zip(["ID", "MY", "SG"], ["Indonesia", "Malaysia", "Singapore"]))
print(codes["MY"])
defaults = {"theme": "light", "size": 14}
user = {"size": 18}
print(defaults | user)
```
```output
{'apple': 5, 'banana': 6, 'kiwi': 4}
Malaysia
{'theme': 'light', 'size': 18}
```

## Counting and grouping

Counting how often things occur is one of the most common jobs for a dict. The standard library has ready-made helpers in `collections`: `Counter` counts, and `defaultdict` creates a starting value for missing keys.

```python run
from collections import Counter, defaultdict

text = "the cat and the hat and the bat"
counts = Counter(text.split())
print(counts.most_common(2))

by_letter = defaultdict(list)
for word in ["ant", "bee", "ape", "bat", "cow"]:
    by_letter[word[0]].append(word)
print(dict(by_letter))
```
```output
[('the', 3), ('and', 2)]
{'a': ['ant', 'ape'], 'b': ['bee', 'bat'], 'c': ['cow']}
```

## Sets

A `set` is a collection of **unique** values with no order, built on the same hashing as dict keys. It answers "is this in here?" instantly and does the operations you know from maths.

```python run
visitors = ["ana", "budi", "ana", "cici", "budi"]
unique = set(visitors)
print(len(visitors), len(unique), sorted(unique))

python_club = {"ana", "budi", "dodi"}
chess_club = {"budi", "cici", "dodi"}
print(sorted(python_club & chess_club))   # in both
print(sorted(python_club | chess_club))   # in either
print(sorted(python_club - chess_club))   # only in the first
print("cici" in chess_club)
```
```output
5 3 ['ana', 'budi', 'cici']
['budi', 'dodi']
['ana', 'budi', 'cici', 'dodi']
['ana']
True
```

Sets have no order, so the example sorts them before printing. `{}` creates an empty **dict**; an empty set is `set()`. Use a `frozenset` when you need an immutable set, for example as a dictionary key.

<!-- quiz -->
1. What does `d.get("x", 0)` return when `"x"` is not a key?
   - [ ] It raises `KeyError`
   - [x] `0`
   - [ ] `None`
   > `get` returns the default you pass. Without a default it returns `None`; only `d["x"]` raises.
2. Why can a tuple be a dictionary key but a list cannot?
   - [ ] Lists are too slow
   - [x] Keys must be hashable, and a list can change after it is stored
   - [ ] Dictionaries only accept strings and tuples
   > A key's hash must stay the same for as long as it is in the dict. Immutable values guarantee that.
3. How do you loop over keys and values together?
   - [ ] `for k, v in d:`
   - [x] `for k, v in d.items():`
   - [ ] `for k, v in d.keys():`
   > Looping over `d` itself yields only keys. `.items()` yields `(key, value)` pairs.
4. What does `{1, 2, 3} & {2, 3, 4}` give?
   - [ ] `{1, 2, 3, 4}`
   - [x] `{2, 3}`
   - [ ] `{1}`
   > `&` is intersection: the values present in both sets.
<!-- /quiz -->
