---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Classes with private data and public methods, constructors and member initialiser lists, const member functions, operator overloading, enum class, and destructors with RAII.
---

## Classes

A `class` bundles data (**members**) with the functions that work on it (**methods**). `private:` members can only be touched by the class's own methods, `public:` ones by everyone; `struct` is the same thing with public as the default. A **constructor** has the class's name and sets up a valid object, ideally with a **member initialiser list** (`: owner_(owner), balance_(0)`). Methods that only read are marked `const`, which lets them be called on `const` objects.

<!-- diagram: class-instances -->

```cpp run
#include <iostream>
#include <optional>
#include <string>

class Account {
  public:
    explicit Account(std::string owner) : owner_(std::move(owner)) {}

    void deposit(long amount) {
        balance_ += amount;
    }

    std::optional<std::string> withdraw(long amount) {
        if (amount > balance_) {
            return "only " + std::to_string(balance_) + " available";
        }
        balance_ -= amount;
        return std::nullopt;
    }

    long balance() const {
        return balance_;
    }
    const std::string &owner() const {
        return owner_;
    }

  private:
    std::string owner_;
    long balance_ = 0;
};

int main() {
    Account nina("Nina");
    nina.deposit(75000);
    if (auto err = nina.withdraw(100000)) {
        std::cout << "error: " << *err << '\n';
    }
    nina.withdraw(25000);
    std::cout << nina.owner() << ": " << nina.balance() << '\n';
    // nina.balance_ = 1000000; // error: 'balance_' is a private member
    Account copy = nina; // copies every member
    copy.deposit(1);
    std::cout << nina.balance() << ' ' << copy.balance() << '\n';
}
```
```output
error: only 75000 available
Nina: 50000
50000 50001
```

Keeping `balance_` private means the only way to change it is through `deposit` and `withdraw`, so the rules (no negative balance) cannot be bypassed. `explicit` stops the compiler from turning a plain string into an `Account` by accident. A trailing underscore is a common naming habit for private members.

## Operators and enum class

Classes can define operators: `operator==`, `operator+`, and `operator<<` to print with `std::cout`. C++20's `operator<=>` with `= default` generates all six comparisons from the members in order. Use `enum class` for a fixed set of named states.

```cpp run
#include <compare>
#include <iostream>

class Money {
  public:
    constexpr explicit Money(long rupiah) : rupiah_(rupiah) {}
    Money operator+(Money other) const {
        return Money(rupiah_ + other.rupiah_);
    }
    auto operator<=>(const Money &) const = default;
    friend std::ostream &operator<<(std::ostream &out, Money m) {
        return out << "Rp" << m.rupiah_;
    }

  private:
    long rupiah_;
};

enum class Size { Small, Medium, Large };

Money price(Size s) {
    switch (s) {
        case Size::Small: return Money(15000);
        case Size::Medium: return Money(20000);
        case Size::Large: return Money(26000);
    }
    return Money(0);
}

int main() {
    Money total = price(Size::Medium) + price(Size::Large);
    std::cout << total << '\n';
    std::cout << std::boolalpha << (price(Size::Small) < price(Size::Medium)) << ' '
              << (total == Money(46000)) << '\n';
}
```
```output
Rp46000
true true
```

`friend` lets the non-member `operator<<` read `rupiah_`. Because `Money` is its own type, you cannot pass a plain `long` where money is expected.

## Destructors and RAII

A **destructor** `~ClassName()` runs automatically when an object goes out of scope, in reverse order of construction. C++ builds resource management on this: an object acquires a resource (memory, a file, a lock) in its constructor and releases it in its destructor. This pattern is called **RAII** (Resource Acquisition Is Initialisation), and it is why `std::string`, `std::vector` and `std::ofstream` clean up after themselves without any `free` or `close` calls.

```cpp run
#include <iostream>
#include <string>

class Timer {
  public:
    explicit Timer(std::string name) : name_(std::move(name)) {
        std::cout << "start " << name_ << '\n';
    }
    ~Timer() {
        std::cout << "stop " << name_ << '\n';
    }

  private:
    std::string name_;
};

void work() {
    Timer t("work");
    std::cout << "  working\n";
    if (true) {
        Timer inner("inner step");
        std::cout << "  inner work\n";
    } // inner is destroyed here
    std::cout << "  returning\n";
} // t is destroyed here, on every way out of the function

int main() {
    Timer total("main");
    work();
    std::cout << "main ends\n";
}
```
```output
start main
start work
  working
start inner step
  inner work
stop inner step
  returning
stop work
main ends
stop main
```

<!-- quiz -->
1. Who can access a `private` member?
   - [x] Only the class's own methods (and friends)
   - [ ] Everyone
   - [ ] Only main
   > struct members are public by default.
2. Why mark a method `const`?
   - [x] It promises not to change the object and works on const objects
   - [ ] It is faster
   - [ ] It makes it static
   > Getters are usually const.
3. What does `auto operator<=>(const T&) const = default;` give you?
   - [x] All comparisons, member by member
   - [ ] A copy constructor
   - [ ] Printing
   > C++20 spaceship operator.
4. What is RAII?
   - [x] Acquiring a resource in a constructor and releasing it in the destructor
   - [ ] A sorting algorithm
   - [ ] A kind of pointer
   > Cleanup happens on every way out of a scope.
<!-- /quiz -->
