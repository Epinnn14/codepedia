---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `std::cin >> word` read into a std::string?
   - [x] One whitespace-separated word
   - [ ] A whole line
   - [ ] One character
   > Use std::getline for whole lines.
2. After `std::cin >> n;`, why might `std::getline` return an empty line?
   - [x] >> leaves the newline in the stream
   - [ ] getline is broken
   - [ ] n is too big
   > Skip it with std::ws.
3. Which iomanip setting stays active after use?
   - [x] `std::fixed` and `std::setprecision`
   - [ ] `std::setw`
   - [ ] None
   > setw applies to the next value only.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```cpp starter
#include <format>
#include <iostream>
#include <string>

int main() {
    std::string name;
    long qty, price, grand = 0;
    while (std::cin >> name >> qty >> price) {
        grand += qty * price;
        // your code here
    }
    std::cout << grand << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>
#include <string>

int main() {
    std::string name;
    long qty, price, grand = 0;
    while (std::cin >> name >> qty >> price) {
        grand += qty * price;
        std::cout << std::format("{:<8}{:>3} {:>8}\n", name, qty, qty * price);
    }
    std::cout << std::string(20, '-') << '\n' << std::format("{:<12}{:>8}\n", "TOTAL", grand);
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Theory.** In a `std::format` field, `<` aligns left and `>` right, and the number is the minimum width. The widths add up: 8 + 3 + 1 + 8 = 20, matching the separator and the `12 + 8` total line, so the columns line up.

**Practice.** `std::string(20, '-')` repeats a character without a loop.
<!-- /task -->

<!-- task -->
## Line checker

Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (no spaces, an optional leading `-`). Then print `sum <s>` of the valid numbers.

```cpp starter
#include <charconv>
#include <iostream>
#include <string>

int main() {
    std::string line;
    int n = 0;
    while (std::getline(std::cin, line)) {
        ++n;
        // your code here
        std::cout << n << ": " << line << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <string>

int main() {
    std::string line;
    int n = 0;
    long sum = 0;
    while (std::getline(std::cin, line)) {
        ++n;
        if (line.empty()) {
            std::cout << n << ": empty\n";
            continue;
        }
        long value = 0;
        auto [end, error] = std::from_chars(line.data(), line.data() + line.size(), value);
        if (error == std::errc() && end == line.data() + line.size()) {
            std::cout << n << ": ok " << value << '\n';
            sum += value;
        } else {
            std::cout << n << ": bad \"" << line << "\"\n";
        }
    }
    std::cout << "sum " << sum << '\n';
}
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Theory.** `std::from_chars` is strict: it does not skip spaces, does not accept a `+` sign, and reports both an error code and where it stopped. Requiring it to stop exactly at the end of the line rejects trailing text. Reading whole lines first keeps one bad line from affecting the rest.

**Practice.** Structured bindings unpack the result into `end` and `error`.
<!-- /task -->
