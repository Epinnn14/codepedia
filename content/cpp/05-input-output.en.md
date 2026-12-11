---
title: Input and output
level: beginner
minutes: 25
summary: Reading with std::cin >> and checking the stream, reading lines with std::getline, parsing with std::istringstream and std::from_chars, formatting with iomanip and std::format, and std::cerr.
---

## Reading values

`std::cin >> x` skips whitespace and reads one value of `x`'s type. The expression returns the stream, which converts to `false` when reading failed (end of input or text that is not a number), so `while (std::cin >> x)` reads values until there are none left. After a failure the stream stays in a failed state until you call `std::cin.clear()`.

```cpp run stdin="Sari 24\n1.5 2.25\n3\n"
#include <iostream>
#include <string>

int main() {
    std::string name;
    int age;
    if (!(std::cin >> name >> age)) {
        std::cout << "expected a name and an age\n";
        return 1;
    }
    std::cout << name << " will be " << age + 1 << " next year\n";

    double value, sum = 0;
    int count = 0;
    while (std::cin >> value) {
        sum += value;
        ++count;
    }
    std::cout << count << " numbers, sum " << sum << '\n';
}
```
```output
Sari will be 25 next year
3 numbers, sum 6.75
```

`>>` into a `std::string` reads one word; the string grows as needed, so there is no buffer to overflow.

## Reading lines

`std::getline(std::cin, line)` reads a whole line without its newline, and also returns the stream, so it fits in a `while`. To parse a line, wrap it in a `std::istringstream` and read from it with `>>`, or use `std::from_chars` for a strict number check that reports exactly where parsing stopped. Mixing `>>` and `getline` needs care: `>>` leaves the newline behind, so call `std::getline` once more or use `std::ws` to skip it.

```cpp run stdin="21\n12abc\n\nhello big world\n-4\n"
#include <charconv>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    int number = 0;
    while (std::getline(std::cin, line)) {
        ++number;
        if (line.empty()) {
            std::cout << number << ": empty\n";
            continue;
        }
        long value = 0;
        auto [end, error] = std::from_chars(line.data(), line.data() + line.size(), value);
        if (error == std::errc() && end == line.data() + line.size()) {
            std::cout << number << ": " << value << " doubled is " << value * 2 << '\n';
            continue;
        }
        std::istringstream words(line);
        std::string word;
        int count = 0;
        while (words >> word) {
            ++count;
        }
        std::cout << number << ": not a number, " << count << " word(s)\n";
    }
}
```
```output
1: 21 doubled is 42
2: not a number, 1 word(s)
3: empty
4: not a number, 3 word(s)
5: -4 doubled is -8
```

`std::from_chars` returns a pointer to where it stopped and an error code; requiring it to stop at the end of the line rejects `12abc`. It does not skip spaces and never allocates, which makes it the fastest number parser in the library.

## Formatting output

`<iomanip>` manipulators change how the next values print: `std::setw(8)` sets a width, `std::left`/`std::right` choose alignment, `std::fixed << std::setprecision(2)` fixes two decimals. They are sticky (except `setw`), which is easy to forget; `std::format` keeps formatting local to one call and is usually clearer. `std::cerr` writes to standard error.

```cpp run
#include <format>
#include <iomanip>
#include <iostream>

int main() {
    const char *items[] = {"tea", "fried rice", "cake"};
    int qty[] = {2, 1, 3};
    double price[] = {5000, 25000, 18000.5};

    std::cout << std::left << std::setw(12) << "item" << std::right << std::setw(4) << "qty"
              << std::setw(12) << "total" << '\n';
    std::cout << std::fixed << std::setprecision(2);
    for (int i = 0; i < 3; ++i) {
        std::cout << std::left << std::setw(12) << items[i] << std::right << std::setw(4) << qty[i]
                  << std::setw(12) << qty[i] * price[i] << '\n';
    }
    std::cout << 1.0 / 3 << " (fixed is still on)\n";
    std::cout << std::format("{:<12}{:>4}{:>12.2f}\n", "water", 4, 4 * 3000.0);
    std::cerr << "this line goes to stderr\n";
}
```
```output
item         qty       total
tea            2    10000.00
fried rice     1    25000.00
cake           3    54001.50
0.33 (fixed is still on)
water          4    12000.00
this line goes to stderr
```

<!-- quiz -->
1. What does `while (std::cin >> x)` stop on?
   - [x] End of input or a value that cannot be read as x
   - [ ] A blank line
   - [ ] Never
   > The stream converts to false.
2. What does `std::getline` leave out of the line?
   - [x] The newline
   - [ ] Spaces
   - [ ] Nothing
   > >> leaves the newline in the stream.
3. Why use `std::from_chars` to validate a number?
   - [x] It reports where parsing stopped and never throws
   - [ ] It accepts any text
   - [ ] It prints errors
   > Check both the error code and the end pointer.
4. Which iomanip setting resets after one value?
   - [x] `std::setw`
   - [ ] `std::setprecision`
   - [ ] `std::fixed`
   > The others are sticky.
<!-- /quiz -->
