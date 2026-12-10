---
title: Lists, arrays and tuples
level: intermediate
minutes: 30
summary: Lists that grow and shrink, indexing and slicing, sorting, list comprehensions, tuples for fixed records, and how long common operations take.
---

## Lists

A list holds items in order. It can grow and shrink, and its items can be of any type. Python's list is a *dynamic array*: the items sit next to each other in memory, so reading `items[i]` is instant no matter how long the list is.

<!-- diagram: list-index -->

```python run
scores = [72, 88, 95]
print(scores, len(scores))
print(scores[0], scores[-1])
scores.append(64)            # add at the end
scores.insert(0, 100)        # add at a position
print(scores)
scores[1] = 73               # lists are mutable: change an item in place
print(scores)
```
```output
[72, 88, 95] 3
72 95
[100, 72, 88, 95, 64]
[100, 73, 88, 95, 64]
```

Indexing and slicing work exactly like they do for strings (see [Strings and text](#/python/strings)), but unlike strings, lists can be changed.

## Removing items

```python run
todo = ["wash", "cook", "study", "sleep", "cook"]
todo.remove("cook")          # first item equal to "cook"
print(todo)
last = todo.pop()            # remove and return the last item
first = todo.pop(0)          # remove and return the item at 0
print(last, first, todo)
del todo[0]
print(todo, "study" in todo)
```
```output
['wash', 'study', 'sleep', 'cook']
cook wash ['study', 'sleep']
['sleep'] False
```

## Sorting and other helpers

`sorted()` returns a new sorted list; the `.sort()` method sorts the list in place and returns `None`. Both take `key=` (what to sort by) and `reverse=True`.

```python run
names = ["dewi", "Bagus", "andi", "Citra"]
print(sorted(names))
print(sorted(names, key=str.lower))
print(sorted(names, key=len, reverse=True))
nums = [5, 3, 8, 1]
nums.sort()
print(nums, sum(nums), min(nums), max(nums))
print(nums.index(8), nums.count(3), list(reversed(nums)))
```
```output
['Bagus', 'Citra', 'andi', 'dewi']
['andi', 'Bagus', 'Citra', 'dewi']
['Bagus', 'Citra', 'dewi', 'andi']
[1, 3, 5, 8] 17 1 8
3 1 [8, 5, 3, 1]
```

Uppercase letters sort before lowercase ones because strings compare by Unicode code point; `key=str.lower` sorts the way a dictionary does. Python's sort is *stable*: items that compare equal keep their original order (`Bagus` and `Citra` both have five letters).

## List comprehensions

A *comprehension* builds a new list from another sequence in one expression: `[expression for item in sequence if condition]`. It replaces the common "empty list, loop, append" pattern.

```python run
prices = [12_000, 45_000, 8_000, 30_000]
with_tax = [round(p * 1.11) for p in prices]
cheap = [p for p in prices if p < 20_000]
grid = [[r * c for c in range(1, 4)] for r in range(1, 4)]
print(with_tax)
print(cheap)
print(grid)
```
```output
[13320, 49950, 8880, 33300]
[12000, 8000]
[[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

Keep comprehensions short. When the logic needs several lines, a normal loop reads better.

## Tuples

A tuple is like a list that cannot change: `(lat, lng)`, `(year, month, day)`. Use tuples for small fixed records where each position means something, and lists for collections of similar items. Being immutable, tuples can be dictionary keys.

```python run
jakarta = (-6.2, 106.8)
lat, lng = jakarta            # unpacking
print(f"lat {lat}, lng {lng}")
point = 3, 4                  # the parentheses are optional
print(type(point), point)
single = (42,)                # one item needs a trailing comma
print(single, len(single))
jakarta[0] = 0
```
```output
lat -6.2, lng 106.8
<class 'tuple'> (3, 4)
(42,) 1
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    jakarta[0] = 0
    ~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
```

Unpacking also works with a star to collect "the rest": `first, *rest = [1, 2, 3]` gives `first = 1` and `rest = [2, 3]`.

## How fast is it?

| Operation | Cost | Why |
|---|---|---|
| `xs[i]`, `xs[i] = v` | constant | items are stored next to each other |
| `xs.append(v)`, `xs.pop()` | constant on average | the end has spare room |
| `xs.insert(0, v)`, `xs.pop(0)` | grows with the length | every item after it moves one place |
| `v in xs` | grows with the length | Python checks the items one by one |

If you often need `in` checks on many items, use a set; if you add and remove at both ends, use `collections.deque`. Both appear in the next lessons.

<!-- quiz -->
1. With `xs = [10, 20, 30, 40]`, what is `xs[1:3]`?
   - [x] `[20, 30]`
   - [ ] `[10, 20, 30]`
   - [ ] `[20, 30, 40]`
   > The slice takes indices 1 and 2; the stop index 3 is not included.
2. What does `xs = xs.sort()` leave in `xs`?
   - [ ] The sorted list
   - [x] `None`
   - [ ] The original list
   > `.sort()` sorts in place and returns `None`. Use `xs.sort()` alone, or `xs = sorted(xs)`.
3. Which comprehension gives the squares of the even numbers below 10?
   - [ ] `[x for x in range(10) if x ** 2 % 2 == 0]`
   - [x] `[x ** 2 for x in range(10) if x % 2 == 0]`
   - [ ] `[x ** 2 if x % 2 == 0 for x in range(10)]`
   > The expression comes first and the filter last: `[expression for item in sequence if condition]`.
4. Why choose a tuple over a list for `(year, month, day)`?
   - [ ] Tuples are always faster for every operation
   - [x] It is a fixed record that should not change, and it can be used as a dictionary key
   - [ ] Lists cannot hold numbers of different sizes
   > Immutability documents intent and makes the value hashable.
<!-- /quiz -->
