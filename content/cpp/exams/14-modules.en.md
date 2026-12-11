---
title: Exam: Modules and packages
---

<!-- quiz -->
1. What does `#pragma once` do?
   - [x] Includes the header at most once per file
   - [ ] Runs code once
   - [ ] Makes a singleton
   > Like an include guard.
2. How do you call `format` from namespace `report`?
   - [x] `report::format(...)`
   - [ ] `report.format(...)`
   - [ ] `format@report`
   > :: is the scope operator.
3. What is special about names in an anonymous namespace?
   - [x] They are visible only in that source file
   - [ ] They are global
   - [ ] They are constants
   > Internal linkage.
<!-- /quiz -->

<!-- task -->
## Temperature namespace

Put functions `c_to_f`, `f_to_c` and `c_to_k` (all `double -> double`) in a namespace `temp`, with a helper `round1` in an anonymous namespace used by all three to round to one decimal. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.

```cpp starter
#include <cmath>
#include <format>
#include <iostream>
#include <string>

// your code here

int main() {
    double value;
    std::string conv;
    while (std::cin >> value >> conv) {
        std::cout << value << ' ' << conv << '\n';
    }
}
```

```cpp solution
#include <cmath>
#include <format>
#include <iostream>
#include <string>

namespace {
double round1(double x) {
    return std::round(x * 10.0) / 10.0;
}
} // namespace

namespace temp {
double c_to_f(double c) {
    return round1(c * 9.0 / 5.0 + 32.0);
}
double f_to_c(double f) {
    return round1((f - 32.0) * 5.0 / 9.0);
}
double c_to_k(double c) {
    return round1(c + 273.15);
}
} // namespace temp

int main() {
    double value;
    std::string conv;
    while (std::cin >> value >> conv) {
        if (conv == "C>F") {
            std::cout << std::format("{:.1f}\n", temp::c_to_f(value));
        } else if (conv == "F>C") {
            std::cout << std::format("{:.1f}\n", temp::f_to_c(value));
        } else if (conv == "C>K") {
            std::cout << std::format("{:.1f}\n", temp::c_to_k(value));
        } else {
            std::cout << "unsupported\n";
        }
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** In a real project `temp`'s functions would be declared in `temp.hpp` and defined in `temp.cpp`, while `round1` stays in an anonymous namespace inside `temp.cpp`: private to that file and unable to clash with another `round1`. Callers write `temp::c_to_f`, so the namespace documents where the function comes from.

**Practice.** `std::round` from `<cmath>`, after multiplying by 10, keeps one decimal.
<!-- /task -->

<!-- task -->
## Inventory class

In a namespace `store`, write a class `Inventory` with a private `std::map<std::string, int>` and public methods `add(item, qty)`, `take(item, qty) -> bool` (false and no change if not enough) and `report() const -> std::string` (`item:qty` pairs joined by spaces, sorted, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.

```cpp starter
#include <iostream>
#include <map>
#include <string>

namespace store {
class Inventory {
  public:
    // your code here

  private:
    std::map<std::string, int> items_;
};
} // namespace store

int main() {
    std::string cmd, item;
    int qty;
    while (std::cin >> cmd >> item >> qty) {
    }
    std::cout << "empty\n";
}
```

```cpp solution
#include <iostream>
#include <map>
#include <string>

namespace store {
class Inventory {
  public:
    void add(const std::string &item, int qty) {
        items_[item] += qty;
    }

    bool take(const std::string &item, int qty) {
        auto it = items_.find(item);
        if (it == items_.end() || it->second < qty) {
            return false;
        }
        it->second -= qty;
        if (it->second == 0) {
            items_.erase(it);
        }
        return true;
    }

    std::string report() const {
        std::string out;
        for (const auto &[name, qty] : items_) {
            out += (out.empty() ? "" : " ") + name + ":" + std::to_string(qty);
        }
        return out.empty() ? "empty" : out;
    }

  private:
    std::map<std::string, int> items_;
};
} // namespace store

int main() {
    store::Inventory inv;
    std::string cmd, item;
    int qty;
    while (std::cin >> cmd >> item >> qty) {
        if (cmd == "add") {
            inv.add(item, qty);
        } else if (!inv.take(item, qty)) {
            std::cout << "no\n";
        }
    }
    std::cout << inv.report() << '\n';
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Theory.** The private map can only change through `add` and `take`, so stock can never go negative. `take` uses `find` rather than `[]`, which would insert a missing item by accident. `std::map` keeps items sorted, so the report needs no extra sort; `report` is `const` because it only reads.

**Practice.** `erase(it)` removes the entry the iterator points to without a second lookup.
<!-- /task -->
