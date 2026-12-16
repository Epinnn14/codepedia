---
title: Numbers inside the computer
minutes: 30
summary: Binary and hexadecimal, bits and bitwise operations, modular arithmetic and where it appears (clocks, hashing, check digits), the greatest common divisor, primes, and why 0.1 + 0.2 is not 0.3.
---

## Binary and hexadecimal

Computers store numbers in **binary**, base 2: each digit is a **bit**, 0 or 1, and each position is worth twice the one to its right. **Hexadecimal**, base 16, writes four bits as one digit (0 to 9, then a to f), which is why colours, memory addresses and hashes are written in hex.

```python run
n = 202
print(bin(n), hex(n), oct(n))
print(int("11001010", 2), int("ca", 16))
print(f"{n:08b}")                 # 8 bits, padded with zeros
print(2 ** 8, 2 ** 16, 2 ** 32)   # how many values fit in 8, 16 and 32 bits
```
```output
0b11001010 0xca 0o312
202 202
11001010
256 65536 4294967296
```

## Bitwise operations

Bitwise operators work on each bit: `&` (and), `|` (or), `^` (xor), `<<` and `>>` (shift). They store several yes/no flags in one number, as file permissions do.

```python run
READ, WRITE, RUN = 0b100, 0b010, 0b001
perms = READ | WRITE              # 0b110 = 6
print(perms, bool(perms & WRITE), bool(perms & RUN))
print(5 << 1, 20 >> 2)            # shifting doubles and halves
print(0b1010 ^ 0b0110)            # xor: bits that differ
```
```output
6 True False
10 5
12
```

## Modular arithmetic

`a % n` is the remainder after dividing by n, and arithmetic "mod n" wraps around like a clock: 10 o'clock plus 5 hours is 3 o'clock. It is everywhere: days of the week, hash tables picking a bucket, alternating colours, and check digits that catch typing errors.

```python run
print((10 + 5) % 12)                    # clock time
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(days[(0 + 100) % 7])              # 100 days after a Monday
print((17 * 3) % 5, ((17 % 5) * (3 % 5)) % 5)       # reduce first, same answer
print(pow(3, 200, 1000))                # 3**200 mod 1000, without the huge number
```
```output
3
Wed
1 1
1
```

The last two lines show why mod is so useful: you can reduce at every step and the answer stays the same, which keeps numbers small. Modern encryption is built on this kind of arithmetic.

## GCD and primes

The **greatest common divisor** gcd(a, b) is the largest number that divides both. Euclid's algorithm, more than 2 000 years old, is still how it is computed: replace (a, b) by (b, a mod b) until b is 0.

```python run
import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

print(gcd(84, 36), math.gcd(84, 36))

def primes_up_to(n):
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False]
    for p in range(2, int(n ** 0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
    return [i for i, ok in enumerate(is_prime) if ok]

print(primes_up_to(50))
```
```output
12 12
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
```

The **sieve of Eratosthenes** crosses out the multiples of each prime; what remains is prime.

## Why 0.1 + 0.2 is not 0.3

Decimals are stored as binary fractions with a fixed number of bits, and 0.1 has no exact binary form, just as 1/3 has no exact decimal form. Tiny errors appear:

```python run
from decimal import Decimal
import math

print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"))
print(round(2.675, 2))   # 2.675 is stored as slightly less than 2.675
```
```output
0.30000000000000004 False
True
0.3
2.67
```

Compare floats with `math.isclose`, never `==`. For money, store whole units (cents or rupiah) as integers, or use `Decimal`.

<!-- quiz -->
1. What is binary `1011` in decimal?
   - [x] 11
   - [ ] 13
   - [ ] 1011
   > 8 + 0 + 2 + 1 = 11.
2. What is `(23 + 15) % 24`, read as a clock?
   - [ ] 38
   - [x] 14
   - [ ] 15
   > 23:00 plus 15 hours is 14:00 the next day.
3. How should money be stored in a program?
   - [ ] As a float, for example 19.99
   - [x] As whole numbers of the smallest unit, or as Decimal
   - [ ] As text
   > Floats cannot represent most decimals exactly, and the errors add up.
4. What does Euclid's algorithm compute?
   - [ ] Whether a number is prime
   - [x] The greatest common divisor of two numbers
   - [ ] The square root
   > It repeats (a, b) → (b, a mod b) until the remainder is 0.
<!-- /quiz -->
