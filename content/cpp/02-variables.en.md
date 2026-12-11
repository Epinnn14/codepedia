---
title: Variables, values and types
level: beginner
minutes: 20
summary: Declaring variables, int, double, char, bool and std::string, auto, brace initialisation and narrowing, const and constexpr, sizes, and static_cast.
---

## Declaring variables

A variable has a type and a name: `int count = 3;`. Common types: `int` (whole numbers), `double` (decimals), `char` (one character), `bool` (`true`/`false`) and `std::string` (text, from `<string>`). `auto` lets the compiler deduce the type from the initial value; the variable still has one fixed type. Local variables of built-in types are **not** initialised automatically, so always give a value.

**Brace initialisation** `int n{3};` works for every type and refuses **narrowing** conversions that lose information, such as putting `2.7` into an `int`.

```cpp run
#include <iostream>
#include <string>

int main() {
    int count = 3;
    count += 1;
    double price{12500.5};
    char grade = 'A';
    bool paid = true;
    std::string name = "Sari";
    auto city = std::string("Bandung"); // auto: std::string
    auto items = 4;                     // auto: int
    std::cout << count << ' ' << price << ' ' << grade << ' ' << paid << ' ' << name << ' ' << city
              << ' ' << items << '\n';
    std::cout << std::boolalpha << paid << ' ' << name.size() << '\n';
}
```
```output
4 12500.5 A 1 Sari Bandung 4
true 4
```

`bool` prints as `1` unless you send `std::boolalpha` to the stream. `name.size()` asks the string for its length: `std::string` is a class with methods, unlike C's character arrays.

```cpp run
#include <iostream>

int main() {
    int whole{2.7}; // narrowing: rejected by brace initialisation
    std::cout << whole << '\n';
}
```
```output
main.cpp:4:15: error: type 'double' cannot be narrowed to 'int' in initializer list [-Wc++11-narrowing]
    4 |     int whole{2.7}; // narrowing: rejected by brace initialisation
      |               ^~~
main.cpp:4:15: note: insert an explicit cast to silence this issue
    4 |     int whole{2.7}; // narrowing: rejected by brace initialisation
      |               ^~~
      |               static_cast<int>( )
main.cpp:4:15: warning: implicit conversion from 'double' to 'int' changes value from 2.7 to 2 [-Wliteral-conversion]
    4 |     int whole{2.7}; // narrowing: rejected by brace initialisation
      |              ~^~~
1 warning and 1 error generated.
```

With `int whole = 2.7;` the fraction would be dropped silently; the braces turn that into a compile error.

## Constants and sizes

`const` makes a variable read-only. `constexpr` goes further: the value must be known at compile time, so it can size arrays and be used in other constant expressions. `sizeof` gives the size in bytes; `<cstdint>` offers exact sizes such as `std::int64_t`, and `std::numeric_limits<T>` reports the range of a type.

## Conversions

Mixing types converts silently (an `int` meeting a `double` becomes a `double`). Write conversions you mean with `static_cast<T>(value)`: it is easy to search for and refuses unrelated conversions that a C-style cast would allow.

```cpp run
#include <cstdint>
#include <iostream>
#include <limits>

constexpr double TAX_RATE = 0.11;
constexpr int DAYS = 7;

int main() {
    const int max_users = 100;
    int week[DAYS] = {}; // constexpr can size an array
    std::cout << max_users << ' ' << TAX_RATE << ' ' << sizeof week / sizeof week[0] << '\n';
    std::cout << sizeof(int) << ' ' << sizeof(long long) << ' ' << sizeof(double) << '\n';
    std::cout << std::numeric_limits<int>::max() << '\n';
    std::int64_t population = 8'100'000'000; // ' separates digits
    std::cout << population << '\n';

    int total = 7, people = 2;
    std::cout << total / people << ' ' << static_cast<double>(total) / people << '\n';
    std::cout << static_cast<int>(9.99) << ' ' << static_cast<char>(65) << '\n';
}
```
```output
100 0.11 7
4 8 8
2147483647
8100000000
3 3.5
9 A
```

`7 / 2` is `3` because both operands are `int`; casting one of them to `double` gives `3.5`. Digit separators (`8'100'000'000`) make long numbers readable.

<!-- quiz -->
1. What does `auto x = 4;` make x?
   - [x] An int
   - [ ] Any type, changeable later
   - [ ] A string
   > The type is fixed once deduced.
2. Why does `int n{2.7};` fail to compile?
   - [x] Braces reject narrowing conversions
   - [ ] 2.7 is too large
   - [ ] Braces are only for arrays
   > = would drop the fraction silently.
3. What is the difference between `const` and `constexpr`?
   - [x] constexpr must be known at compile time
   - [ ] None
   - [ ] const is faster
   > constexpr can size arrays.
4. Which cast should you use to turn an int into a double explicitly?
   - [x] `static_cast<double>(n)`
   - [ ] `(double)n` only
   - [ ] `reinterpret_cast`
   > It is checked and searchable.
<!-- /quiz -->
