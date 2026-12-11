---
title: Exam: Loops
---

<!-- quiz -->
1. What does `range(2, 10, 3)` produce?
   - [x] 2, 5, 8
   - [ ] 2, 5, 8, 11
   - [ ] 3, 6, 9
   > Start at 2, step 3, stop before 10.
2. What does `break` do inside a nested loop?
   - [ ] Leaves all loops
   - [x] Leaves only the innermost loop
   - [ ] Skips to the next iteration
   > `break` exits the loop it is directly in. `continue` skips to the next iteration.
3. When does the `else` of a `for` loop run?
   - [ ] When the loop body raised an error
   - [x] When the loop finished without `break`
   - [ ] Never
   > A loop `else` is for "searched everything and did not find it", the case where no `break` happened.
4. Why can `while n != 0: n -= 2` run forever?
   - [x] If `n` starts odd, it skips over 0
   - [ ] `-=` is not allowed in loops
   - [ ] It cannot: `while` stops after 1000 rounds
   > Starting at 5: 3, 1, -1, … never equals 0. Prefer conditions like `n > 0`.
<!-- /quiz -->

<!-- task -->
## Sum of digits

Read a non-negative whole number and print the sum of its digits. Use a loop with `% 10` and `// 10`, not string conversion (both pass the tests, but the arithmetic way is the point of this task).

```text
input: 9045     output: 18
```

```python starter
n = int(input())
total = 0
# your code here
print(total)
```

```python solution
n = int(input())
total = 0
while n > 0:
    total += n % 10
    n //= 10
print(total)
```

```tests
in:
9045
out:
18
---
in:
0
out:
0
---
in:
7
out:
7
---
in:
99999
out:
45
---
in:
1000000
out:
1
```

<!-- explain -->
**Theory.** `n % 10` is the last digit and `n // 10` removes it. Repeating while `n > 0` visits every digit, right to left. A `while` loop fits because the number of rounds depends on the data.

**Practice.** Use `n > 0`, not `n != 0`, as the condition; it also ends safely for negative input. For 0 the loop never runs and the sum stays 0, which is correct.
<!-- /task -->

<!-- task -->
## FizzBuzz

Read `n` and print the numbers from 1 to `n`, one per line, but print `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for multiples of both.

```python starter
n = int(input())
# your code here
```

```python solution
n = int(input())
for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

```tests
in:
5
out:
1
2
Fizz
4
Buzz
---
in:
15
out:
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1
out:
1
---
in:
0
out:

```

<!-- explain -->
**Theory.** `range(1, n + 1)` counts from 1 to n inclusive, because the stop value is excluded. Divisible by both 3 and 5 means divisible by 15.

**Practice.** Check the combined case first; if `% 3` came first, 15 would print `Fizz`. For `n = 0` the range is empty and nothing is printed.
<!-- /task -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12) and print an `n × n` multiplication table. Each number takes 4 characters, right-aligned, with no space before the first column.

```text
input: 3     output:    1   2   3
                        2   4   6
                        3   6   9
```

```python starter
n = int(input())
# your code here
```

```python solution
n = int(input())
for row in range(1, n + 1):
    print("".join(f"{row * col:4}" for col in range(1, n + 1)))
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** A nested loop visits every (row, column) pair: the inner loop runs completely for each round of the outer one. `f"{x:4}"` pads a number to width 4, aligned right.

**Practice.** Build each row as one string (with `join`) and print it once. Printing with `end=""` inside the inner loop also works, but then you must remember a `print()` after it to end the line.
<!-- /task -->
