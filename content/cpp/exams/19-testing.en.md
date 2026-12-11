---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. Why does a test helper print both the actual and expected values?
   - [x] So you can tell whether the code or the test is wrong
   - [ ] For speed
   - [ ] It is required
   > EXPECT_EQ does the same.
2. When is `static_assert(f(3) == 9)` evaluated?
   - [x] At compile time, f must be constexpr
   - [ ] At run time
   - [ ] Never
   > A failure stops compilation.
3. What does `std::source_location::current()` used as a default argument record?
   - [x] Where the function was called from
   - [ ] The current time
   - [ ] The function name only
   > A macro-free __LINE__.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`split_bill(total, people)` should return `std::optional<std::vector<long>>`: each person's share, where the first `total % people` people pay one more so the shares add up to the total, or `std::nullopt` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.

```cpp starter
#include <iostream>
#include <optional>
#include <vector>

std::optional<std::vector<long>> split_bill(long total, int people) {
    // your code here
    return std::vector<long>(people, total / people);
}

int run_tests() {
    int passed = 0;
    passed += split_bill(100, 4) == std::optional(std::vector<long>{25, 25, 25, 25});
    passed += split_bill(10, 3) == std::optional(std::vector<long>{4, 3, 3});
    passed += split_bill(5, 0) == std::nullopt;
    return passed;
}

int main() {
    std::cout << "tests " << run_tests() << "/3\n";
}
```

```cpp solution
#include <iostream>
#include <optional>
#include <vector>

std::optional<std::vector<long>> split_bill(long total, int people) {
    if (people <= 0) {
        return std::nullopt;
    }
    std::vector<long> shares(people, total / people);
    for (long i = 0; i < total % people; ++i) {
        ++shares[i];
    }
    return shares;
}

int run_tests() {
    int passed = 0;
    passed += split_bill(100, 4) == std::optional(std::vector<long>{25, 25, 25, 25});
    passed += split_bill(10, 3) == std::optional(std::vector<long>{4, 3, 3});
    passed += split_bill(5, 0) == std::nullopt;
    return passed;
}

int main() {
    std::cout << "tests " << run_tests() << "/3\n";
    long total;
    int people;
    while (std::cin >> total >> people) {
        if (auto shares = split_bill(total, people)) {
            for (std::size_t i = 0; i < shares->size(); ++i) {
                std::cout << (i ? " " : "") << (*shares)[i];
            }
            std::cout << '\n';
        } else {
            std::cout << "error: no people\n";
        }
    }
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The buggy version only divides, so 10 / 3 gives three shares of 3 and one rupiah disappears; with 0 people it divides by zero, which is undefined behaviour (it stops the starter here). The tests encode both rules, and `std::optional` turns "no people" into a value the caller must check. Adding 1 to the first `total % people` shares fixes the sum.

**Practice.** `std::optional` and `std::vector` both support `==`, so a whole expected result can be compared in one expression.
<!-- /task -->

<!-- task -->
## Check helper

Write a function template `check(name, got, want)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>`, and updates passed and failed counters. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it, call `check`, and finish with `<passed> passed, <failed> failed`.

```cpp starter
#include <cstdint>
#include <iostream>
#include <string>

int passed = 0, failed = 0;

// your code here

int main() {
    std::string name;
    std::int64_t a, b, want;
    char op;
    while (std::cin >> name >> a >> op >> b >> want) {
        std::cout << name << '\n';
    }
}
```

```cpp solution
#include <cstdint>
#include <iostream>
#include <string>

int passed = 0, failed = 0;

template <typename T>
void check(const std::string &name, const T &got, const T &want) {
    if (got == want) {
        ++passed;
        std::cout << "ok " << name << '\n';
    } else {
        ++failed;
        std::cout << "FAIL " << name << ": got " << got << ", want " << want << '\n';
    }
}

std::int64_t eval(std::int64_t a, char op, std::int64_t b) {
    switch (op) {
        case '+': return a + b;
        case '-': return a - b;
        default: return a * b;
    }
}

int main() {
    std::string name;
    std::int64_t a, b, want;
    char op;
    while (std::cin >> name >> a >> op >> b >> want) {
        check(name, eval(a, op, b), want);
    }
    std::cout << passed << " passed, " << failed << " failed\n";
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** A template lets one `check` compare any type with `==` and `<<`, the same shape as `EXPECT_EQ` in GoogleTest. It reports both values on failure and counts results instead of stopping, so every test runs. `>>` reads `10-15` as 10, `-`, 15 because each extraction stops where its type ends.

**Practice.** `std::int64_t` holds 10¹⁰, which overflows a 32-bit `int`.
<!-- /task -->
