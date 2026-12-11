---
title: Exam: Loops and repetition
---

<!-- quiz -->
1. What does `for (auto& x : v) x *= 2;` do?
   - [x] Doubles every element of v
   - [ ] Doubles copies only
   - [ ] Compile error
   > auto& refers to each element.
2. What is wrong with counting down `for (std::size_t i = n - 1; i >= 0; --i)`?
   - [x] i >= 0 is always true for unsigned
   - [ ] Nothing
   - [ ] --i is invalid
   > Use i > 0 with index i - 1.
3. Which statement skips to the next iteration?
   - [x] `continue`
   - [ ] `break`
   - [ ] `return`
   > break leaves the loop.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```cpp starter
#include <format>
#include <iostream>

int main() {
    int n;
    std::cin >> n;
    // your code here
    std::cout << n << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>

int main() {
    int n;
    std::cin >> n;
    for (int row = 1; row <= n; ++row) {
        for (int col = 1; col <= n; ++col) {
            std::cout << std::format("{:>4}", row * col);
        }
        std::cout << '\n';
    }
}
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
**Theory.** The inner loop runs completely for each turn of the outer one, so the body runs n × n times. Counting from 1 with `<=` matches the table's numbers.

**Practice.** The newline goes after the inner loop, once per row.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.

```cpp starter
#include <algorithm>
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t start;
    while (std::cin >> start) {
        // your code here
        std::cout << start << '\n';
    }
}
```

```cpp solution
#include <algorithm>
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t start;
    while (std::cin >> start) {
        std::int64_t n = start, peak = start;
        int steps = 0;
        while (n != 1) {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            ++steps;
            peak = std::max(peak, n);
        }
        std::cout << start << ": " << steps << " steps, peak " << peak << '\n';
    }
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** `while` fits when the number of turns is not known in advance; the condition is checked first, so 1 takes zero steps. `std::max` keeps a running maximum.

**Practice.** `std::int64_t` leaves room for large peaks.
<!-- /task -->
