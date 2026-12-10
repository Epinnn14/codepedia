---
title: Loops
level: beginner
minutes: 25
summary: Repeating work with for and while, counting with range, enumerate and zip, stopping early with break and continue, and the loop else clause.
---

## for: once per item

A `for` loop runs its block once for every item of a *sequence*: a list, a string, a range of numbers, the lines of a file. The loop variable takes each item in turn.

```python run
for fruit in ["mango", "durian", "salak"]:
    print("I like", fruit)

for letter in "Go!":
    print(letter)
```
```output
I like mango
I like durian
I like salak
G
o
!
```

## Counting with range

`range(stop)` produces `0, 1, …, stop - 1`. `range(start, stop)` starts elsewhere, and a third argument sets the step, which may be negative. Like slices, the stop value is never included, so `range(5)` runs five times.

```python run
for i in range(5):
    print(i, end=" ")
print()
for i in range(2, 11, 2):
    print(i, end=" ")
print()
for i in range(3, 0, -1):
    print(i, end="... ")
print("lift off!")
```
```output
0 1 2 3 4 
2 4 6 8 10 
3... 2... 1... lift off!
```

## while: as long as a condition holds

`while` repeats while its condition is true, so something inside the loop must eventually make it false. Use `while` when you do not know in advance how many rounds you need.

```python run
balance = 1_000_000
years = 0
while balance < 2_000_000:
    balance *= 1.06      # 6% interest a year
    years += 1
print(f"Doubled after {years} years: {balance:,.0f}")
```
```output
Doubled after 12 years: 2,012,196
```

A condition that never becomes false is an *infinite loop*. On this site Stop (and a 30-second limit) ends it; in a terminal press Ctrl+C.

## break and continue

`break` leaves the loop immediately. `continue` skips the rest of this round and goes to the next item.

```python run stdin="12\n-3\n7\nstop\n20\n"
total = 0
while True:
    entry = input("Number (or stop): ")
    if entry == "stop":
        break
    n = int(entry)
    if n < 0:
        print("  negative numbers are ignored")
        continue
    total += n
print("Total:", total)
```
```output
Number (or stop): 12
Number (or stop): -3
  negative numbers are ignored
Number (or stop): 7
Number (or stop): stop
Total: 19
```

`while True` with a `break` inside is the usual way to write "repeat until …" in Python, which has no `do … while` loop. The `20` after `stop` is never read.

## enumerate and zip

When you need the position as well as the item, use `enumerate` rather than counting by hand. To walk two sequences side by side, use `zip`.

```python run
podium = ["Aisyah", "Budi", "Citra"]
for place, name in enumerate(podium, start=1):
    print(place, name)

prices = [12000, 8500, 23000]
for name, price in zip(podium, prices):
    print(f"{name} paid {price:,}")
```
```output
1 Aisyah
2 Budi
3 Citra
Aisyah paid 12,000
Budi paid 8,500
Citra paid 23,000
```

`zip` stops at the shorter sequence. Writing `for i in range(len(podium)):` and then `podium[i]` works, but `enumerate` says what you mean and avoids off-by-one mistakes.

## Nested loops

A loop inside a loop runs the inner loop completely for every round of the outer one.

```python run
for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += f"{row * col:4}"
    print(line)
```
```output
   1   2   3
   2   4   6
   3   6   9
```

`break` only leaves the innermost loop. To stop several levels at once, put the loops in a function and `return` (see [Functions](#/python/functions)).

## The loop else clause

A `for` or `while` loop may have an `else` block. It runs when the loop finishes normally, and is skipped when the loop ends with `break`. It answers "did the search find nothing?" without an extra flag variable.

```python run
for n in [7, 11, 15, 21]:
    if n % 5 == 0:
        print("first multiple of 5:", n)
        break
else:
    print("no multiple of 5")

for n in [7, 11, 13]:
    if n % 5 == 0:
        print("first multiple of 5:", n)
        break
else:
    print("no multiple of 5")
```
```output
first multiple of 5: 15
no multiple of 5
```

<!-- quiz -->
1. How many times does `for i in range(2, 8):` run?
   - [ ] 7
   - [x] 6
   - [ ] 8
   > It produces 2, 3, 4, 5, 6, 7: the stop value 8 is not included.
2. What does `continue` do inside a loop?
   - [ ] Leaves the loop
   - [x] Skips the rest of this round and starts the next one
   - [ ] Restarts the loop from the first item
   > `break` leaves the loop; `continue` only skips ahead to the next item.
3. When does a loop's `else` block run?
   - [ ] When the loop body raised an error
   - [ ] Only when the loop never ran
   - [x] When the loop finished without `break`
   > The `else` belongs to the loop: it runs unless `break` ended the loop early.
4. What is the most Pythonic way to print each item with its number starting at 1?
   - [ ] `for i in range(len(xs)): print(i + 1, xs[i])`
   - [x] `for i, x in enumerate(xs, start=1): print(i, x)`
   - [ ] `for x in xs: print(xs.index(x) + 1, x)`
   > `enumerate` gives position and item together. `index` is slow and wrong when items repeat.
<!-- /quiz -->
