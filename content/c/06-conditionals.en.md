---
title: Conditions and decisions
level: beginner
minutes: 20
summary: if, else if and else, truthiness where zero is false, the ternary operator, switch with break and fall-through, and keeping conditions readable.
---

## if, else if, else

`if (condition) { … }` runs the block when the condition is non-zero. Chain alternatives with `else if` and finish with `else`. The first true branch wins, so order the tests from most specific to most general. Always use braces, even for one line: it prevents the classic bug of adding a second line that is not actually inside the `if`.

```c run
#include <stdio.h>

const char *grade(int score) {
    if (score < 0 || score > 100) {
        return "invalid";
    } else if (score >= 85) {
        return "A";
    } else if (score >= 70) {
        return "B";
    } else if (score >= 55) {
        return "C";
    } else {
        return "D";
    }
}

int main(void) {
    int scores[] = {92, 70, 69, 12, 101};
    for (int i = 0; i < 5; i++) {
        printf("%d -> %s\n", scores[i], grade(scores[i]));
    }
    int items = 0;
    if (!items) { // zero is false, so !0 is true
        printf("cart is empty\n");
    }
    return 0;
}
```
```output
92 -> A
70 -> B
69 -> C
12 -> D
101 -> invalid
cart is empty
```

## The ternary operator

`condition ? a : b` is an expression: it gives `a` when the condition is true and `b` otherwise. It is handy for picking a word or a small value; for anything with side effects, use a normal `if`.

```c run
#include <stdio.h>

int main(void) {
    for (int n = 0; n <= 2; n++) {
        printf("%d item%s\n", n, n == 1 ? "" : "s");
    }
    int a = 7, b = 12;
    int larger = a > b ? a : b;
    printf("larger %d, %s\n", larger, larger % 2 == 0 ? "even" : "odd");
    int weight = 2300; // grams
    int fee = weight <= 1000 ? 10000 : weight <= 5000 ? 18000 : 30000;
    printf("fee %d\n", fee);
    return 0;
}
```
```output
0 items
1 item
2 items
larger 12, even
fee 18000
```

Nested ternaries like the `fee` line read top to bottom, but more than two levels are better written as `if`/`else if`.

## switch

`switch (value)` jumps to the `case` whose constant matches, or to `default`. Execution then continues **through the following cases** until a `break`: forgetting `break` is a common bug, but listing several cases together on purpose lets them share code. `switch` works on integers and characters only, not strings.

```c run
#include <stdio.h>

int main(void) {
    const char *commands = "aqx?d";
    for (int i = 0; commands[i] != '\0'; i++) {
        char c = commands[i];
        switch (c) {
            case 'a':
            case 'd': printf("%c: move\n", c); break;
            case 'q': printf("%c: quit\n", c); break;
            case 'x':
                printf("%c: delete, ", c);
                // no break: falls through on purpose
            case '?': printf("%c: show help\n", c); break;
            default: printf("%c: unknown\n", c);
        }
    }
    return 0;
}
```
```output
a: move
q: quit
x: delete, x: show help
?: show help
d: move
```

`'x'` prints its own text and then falls into the `'?'` case. Mark intentional fall-through with a comment so readers (and linters) know it is not a mistake. To branch on strings, use `if` with `strcmp`.

<!-- quiz -->
1. Which values count as false in a C condition?
   - [ ] Only `false`
   - [x] Zero (and NULL)
   - [ ] Negative numbers
   > Everything else is true.
2. What happens in a switch case without `break`?
   - [x] Execution continues into the next case
   - [ ] Compile error
   - [ ] The switch ends
   > This is fall-through.
3. Can you switch on a string?
   - [ ] Yes
   - [x] No, only integer types like int and char
   - [ ] Only with const strings
   > Use if with strcmp.
4. What does `n == 1 ? "" : "s"` produce for n = 3?
   - [ ] `""`
   - [x] `"s"`
   - [ ] `1`
   > The condition is false, so the second value is chosen.
<!-- /quiz -->
