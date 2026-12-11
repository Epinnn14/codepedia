---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. What makes a class abstract?
   - [x] At least one pure virtual function (`= 0`)
   - [ ] The abstract keyword
   - [ ] Private members
   > It cannot be instantiated.
2. Why store derived objects as `std::unique_ptr<Base>` in a vector?
   - [x] Different derived types can share one container and are deleted automatically
   - [ ] It is faster than values
   - [ ] Required by virtual
   > Storing Base by value would slice the objects.
3. What does `template <std::integral T>` mean?
   - [x] T must be an integer type
   - [ ] T is an int variable
   - [ ] Any T
   > A standard concept from <concepts>.
<!-- /quiz -->

<!-- task -->
## Priced items

Write an abstract class `Priced` with pure virtual `long price() const` and `std::string label() const`, and a non-virtual `std::string line() const` returning `<label>: <price>`. Derive `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them as `std::vector<std::unique_ptr<Priced>>`, print each `line()`, then `total <sum>`.

```cpp starter
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Priced {
  public:
    virtual ~Priced() = default;
    // your code here
};

int main() {
    std::vector<std::unique_ptr<Priced>> items;
    std::string kind;
    while (std::cin >> kind) {
        std::string rest;
        std::getline(std::cin, rest);
    }
    std::cout << "total 0\n";
}
```

```cpp solution
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Priced {
  public:
    virtual ~Priced() = default;
    virtual long price() const = 0;
    virtual std::string label() const = 0;
    std::string line() const {
        return label() + ": " + std::to_string(price());
    }
};

class Food : public Priced {
  public:
    Food(std::string name, long price) : name_(std::move(name)), price_(price) {}
    long price() const override {
        return price_;
    }
    std::string label() const override {
        return name_;
    }

  private:
    std::string name_;
    long price_;
};

class Ticket : public Priced {
  public:
    Ticket(std::string event, long seats, long each)
        : event_(std::move(event)), seats_(seats), each_(each) {}
    long price() const override {
        return seats_ * each_;
    }
    std::string label() const override {
        return event_ + " x" + std::to_string(seats_);
    }

  private:
    std::string event_;
    long seats_, each_;
};

int main() {
    std::vector<std::unique_ptr<Priced>> items;
    std::string kind, name;
    while (std::cin >> kind >> name) {
        long a, b;
        if (kind == "food") {
            std::cin >> a;
            items.push_back(std::make_unique<Food>(name, a));
        } else {
            std::cin >> a >> b;
            items.push_back(std::make_unique<Ticket>(name, a, b));
        }
    }
    long total = 0;
    for (const auto &item : items) {
        std::cout << item->line() << '\n';
        total += item->price();
    }
    std::cout << "total " << total << '\n';
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** `line()` is written once in the base class and works for every subclass because it calls the virtual `label()` and `price()`, which dispatch to the right implementation at run time. The virtual destructor makes deleting through `std::unique_ptr<Priced>` destroy the whole object.

**Practice.** `override` makes the compiler confirm each method really overrides one in `Priced`.
<!-- /task -->

<!-- task -->
## Generic largest

Write `template <std::totally_ordered T> std::optional<T> largest(const std::vector<T>& v)` returning the largest element (the first one on ties) or `std::nullopt`. The input has three lines: integers, then decimals, then words (any may be empty). Print `largest: <value>` or `largest: none` for each line.

```cpp starter
#include <concepts>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

template <std::totally_ordered T>
std::optional<T> largest(const std::vector<T> &v) {
    // your code here
    return std::nullopt;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << "largest: none\n";
    }
}
```

```cpp solution
#include <concepts>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

template <std::totally_ordered T>
std::optional<T> largest(const std::vector<T> &v) {
    if (v.empty()) {
        return std::nullopt;
    }
    T best = v[0];
    for (const T &x : v) {
        if (best < x) {
            best = x;
        }
    }
    return best;
}

template <typename T>
std::vector<T> read_line() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<T> out;
    for (T x; in >> x;) {
        out.push_back(x);
    }
    return out;
}

template <typename T>
void report(const std::optional<T> &value) {
    if (value) {
        std::cout << "largest: " << *value << '\n';
    } else {
        std::cout << "largest: none\n";
    }
}

int main() {
    auto ints = read_line<long>();
    auto reals = read_line<double>();
    auto words = read_line<std::string>();
    report(largest(ints));
    report(largest(reals));
    report(largest(words));
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** One template works for `long`, `double` and `std::string` because all three satisfy `std::totally_ordered`; passing a type without `<` fails with a clear concept error. Using `best < x` (strictly greater) keeps the first maximum on ties. The helper templates `read_line<T>` and `report<T>` reuse the same idea for input and output.

**Practice.** `"ada" > "Ada"` because lower-case letters come after capitals in ASCII.
<!-- /task -->
