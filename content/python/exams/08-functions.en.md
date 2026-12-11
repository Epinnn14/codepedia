---
title: Exam: Functions
---

<!-- quiz -->
1. What does a function without `return` give back?
   - [ ] `0`
   - [x] `None`
   - [ ] An error
   > Every function returns something; without `return`, it is `None`.
2. In `def f(a, b=2)`, what does `f(5)` set `b` to?
   - [ ] 5
   - [x] 2
   - [ ] `None`
   > `b` keeps its default 2 because only `a` was passed.
3. A variable assigned inside a function is…
   - [ ] Global everywhere
   - [x] Local to that call
   - [ ] Shared by all functions
   > Assignment inside a function creates a local name that disappears when the call ends.
4. What must every recursive function have?
   - [ ] A loop
   - [x] A base case that stops the calls
   - [ ] A global variable
   > Without a base case the calls never stop and Python raises `RecursionError`.
<!-- /quiz -->

<!-- task -->
## Primes up to n

Write a function `is_prime(n)` that returns `True` when `n` is prime. Then read `n` and print all primes from 2 to `n` on one line, separated by spaces (print an empty line if there are none).

```python starter
def is_prime(n):
    # your code here
    return False


n = int(input())
print(" ".join(str(k) for k in range(2, n + 1) if is_prime(k)))
```

```python solution
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


n = int(input())
print(" ".join(str(k) for k in range(2, n + 1) if is_prime(k)))
```

```tests
in:
10
out:
2 3 5 7
---
in:
2
out:
2
---
in:
1
out:

---
in:
30
out:
2 3 5 7 11 13 17 19 23 29
---
in:
97
out:
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
```

<!-- explain -->
**Theory.** A function packs one job behind a name, so the main code reads as a sentence. `return` ends the function immediately, which makes early exits (`return False` on the first divisor) natural.

**Practice.** You only need to try divisors up to the square root (`d * d <= n`): if `n` had a factor larger than that, it would also have one smaller. Handle 0 and 1 first, because they are not prime.
<!-- /task -->

<!-- task -->
## Greatest common divisor

Write a **recursive** function `gcd(a, b)` using Euclid's rule: `gcd(a, 0) = a` and `gcd(a, b) = gcd(b, a % b)`. Read two non-negative whole numbers on one line and print their greatest common divisor.

```python starter
def gcd(a, b):
    # your code here
    return a


a, b = map(int, input().split())
print(gcd(a, b))
```

```python solution
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


a, b = map(int, input().split())
print(gcd(a, b))
```

```tests
in:
48 18
out:
6
---
in:
17 5
out:
1
---
in:
0 9
out:
9
---
in:
100 0
out:
100
---
in:
1071 462
out:
21
```

<!-- explain -->
**Theory.** A recursive function calls itself on a smaller problem and needs a base case. Each call gets its own frame with its own `a` and `b`; `a % b` shrinks the numbers quickly, so even large inputs need few calls.

**Practice.** Put the base case (`b == 0`) first. Return the recursive call's result (`return gcd(...)`); calling it without `return` throws the answer away and the function returns `None`.
<!-- /task -->
