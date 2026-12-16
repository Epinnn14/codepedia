---
title: Probability
minutes: 30
summary: Outcomes and events, probability by counting, independence and conditional probability, expected value, and checking answers with exact fractions and with simulation.
---

## Probability by counting

When all outcomes are equally likely, the probability of an event is the number of outcomes in it divided by the number of outcomes: P(A) = |A| / |Ω|. With two dice there are 36 equally likely outcomes; what is the chance that they add up to 7?

```python run
from fractions import Fraction
from itertools import product

outcomes = list(product(range(1, 7), repeat=2))
sevens = [o for o in outcomes if sum(o) == 7]
print(len(outcomes), len(sevens), Fraction(len(sevens), len(outcomes)))
```
```output
36 6 1/6
```

`Fraction` keeps the answer exact, so 6/36 shows up as 1/6 instead of 0.16666666666666666.

## Rules that follow

- 0 ≤ P(A) ≤ 1, and the probability of all outcomes together is 1.
- P(not A) = 1 − P(A): often the easiest way in. The chance of **at least one** six in four rolls is 1 − (5/6)⁴.
- P(A or B) = P(A) + P(B) − P(A and B), the same inclusion-exclusion as for sets.

```python run
from fractions import Fraction

no_six = Fraction(5, 6) ** 4
print(1 - no_six, float(1 - no_six))
```
```output
671/1296 0.5177469135802469
```

## Independence and conditional probability

Two events are **independent** when one does not change the chance of the other: P(A and B) = P(A) × P(B). Coin flips are independent; drawing cards without putting them back is not.

The **conditional probability** P(A | B) is the chance of A when you already know B happened: P(A | B) = P(A and B) / P(B). Knowing that the dice show at least one 6, how likely is a total of 7?

```python run
from fractions import Fraction
from itertools import product

outcomes = list(product(range(1, 7), repeat=2))
some_six = [o for o in outcomes if 6 in o]
seven_and_six = [o for o in some_six if sum(o) == 7]
print(Fraction(len(seven_and_six), len(some_six)))
```
```output
2/11
```

Knowing B shrinks the outcomes to the ones in B; probability is then counted inside that smaller world.

## Expected value

The **expected value** is the average result if you repeated something many times: each value times its probability, summed. A game costs 5 000 to play; you win 20 000 with probability 1/6. Is it worth it?

```python run
from fractions import Fraction

win = Fraction(1, 6)
expected = win * 20_000 + (1 - win) * 0 - 5_000
print(expected, float(expected))
```
```output
-5000/3 -1666.6666666666667
```

A negative expected value means you lose money on average, however lucky one round may feel.

## Checking with a simulation

When the maths gets hard, simulate: repeat the experiment many times with random numbers and count. A fixed **seed** makes the run repeatable. The birthday problem: in a group of 23, how likely is it that two share a birthday?

```python run
import random

random.seed(7)
trials = 20_000
shared = sum(len(set(random.randrange(365) for _ in range(23))) < 23 for _ in range(trials))
print(round(shared / trials, 3))

exact = 1.0
for k in range(23):
    exact *= (365 - k) / 365
print(round(1 - exact, 3))
```
```output
0.511
0.507
```

Just over 50%, far more than most people guess, because 23 people form 253 pairs. The simulation and the exact answer agree to about two decimals, which is how you check either one.

<!-- quiz -->
1. What is the probability of rolling a total of 2 with two dice?
   - [x] 1/36
   - [ ] 2/36
   - [ ] 1/12
   > Only (1, 1) gives 2, out of 36 equally likely outcomes.
2. What is the easiest way to the chance of at least one head in 5 coin flips?
   - [ ] Add the chances of each flip
   - [x] 1 minus the chance of no heads at all: 1 − (1/2)⁵
   - [ ] Multiply 1/2 by 5
   > "At least one" is the opposite of "none", which is easy to compute.
3. Events A and B are independent, P(A) = 0.5 and P(B) = 0.2. What is P(A and B)?
   - [ ] 0.7
   - [x] 0.1
   - [ ] 0.3
   > For independent events, multiply.
4. Why use a fixed seed in a simulation?
   - [ ] It makes the numbers more random
   - [x] The run gives the same numbers every time, so results can be repeated and checked
   - [ ] It makes the simulation faster
   > Repeatable randomness is what lets you compare and debug.
<!-- /quiz -->
