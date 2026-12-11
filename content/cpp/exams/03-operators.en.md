---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 % 2` in C++?
   - [ ] 1
   - [x] -1
   - [ ] 0
   > The remainder takes the sign of the left operand.
2. How does `std::string` compare with `<`?
   - [x] Alphabetically by bytes
   - [ ] By length
   - [ ] By address
   > Upper case sorts before lower case.
3. What does `std::round(2.5)` return?
   - [ ] 2
   - [x] 3
   - [ ] 2.5
   > Halves round away from zero.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more, fits in an int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```cpp starter
#include <format>
#include <iostream>

int main() {
    int total;
    std::cin >> total;
    // your code here
    std::cout << total << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>

int main() {
    int total;
    std::cin >> total;
    std::cout << std::format("{}:{:02}:{:02}\n", total / 3600, total % 3600 / 60, total % 60);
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
**Theory.** Integer `/` gives the whole quotient and `%` the remainder. `total % 3600 / 60` takes what is left after full hours and turns it into minutes; `%` and `/` share a precedence level and run left to right.

**Practice.** `{:02}` pads with zeros to two digits.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in a `std::uint8_t`, otherwise `a+b=overflow`.

```cpp starter
#include <cstdint>
#include <iostream>
#include <limits>

int main() {
    int a, b;
    while (std::cin >> a >> b) {
        // your code here
        std::cout << a << ' ' << b << '\n';
    }
}
```

```cpp solution
#include <cstdint>
#include <iostream>
#include <limits>

int main() {
    int a, b;
    while (std::cin >> a >> b) {
        constexpr int limit = std::numeric_limits<std::uint8_t>::max();
        std::cout << a << '+' << b << '=';
        if (a > limit - b) {
            std::cout << "overflow\n";
        } else {
            int sum = a + b;
            std::cout << sum << (sum % 2 == 0 ? " even" : " odd") << '\n';
        }
    }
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
**Theory.** `std::numeric_limits<std::uint8_t>::max()` is 255. Testing `a > limit - b` rearranges `a + b > limit` so the test itself cannot overflow. Reading into `int` rather than `std::uint8_t` matters: `>>` into a `uint8_t` reads a single **character**, not a number.

**Practice.** `while (std::cin >> a >> b)` stops at the end of input.
<!-- /task -->
