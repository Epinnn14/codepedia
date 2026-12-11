---
title: Exam: Conditions and decisions
---

<!-- quiz -->
1. Where does a variable declared in `if (auto x = f(); x > 0)` live?
   - [x] Only in the if and its else
   - [ ] In the whole function
   - [ ] Globally
   > A C++17 if with an initialiser.
2. Can you `switch` on a std::string?
   - [ ] Yes
   - [x] No, only integral and enum types
   - [ ] Only in C++20
   > Use if with ==.
3. What does `enum class` prevent?
   - [x] Silent conversion to int and name clashes
   - [ ] Using switch
   - [ ] Comparisons
   > Values are written Type::Value.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`.

```cpp starter
#include <charconv>
#include <iostream>
#include <optional>
#include <string>

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        // your code here
        std::cout << line << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <optional>
#include <string>

std::optional<int> parse(const std::string &s) {
    int v = 0;
    auto [end, error] = std::from_chars(s.data(), s.data() + s.size(), v);
    if (error != std::errc() || end != s.data() + s.size()) {
        return std::nullopt;
    }
    return v;
}

std::string letter(std::optional<int> score) {
    if (!score || *score < 0 || *score > 100) {
        return "invalid";
    } else if (*score >= 85) {
        return "A";
    } else if (*score >= 70) {
        return "B";
    } else if (*score >= 55) {
        return "C";
    }
    return "D";
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << line << ' ' << letter(parse(line)) << '\n';
    }
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Theory.** `std::optional<int>` separates "not a number" from the grading logic. After the validity check, an `else if` chain from the highest grade down only needs a lower bound per branch, because higher scores were taken by earlier branches.

**Practice.** Test both sides of every boundary (84 and 85, 54 and 55).
<!-- /task -->

<!-- task -->
## Calculator commands

Each line is `a op b` with integers and an operator character `+ - * / %`. Use a `switch` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.

```cpp starter
#include <iostream>

int main() {
    long a, b;
    char op;
    while (std::cin >> a >> op >> b) {
        // your code here
        std::cout << a << op << b << '\n';
    }
}
```

```cpp solution
#include <iostream>

int main() {
    long a, b;
    char op;
    while (std::cin >> a >> op >> b) {
        switch (op) {
            case '+': std::cout << a + b << '\n'; break;
            case '-': std::cout << a - b << '\n'; break;
            case '*': std::cout << a * b << '\n'; break;
            case '/':
            case '%':
                if (b == 0) {
                    std::cout << "error: division by zero\n";
                } else {
                    std::cout << (op == '/' ? a / b : a % b) << '\n';
                }
                break;
            default: std::cout << "error: unknown operator " << op << '\n';
        }
    }
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Theory.** `switch` on a `char` jumps straight to the matching case. Grouping `'/'` and `'%'` lets them share the zero check. Division by zero is undefined behaviour, so it is checked before dividing; integer division truncates toward zero, so -9 / 2 is -4.

**Practice.** `>>` into a `char` skips whitespace and reads the operator.
<!-- /task -->
