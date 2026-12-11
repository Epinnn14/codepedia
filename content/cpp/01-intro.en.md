---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What C++ is for, main and std::cout, std::format, compiling before running, reading compiler errors, and how the standard library guards against some mistakes.
---

## What C++ is

C++ grew out of C in the 1980s and adds classes, templates, a large standard library and automatic resource management, while keeping C's speed and direct access to memory. It powers game engines (Unreal), browsers (Chrome, Firefox), databases, trading systems, compilers and much of the software where performance matters. Modern C++ (C++11 and later) looks quite different from old C++: you rarely write `new` and `delete` by hand.

On this page your program is compiled as C++20 by the real `clang` compiler built for WebAssembly. Two features are switched off here to keep programs small: **exceptions** and run-time type information. Lesson 13 shows how errors are handled with and without exceptions.

<!-- diagram: how-code-runs -->

## Your first program

A C++ program starts in `int main()`. `#include <iostream>` brings in the stream library; `std::cout << value` sends values to standard output, and `<<` can be chained. `std::` is the namespace of the standard library. `'\n'` ends the line. Since C++20, `std::format` from `<format>` builds text with `{}` placeholders, like Python's `format`.

```cpp run
#include <format>
#include <iostream>

int main() {
    std::cout << "hello what can we build now?\n";
    int year = 2026;
    std::cout << 20 << " lessons in " << year << '\n';
    std::cout << std::format("{} lessons in {}\n", 20, year);
    std::cout << "no newline, ";
    std::cout << "then one" << std::endl; // endl also flushes the output
    return 0;
}
```
```output
hello what can we build now?
20 lessons in 2026
20 lessons in 2026
no newline, then one
```

Returning `0` from `main` means success; `main` is the only function where the `return` may be left out. Prefer `'\n'` over `std::endl`, which also flushes the buffer and is slower in loops.

## Comments and compile errors

`//` comments run to the end of the line and `/* … */` can span lines. C++ is compiled to machine code before it runs: the compiler checks syntax and types, and when it refuses it prints the file, line and column, the problem and often a hint.

```cpp run
#include <iostream>
#include <string>

// Adds 11% tax to a price in rupiah.
int with_tax(int price) {
    return price + price * 11 / 100;
}

int main() {
    std::cout << "start\n";
    std::string price = "12500";
    int total = with_tax(price);
    std::cout << total << '\n';
}
```
```output
main.cpp:12:17: error: no matching function for call to 'with_tax'
   12 |     int total = with_tax(price);
      |                 ^~~~~~~~
main.cpp:5:5: note: candidate function not viable: no known conversion from 'std::string' (aka 'basic_string<char>') to 'int' for 1st argument
    5 | int with_tax(int price) {
      |     ^        ~~~~~~~~~
1 error generated.
```

The compiler explains that no conversion turns a `std::string` into an `int`, and points at the argument. Nothing runs, so `start` is not printed. Template-heavy code can produce long messages: read the **first** error first, since later ones are often consequences of it.

## Safety nets and undefined behaviour

Like C, C++ does not check most mistakes at run time: reading past the end of an array with `[]` is undefined behaviour. The standard library offers checked alternatives: `v.at(i)` checks the index. Normally it throws an exception; here, with exceptions off, it stops the program with a message instead, which is still far better than silently reading garbage.

```cpp run
#include <iostream>
#include <vector>

int main() {
    std::vector<int> scores = {90, 75};
    std::cout << "first " << scores.at(0) << ", size " << scores.size() << '\n';
    std::cout << "before\n";
    std::cout << scores.at(2) << '\n'; // index 2 does not exist
    std::cout << "never printed\n";
}
```
```output
first 90, size 2
out_of_range was thrown in -fno-exceptions mode with message "vector"
```

The message names the problem (`out_of_range`) and the program stops. On a normal desktop build the same line throws an exception you could catch.

<!-- quiz -->
1. Where does a C++ program start?
   - [x] At `int main()`
   - [ ] At the first class
   - [ ] At `#include`
   > main may omit its return statement.
2. What does `std::` mean in `std::cout`?
   - [x] The standard library namespace
   - [ ] A type
   - [ ] A comment
   > Names are grouped in namespaces.
3. What does `v.at(i)` add over `v[i]`?
   - [x] A bounds check
   - [ ] Speed
   - [ ] Nothing
   > [] does not check.
4. Which error should you read first in a long compiler message?
   - [ ] The last one
   - [x] The first one
   - [ ] Any
   > Later errors are often follow-ups.
<!-- /quiz -->
