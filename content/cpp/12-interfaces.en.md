---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Abstract base classes with pure virtual functions, override, storing different types behind one interface with unique_ptr, templates, concepts, and when to choose each.
---

## Interfaces with virtual functions

An **abstract base class** declares what its children must do with **pure virtual** functions (`virtual double area() const = 0;`). Each derived class implements them with `override`, which makes the compiler check that the signature really matches. Code that holds a reference or pointer to the base calls the right implementation at run time (**dynamic dispatch**). A base class used this way needs a `virtual` destructor so that deleting through a base pointer destroys the whole object.

```cpp run
#include <format>
#include <iostream>
#include <memory>
#include <numbers>
#include <string>
#include <vector>

class Shape {
  public:
    virtual ~Shape() = default;
    virtual double area() const = 0;
    virtual std::string name() const = 0;
    std::string describe() const { // shared code built on the interface
        return std::format("{} with area {:.2f}", name(), area());
    }
};

class Circle : public Shape {
  public:
    explicit Circle(double r) : r_(r) {}
    double area() const override {
        return std::numbers::pi * r_ * r_;
    }
    std::string name() const override {
        return "circle";
    }

  private:
    double r_;
};

class Rect : public Shape {
  public:
    Rect(double w, double h) : w_(w), h_(h) {}
    double area() const override {
        return w_ * h_;
    }
    std::string name() const override {
        return "rect";
    }

  private:
    double w_, h_;
};

int main() {
    std::vector<std::unique_ptr<Shape>> shapes;
    shapes.push_back(std::make_unique<Circle>(1.0));
    shapes.push_back(std::make_unique<Rect>(2.0, 3.0));
    double total = 0;
    for (const auto &s : shapes) {
        std::cout << s->describe() << '\n';
        total += s->area();
    }
    std::cout << std::format("total {:.2f}\n", total);
}
```
```output
circle with area 3.14
rect with area 6.00
total 9.14
```

`std::unique_ptr<Shape>` owns each object and deletes it automatically (lesson 17); the vector can hold circles and rectangles side by side because it stores pointers to the base. `std::numbers::pi` comes from `<numbers>` (C++20).

## Templates

A **template** writes code once for many types: `template <typename T> T largest(const std::vector<T>& v)`. The compiler generates a separate version for each type used, so there is no run-time cost. Class templates work the same way: `std::vector<T>` itself is one.

```cpp run
#include <iostream>
#include <optional>
#include <string>
#include <vector>

template <typename T>
std::optional<T> largest(const std::vector<T> &items) {
    if (items.empty()) {
        return std::nullopt;
    }
    T best = items[0];
    for (const T &item : items) {
        if (best < item) {
            best = item;
        }
    }
    return best;
}

template <typename T>
class Stack {
  public:
    void push(T value) {
        items_.push_back(std::move(value));
    }
    std::optional<T> pop() {
        if (items_.empty()) {
            return std::nullopt;
        }
        T top = std::move(items_.back());
        items_.pop_back();
        return top;
    }
    std::size_t size() const {
        return items_.size();
    }

  private:
    std::vector<T> items_;
};

int main() {
    std::cout << *largest(std::vector<int>{3, 9, 4}) << ' '
              << *largest(std::vector<std::string>{"kiwi", "apple"}) << ' '
              << largest(std::vector<double>{}).has_value() << '\n';
    Stack<std::string> s;
    s.push("a");
    s.push("b");
    std::cout << *s.pop() << ' ' << s.size() << ' ' << *s.pop() << ' ' << s.pop().has_value()
              << '\n';
}
```
```output
9 kiwi 0
b 1 a 0
```

## Concepts

An unconstrained template accepts any type and fails with a long error deep inside when the type does not fit. A C++20 **concept** names the requirement up front: `template <std::totally_ordered T>` or your own `concept Priced = requires(const T& t) { { t.price() } -> std::convertible_to<long>; };`. The error then says which requirement failed. Concepts give templates the checked "interface" that virtual functions give classes, but resolved at compile time.

Choose **virtual functions** when the set of types is open and you need to store mixed types together; choose **templates with concepts** when the type is known at compile time and you want zero overhead.

```cpp run
#include <concepts>
#include <iostream>
#include <string>
#include <vector>

template <typename T>
concept Priced = requires(const T &item) {
    { item.price() } -> std::convertible_to<long>;
};

struct Food {
    std::string name;
    long cost;
    long price() const {
        return cost;
    }
};

struct Ticket {
    int seats;
    long each;
    long price() const {
        return seats * each;
    }
};

template <Priced T>
long total(const std::vector<T> &items) {
    long sum = 0;
    for (const auto &item : items) {
        sum += item.price();
    }
    return sum;
}

int main() {
    std::vector<Food> lunch = {{"nasi", 15000}, {"teh", 5000}};
    std::vector<Ticket> tickets = {{2, 250000}};
    std::cout << total(lunch) << ' ' << total(tickets) << '\n';
    std::cout << std::boolalpha << Priced<Food> << ' ' << Priced<std::string> << '\n';
    // total(std::vector<int>{1, 2}); // error: int does not satisfy Priced
}
```
```output
20000 500000
true false
```

<!-- quiz -->
1. What does `= 0` after a virtual function declare?
   - [x] A pure virtual function every child must implement
   - [ ] A default value
   - [ ] A deleted function
   > The class becomes abstract.
2. Why write `override`?
   - [x] The compiler checks it really overrides a base function
   - [ ] It is required for speed
   - [ ] It makes the function private
   > A typo in the signature becomes an error.
3. Why does a polymorphic base class need a virtual destructor?
   - [x] So deleting through a base pointer destroys the whole derived object
   - [ ] Style
   - [ ] It does not
   > Otherwise only the base part is destroyed.
4. What does a concept add to a template?
   - [x] Named requirements checked at compile time with clear errors
   - [ ] Run-time checks
   - [ ] Virtual dispatch
   > Errors name the failed requirement.
<!-- /quiz -->
