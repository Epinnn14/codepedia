---
title: Strings and text
level: beginner
minutes: 25
summary: std::string basics, size, substr, find and replace, concatenation and comparison, std::string_view, looping over characters, changing case, and std::format.
---

## std::string

`std::string` owns its characters and manages memory for you: it grows as you append, copies when you copy it, and frees itself when it goes out of scope. Useful members: `size()`, `empty()`, `substr(pos, len)`, `find(text)` (returns `std::string::npos` when missing), `replace`, `starts_with` and `ends_with` (C++20), `+` and `+=` to join. Indexing with `[i]` gives a `char`; `at(i)` checks the index.

```cpp run
#include <iostream>
#include <string>

int main() {
    std::string email = "sari.dewi@example.com";
    auto at = email.find('@');
    std::cout << email.size() << ' ' << at << '\n';
    std::cout << email.substr(0, at) << " | " << email.substr(at + 1) << '\n';
    std::cout << std::boolalpha << email.ends_with(".com") << ' '
              << (email.find("xyz") == std::string::npos) << '\n';

    std::string greeting = "Hello";
    greeting += ", ";
    greeting = greeting + "World";
    greeting.replace(0, 5, "Halo");
    std::cout << greeting << ' ' << greeting[0] << ' ' << greeting.back() << '\n';

    std::string copy = greeting; // an independent copy
    copy[0] = 'h';
    std::cout << greeting << " / " << copy << '\n';
}
```
```output
21 9
sari.dewi | example.com
true true
Halo, World H d
Halo, World / halo, World
```

Copying a `std::string` copies its characters, so changing `copy` leaves `greeting` alone. Positions are `std::size_t` values counted from 0.

## Looping and changing case

A range-based `for` visits each character. `<cctype>` functions such as `std::toupper` and `std::isdigit` work on single characters (cast to `unsigned char` first), and `<algorithm>` applies them to the whole string with `std::transform`. Like C, these work byte by byte, so UTF-8 letters such as `é` take two bytes.

```cpp run
#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string text = "Halo, Dunia 2026";
    int digits = 0;
    for (char c : text) {
        if (std::isdigit(static_cast<unsigned char>(c))) {
            ++digits;
        }
    }
    std::string upper = text;
    std::transform(upper.begin(), upper.end(), upper.begin(),
                   [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
    std::string reversed(text.rbegin(), text.rend());
    std::cout << upper << ", " << digits << " digits\n" << reversed << '\n';
    std::cout << std::string(10, '-') << '\n';
    std::cout << std::string("café").size() << " bytes\n";
}
```
```output
HALO, DUNIA 2026, 4 digits
6202 ainuD ,olaH
----------
5 bytes
```

`std::string(text.rbegin(), text.rend())` builds a string from a reversed range of characters, and `std::string(10, '-')` repeats a character. The lambda `[](unsigned char c) { … }` is a small inline function (lesson 16).

## string_view and format

`std::string_view` is a lightweight **view** of characters owned by someone else: no copy, no allocation. Use it for function parameters that only read text; it accepts `std::string`, literals and parts of strings. Never keep a `string_view` longer than the text it points to. `std::format` builds strings with width, alignment and precision: `{:<8}` left-aligns in 8 columns, `{:>6.2f}` right-aligns a number with 2 decimals.

```cpp run
#include <format>
#include <iostream>
#include <string>
#include <string_view>

int count_char(std::string_view text, char wanted) {
    int n = 0;
    for (char c : text) {
        n += c == wanted;
    }
    return n;
}

int main() {
    std::string sentence = "banana bread";
    std::cout << count_char(sentence, 'a') << ' ' << count_char("abracadabra", 'a') << '\n';
    std::string_view first_word = std::string_view(sentence).substr(0, 6);
    std::cout << first_word << ' ' << first_word.size() << '\n';

    std::cout << std::format("{:<8}|{:>6.2f}|{:^7}|{:x}\n", "tea", 4.5, "mid", 255);
    std::string label = std::format("order-{:03}", 7);
    std::cout << label << '\n';
}
```
```output
4 5
banana 6
tea     |  4.50|  mid  |ff
order-007
```

<!-- quiz -->
1. What does `s.find("x")` return when "x" is not in s?
   - [ ] -1
   - [x] `std::string::npos`
   - [ ] 0
   > Compare the result with npos.
2. What happens to `a` when you change `b` after `std::string b = a;`?
   - [ ] a changes too
   - [x] Nothing, b is a separate copy
   - [ ] Compile error
   > std::string has value semantics.
3. When is `std::string_view` a good parameter type?
   - [x] When the function only reads the text
   - [ ] When it stores the text for later
   - [ ] Never
   > A view must not outlive the text.
4. What does `{:>6.2f}` do in std::format?
   - [x] Right-aligns in 6 columns with 2 decimals
   - [ ] Prints 6 decimals
   - [ ] Left-aligns
   > Alignment, width, precision, type.
<!-- /quiz -->
