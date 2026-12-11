---
title: Functions
level: beginner
minutes: 25
summary: Declaring and defining functions, passing by value, by reference and by const reference, returning values, default arguments, overloading, recursion and the call stack.
---

## Functions and parameters

A function has a return type, a name, parameters and a body. How a parameter is written decides what the function receives:

- `int n` (**by value**): a copy; changes stay inside the function.
- `int& n` (**by reference**): an alias for the caller's variable; changes are visible to the caller.
- `const std::string& s` (**by const reference**): no copy and no changes, the usual choice for large inputs.

A function must be declared before use; a prototype like `int add(int, int);` at the top is enough.

<!-- diagram: call-stack -->

```cpp run
#include <iostream>
#include <string>
#include <vector>

void try_reset(int n) {
    n = 0; // the copy only
}

void reset(int &n) {
    n = 0; // the caller's variable
}

double average(const std::vector<int> &values) { // no copy, read-only
    if (values.empty()) {
        return 0;
    }
    long sum = 0;
    for (int v : values) {
        sum += v;
    }
    return static_cast<double>(sum) / values.size();
}

struct MinMax {
    int lo, hi;
};

MinMax min_max(const std::vector<int> &v) {
    MinMax r{v[0], v[0]};
    for (int x : v) {
        r.lo = std::min(r.lo, x);
        r.hi = std::max(r.hi, x);
    }
    return r;
}

int main() {
    int score = 42;
    try_reset(score);
    std::cout << score << ' ';
    reset(score);
    std::cout << score << '\n';
    std::vector<int> data = {7, 3, 9, 4};
    auto [lo, hi] = min_max(data);
    std::cout << average(data) << ' ' << lo << ' ' << hi << '\n';
}
```
```output
42 0
5.75 3 9
```

Returning a small struct and unpacking it with **structured bindings** (`auto [lo, hi] = …`) is the modern way to return several values, instead of output parameters.

## Default arguments and overloading

Parameters can have **default values** (`int width = 10`), which callers may leave out. Several functions may share a name if their parameter types differ (**overloading**); the compiler picks the best match at compile time.

```cpp run
#include <format>
#include <iostream>
#include <string>

std::string line(const std::string &label, int width = 10, char fill = '.') {
    std::string out = label;
    while (out.size() < static_cast<std::size_t>(width)) {
        out += fill;
    }
    return out;
}

std::string show(int n) {
    return std::format("int {}", n);
}
std::string show(double d) {
    return std::format("double {:.2f}", d);
}
std::string show(const std::string &s) {
    return "string \"" + s + "\"";
}

int main() {
    std::cout << line("tea") << "|\n" << line("rice", 6) << "|\n" << line("cake", 8, '-') << "|\n";
    std::cout << show(3) << ", " << show(2.5) << ", " << show(std::string("hi")) << '\n';
}
```
```output
tea.......|
rice..|
cake----|
int 3, double 2.50, string "hi"
```

## Recursion

A function may call itself. Each call gets its own frame on the call stack with its own parameters and locals, and a **base case** must stop the recursion. Deep recursion can overflow the stack, so prefer a loop when it is just as clear.

```cpp run
#include <iostream>
#include <string>

long long factorial(int n) {
    return n <= 1 ? 1 : n * factorial(n - 1);
}

int gcd(int a, int b) {
    return b == 0 ? a : gcd(b, a % b);
}

void countdown(int n, const std::string &indent = "") {
    if (n == 0) {
        std::cout << indent << "liftoff\n";
        return;
    }
    std::cout << indent << n << '\n';
    countdown(n - 1, indent + "  ");
}

int main() {
    std::cout << factorial(5) << ' ' << factorial(20) << ' ' << gcd(84, 36) << '\n';
    countdown(3);
}
```
```output
120 2432902008176640000 12
3
  2
    1
      liftoff
```

<!-- quiz -->
1. Which parameter lets a function change the caller's int?
   - [ ] `int n`
   - [x] `int& n`
   - [ ] `const int& n`
   > A reference is an alias.
2. Why pass a large vector as `const std::vector<int>&`?
   - [x] No copy, and the function cannot change it
   - [ ] It is required
   - [ ] To change it
   > By value would copy every element.
3. What is function overloading?
   - [x] Several functions with one name and different parameter types
   - [ ] Calling a function too often
   - [ ] Recursion
   > Chosen at compile time.
4. What does `auto [lo, hi] = min_max(v);` do?
   - [x] Unpacks the returned struct into two variables
   - [ ] Creates an array
   - [ ] Declares a lambda
   > Structured bindings.
<!-- /quiz -->
