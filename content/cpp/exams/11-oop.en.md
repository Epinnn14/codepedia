---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. What is a member initialiser list?
   - [x] `: a_(x), b_(y)` after the constructor signature, initialising members
   - [ ] A list of methods
   - [ ] A vector
   > Members are initialised before the body runs.
2. Why make data members private?
   - [x] So only the class's methods can change them and keep the rules
   - [ ] For speed
   - [ ] It is required
   > Encapsulation protects invariants.
3. When does a destructor run for a local object?
   - [x] When it goes out of scope
   - [ ] At program start
   - [ ] Only if called
   > This is what RAII relies on.
<!-- /quiz -->

<!-- task -->
## Bank account

Write `class Account` with a private owner and balance, a constructor taking the owner, `void deposit(long)`, `bool withdraw(long)` (returns false and changes nothing when funds are short), and const getters. The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```cpp starter
#include <iostream>
#include <string>

class Account {
  public:
    // your code here
};

int main() {
    std::string owner;
    std::cin >> owner;
    std::cout << owner << ": 0\n";
}
```

```cpp solution
#include <iostream>
#include <string>
#include <utility>

class Account {
  public:
    explicit Account(std::string owner) : owner_(std::move(owner)) {}

    void deposit(long amount) {
        balance_ += amount;
    }

    bool withdraw(long amount) {
        if (amount > balance_) {
            return false;
        }
        balance_ -= amount;
        return true;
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
    std::string owner;
    std::cin >> owner;
    Account acc(owner);
    std::string cmd;
    long n;
    while (std::cin >> cmd >> n) {
        bool ok = true;
        if (cmd == "deposit") {
            acc.deposit(n);
        } else {
            ok = acc.withdraw(n);
        }
        if (ok) {
            std::cout << "ok " << acc.balance() << '\n';
        } else {
            std::cout << "error: insufficient funds (" << acc.balance() << ")\n";
        }
    }
    std::cout << acc.owner() << ": " << acc.balance() << '\n';
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** Private members mean the balance can only change through `deposit` and `withdraw`, so the "never negative" rule cannot be bypassed. Getters are `const` because they only read. The member initialiser list sets `owner_` before the constructor body, and `balance_ = 0` gives a default in the class itself.

**Practice.** `std::string` compares with `==` directly.
<!-- /task -->

<!-- task -->
## Money type

Write a class `Money` holding rupiah as a `long`, with `operator+`, `operator*` by an integer, a defaulted `operator<=>`, and `operator<<` that prints `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.

```cpp starter
#include <compare>
#include <iostream>
#include <string>

class Money {
  public:
    explicit Money(long rupiah = 0) : rupiah_(rupiah) {}
    // your code here

  private:
    long rupiah_;
};

int main() {
    long price, qty;
    while (std::cin >> price >> qty) {
        std::cout << price * qty << '\n';
    }
}
```

```cpp solution
#include <compare>
#include <iostream>
#include <string>

class Money {
  public:
    explicit Money(long rupiah = 0) : rupiah_(rupiah) {}

    Money operator+(Money other) const {
        return Money(rupiah_ + other.rupiah_);
    }
    Money operator*(long n) const {
        return Money(rupiah_ * n);
    }
    auto operator<=>(const Money &) const = default;

    friend std::ostream &operator<<(std::ostream &out, Money m) {
        std::string digits = std::to_string(m.rupiah_), grouped;
        for (std::size_t i = 0; i < digits.size(); ++i) {
            if (i > 0 && (digits.size() - i) % 3 == 0) {
                grouped += '.';
            }
            grouped += digits[i];
        }
        return out << "Rp" << grouped;
    }

  private:
    long rupiah_;
};

int main() {
    long price, qty;
    Money total, best;
    while (std::cin >> price >> qty) {
        Money line = Money(price) * qty;
        std::cout << qty << " x " << Money(price) << " = " << line << '\n';
        total = total + line;
        if (best < line) {
            best = line;
        }
    }
    std::cout << "total " << total << '\n' << "max " << best << '\n';
}
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Theory.** Operators make a small value type read naturally: `Money(price) * qty`, `total + line`, `best < line`. The defaulted `operator<=>` compares by the single member. `operator<<` is a `friend` so it can read the private amount, and it returns the stream so calls can be chained.

**Practice.** Inserting a `.` whenever the number of remaining digits is a multiple of three groups the thousands.
<!-- /task -->
