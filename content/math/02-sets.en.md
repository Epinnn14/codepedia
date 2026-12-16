---
title: Sets, relations and functions
minutes: 25
summary: Sets and their operations (union, intersection, difference), subsets and the Cartesian product, relations, and functions as mappings, with Python sets and dictionaries.
---

## Sets

A **set** is a collection of distinct elements with no order. Python's `set` is the same idea, which is why it removes duplicates and answers "is x in it?" in one step.

<!-- diagram: set-venn -->

```python run
python_club = {"Ana", "Budi", "Citra", "Dewi"}
data_club = {"Citra", "Dewi", "Eko"}

print(sorted(python_club | data_club))   # union: in either
print(sorted(python_club & data_club))   # intersection: in both
print(sorted(python_club - data_club))   # difference: in the first only
print(sorted(python_club ^ data_club))   # symmetric difference: in exactly one
```
```output
['Ana', 'Budi', 'Citra', 'Dewi', 'Eko']
['Citra', 'Dewi']
['Ana', 'Budi']
['Ana', 'Budi', 'Eko']
```

The size of a union counts the overlap once: |A ∪ B| = |A| + |B| − |A ∩ B|, here 4 + 3 − 2 = 5. This **inclusion-exclusion** rule is the start of counting, in the next chapter.

## Subsets and the empty set

A is a **subset** of B (A ⊆ B) when every element of A is also in B. The empty set ∅ is a subset of every set.

```python run
admins = {"Ana"}
users = {"Ana", "Budi", "Citra"}
print(admins <= users, users <= admins, set() <= admins)
```
```output
True False True
```

## The Cartesian product

The **Cartesian product** A × B is the set of all pairs (a, b). It is every row of a grid, every combination of options, and exactly what a database `JOIN` without a condition produces.

```python run
from itertools import product

sizes = ["S", "M", "L"]
colours = ["red", "blue"]
pairs = list(product(sizes, colours))
print(len(pairs), "=", len(sizes), "x", len(colours))
print(pairs[:3])
```
```output
6 = 3 x 2
[('S', 'red'), ('S', 'blue'), ('M', 'red')]
```

## Relations and functions

A **relation** is a set of pairs that says which elements are related, such as "student s takes course c". A **function** f: A → B is a relation where every element of A has exactly one partner in B. A dictionary is a function from its keys to its values.

Two properties matter often:

- **injective** (one-to-one): different inputs give different outputs, so you can go back from output to input;
- **surjective** (onto): every element of B is the output of something.

```python run
student_id = {"Ana": 101, "Budi": 102, "Citra": 103}
grade = {"Ana": "A", "Budi": "B", "Citra": "A"}

injective = lambda f: len(set(f.values())) == len(f)
print(injective(student_id), injective(grade))

# an injective function can be turned around
by_id = {v: k for k, v in student_id.items()}
print(by_id[102])
```
```output
True False
Budi
```

A hash function is a function that is deliberately **not** injective (many inputs share an output), which is why two different passwords can, in principle, have the same hash.

<!-- quiz -->
1. A = {1, 2, 3}, B = {2, 3, 4}. What is A ∩ B?
   - [x] {2, 3}
   - [ ] {1, 2, 3, 4}
   - [ ] {1}
   > The intersection holds the elements that are in both.
2. |A| = 10, |B| = 8 and |A ∩ B| = 3. What is |A ∪ B|?
   - [ ] 18
   - [x] 15
   - [ ] 21
   > 10 + 8 counts the 3 shared elements twice, so subtract them once.
3. How many pairs are in A × B when |A| = 4 and |B| = 5?
   - [ ] 9
   - [x] 20
   - [ ] 45
   > Every element of A pairs with every element of B.
4. Which dictionary describes an injective function?
   - [x] `{"a": 1, "b": 2, "c": 3}`
   - [ ] `{"a": 1, "b": 1, "c": 2}`
   - [ ] `{"a": 0, "b": 0, "c": 0}`
   > Injective means no two keys share a value.
<!-- /quiz -->
