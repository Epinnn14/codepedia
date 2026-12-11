---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `17 % 5`?
   - [ ] 3
   - [x] 2
   - [ ] 3.4
   > % gives the remainder.
2. Which expression tests whether bit 2 is set in `flags`?
   - [x] `flags & (1 << 2)`
   - [ ] `flags | 2`
   - [ ] `flags == 2`
   > & keeps only the bits set in both.
3. Is signed integer overflow defined in C?
   - [ ] Yes, it wraps
   - [x] No, it is undefined behaviour
   - [ ] It saturates
   > Unsigned arithmetic wraps; signed does not.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more, fits in an int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```c starter
#include <stdio.h>

int main(void) {
    int total;
    if (scanf("%d", &total) != 1) {
        return 1;
    }
    // your code here
    printf("%d\n", total);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    int total;
    if (scanf("%d", &total) != 1) {
        return 1;
    }
    int h = total / 3600;
    int m = total % 3600 / 60;
    int s = total % 60;
    printf("%d:%02d:%02d\n", h, m, s);
    return 0;
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Theory.** Integer `/` gives the whole quotient and `%` the remainder. `total % 3600 / 60` takes the seconds left after full hours and turns them into minutes; the two operators have the same precedence and run left to right.

**Practice.** `%02d` pads with zeros to width 2.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in an `unsigned char` (0 to 255), otherwise `a+b=overflow`.

```c starter
#include <stdio.h>

int main(void) {
    unsigned a, b;
    while (scanf("%u %u", &a, &b) == 2) {
        // your code here
        printf("%u %u\n", a, b);
    }
    return 0;
}
```

```c solution
#include <limits.h>
#include <stdio.h>

int main(void) {
    unsigned a, b;
    while (scanf("%u %u", &a, &b) == 2) {
        if (a > UCHAR_MAX - b) {
            printf("%u+%u=overflow\n", a, b);
        } else {
            unsigned char sum = (unsigned char)(a + b);
            printf("%u+%u=%u %s\n", a, b, sum, sum % 2 == 0 ? "even" : "odd");
        }
    }
    return 0;
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Theory.** Storing 260 in an `unsigned char` would silently wrap to 4. Checking `a > UCHAR_MAX - b` rearranges `a + b > 255` so the check itself cannot overflow, which matters with larger types. The ternary picks the word.

**Practice.** `while (scanf(...) == 2)` reads pairs until the input ends.
<!-- /task -->
