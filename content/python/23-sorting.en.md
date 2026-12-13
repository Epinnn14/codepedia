---
title: Sorting algorithms
level: dsa
minutes: 30
summary: Insertion sort and why it is O(n²), merge sort and why it is O(n log n), stable sorting, and sorting by your own key with sorted().
---

## Insertion sort

Sorting a hand of cards, most people take one card at a time and slide it left until it sits after a smaller card. That is **insertion sort**:

```python run
def insertion_sort(items):
    a = list(items)                # sort a copy
    for i in range(1, len(a)):
        current = a[i]
        j = i - 1
        while j >= 0 and a[j] > current:
            a[j + 1] = a[j]        # shift the bigger item right
            j -= 1
        a[j + 1] = current
    return a

print(insertion_sort([5, 2, 9, 1, 6]))
```
```output
[1, 2, 5, 6, 9]
```

Step through it and watch `current` travel left. The loop inside the loop makes it O(n²) in the worst case (a list in reverse order), but on a list that is already almost sorted it does very little work, which is why real sorting libraries still use it for short runs.

## Merge sort: divide and conquer

**Merge sort** splits the list in half, sorts each half (by splitting again, recursively), and then **merges** the two sorted halves by repeatedly taking the smaller front item.

<!-- diagram: merge-sort -->

```python run
def merge(left, right):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]    # one of them is empty

def merge_sort(items):
    if len(items) <= 1:
        return items                     # already sorted
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))

print(merge([2, 5, 9], [1, 6]))
print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
```
```output
[1, 2, 5, 6, 9]
[3, 9, 10, 27, 38, 43, 82]
```

Halving gives about log n levels of splitting, and merging each level touches all n items once: O(n log n). For a million items that is about 20 million steps instead of a trillion.

## Counting the difference

Counting comparisons makes the growth visible:

```python run
import random

def insertion_comparisons(a):
    a, count = list(a), 0
    for i in range(1, len(a)):
        cur, j = a[i], i - 1
        while j >= 0:
            count += 1
            if a[j] <= cur:
                break
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = cur
    return count

def merge_comparisons(a):
    if len(a) <= 1:
        return a, 0
    m = len(a) // 2
    left, c1 = merge_comparisons(a[:m])
    right, c2 = merge_comparisons(a[m:])
    out, i, j, c = [], 0, 0, c1 + c2
    while i < len(left) and j < len(right):
        c += 1
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:], c

random.seed(1)
for n in [100, 1000, 4000]:
    data = [random.random() for _ in range(n)]
    print(f"n={n:>4}  insertion: {insertion_comparisons(data):>8,}  merge: {merge_comparisons(data)[1]:>6,}")
```
```output
n= 100  insertion:    2,268  merge:    549
n=1000  insertion:  246,604  merge:  8,679
n=4000  insertion: 3,999,974  merge: 42,824
```

## Stable sorting and keys

In practice you call `sorted()` (a new list) or `list.sort()` (in place). Python uses **Timsort**, a mix of merge sort and insertion sort, which is O(n log n) and **stable**: items that compare equal keep their original order. Stability lets you sort by several things in steps, and `key=` decides what is compared.

```python run
students = [("Sari", "B", 88), ("Budi", "A", 75), ("Ana", "B", 92), ("Dewi", "A", 88)]

by_score = sorted(students, key=lambda s: s[2], reverse=True)
print([s[0] for s in by_score])            # Sari stays before Dewi: stable

by_class_then_name = sorted(students, key=lambda s: (s[1], s[0]))
print([f"{s[1]}:{s[0]}" for s in by_class_then_name])

words = ["banana", "Cherry", "apple"]
print(sorted(words), sorted(words, key=str.lower))
```
```output
['Ana', 'Sari', 'Dewi', 'Budi']
['A:Budi', 'A:Dewi', 'B:Ana', 'B:Sari']
['Cherry', 'apple', 'banana'] ['apple', 'banana', 'Cherry']
```

A tuple as key sorts by the first element, then the second on ties. Plain `sorted` puts every capital letter before every small one, so `key=str.lower` is the usual way to sort words. Write your own sort to learn how sorting works; use `sorted()` in real code.

<!-- quiz -->
1. What is the worst-case time of insertion sort?
   - [ ] O(n)
   - [ ] O(n log n)
   - [x] O(n²)
   > Each new item may be shifted past all the items before it, a loop inside a loop.
2. Why is merge sort O(n log n)?
   - [x] There are about log n levels of halving, and merging each level touches all n items
   - [ ] It compares each item with log n others chosen at random
   - [ ] It only sorts half of the list
   > n work per level times log n levels.
3. A sort is stable. Two students both scored 88; Sari came before Dewi in the input. After sorting by score, what is true?
   - [x] Sari is still before Dewi
   - [ ] Dewi is now before Sari
   - [ ] Their order is random
   > A stable sort keeps the original order of items that compare equal.
4. How do you sort a list of words without caring about upper and lower case?
   - [ ] `sorted(words, reverse=True)`
   - [x] `sorted(words, key=str.lower)`
   - [ ] `sorted(words.lower())`
   > `key` turns each item into the value that is compared, here its lowercase form.
<!-- /quiz -->
