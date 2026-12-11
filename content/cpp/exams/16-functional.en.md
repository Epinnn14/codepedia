---
title: Exam: Functional programming
---

<!-- quiz -->
1. What does `[=]` capture?
   - [x] Every used outside variable, by copy
   - [ ] Nothing
   - [ ] Everything by reference
   > [&] captures by reference.
2. What can `std::function<int(int)>` hold?
   - [x] Any callable taking an int and returning an int
   - [ ] Only lambdas
   - [ ] Only function pointers
   > Lambdas, functions and function objects.
3. Do views like `std::views::filter` create a new container?
   - [x] No, they compute lazily while you iterate
   - [ ] Yes, a vector
   - [ ] Yes, a list
   > Collect into a vector if you need to keep the results.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status`. Using algorithms or ranges (no hand-written index loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <numeric>
#include <ranges>
#include <set>
#include <string>
#include <vector>

struct Order {
    std::string customer;
    long amount;
    std::string status;
};

int main() {
    std::vector<Order> orders;
    Order o;
    while (std::cin >> o.customer >> o.amount >> o.status) {
        orders.push_back(o);
    }
    // your code here
    std::cout << orders.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <numeric>
#include <ranges>
#include <set>
#include <string>
#include <vector>

struct Order {
    std::string customer;
    long amount;
    std::string status;
};

int main() {
    std::vector<Order> orders;
    Order o;
    while (std::cin >> o.customer >> o.amount >> o.status) {
        orders.push_back(o);
    }
    auto is_paid = [](const Order &x) { return x.status == "paid"; };
    std::vector<Order> paid;
    std::ranges::copy_if(orders, std::back_inserter(paid), is_paid);

    long total = std::accumulate(paid.begin(), paid.end(), 0L,
                                 [](long s, const Order &x) { return s + x.amount; });
    auto cancelled =
        std::ranges::count_if(orders, [](const Order &x) { return x.status == "cancelled"; });
    std::cout << "paid total " << total << '\n' << "cancelled " << cancelled << '\n';

    auto best = std::ranges::max_element(
        paid, [](const Order &a, const Order &b) { return a.amount < b.amount; });
    if (best != paid.end()) {
        std::cout << "largest " << best->customer << ' ' << best->amount << '\n';
    } else {
        std::cout << "largest none\n";
    }

    auto names_view = paid | std::views::transform(&Order::customer);
    std::set<std::string> names(names_view.begin(), names_view.end());
    std::string joined;
    for (const auto &n : names) {
        joined += (joined.empty() ? "" : ",") + n;
    }
    std::cout << "customers " << (joined.empty() ? "none" : joined) << '\n';
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** Each answer is one named algorithm: `copy_if` filters, `accumulate` folds, `count_if` counts, `max_element` finds the largest and returns the **first** maximum on ties. `std::views::transform(&Order::customer)` projects each order to its name lazily, and a `std::set` makes the names unique and sorted.

**Practice.** A member pointer like `&Order::customer` works as a projection in ranges.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a `std::vector<std::pair<std::string, std::function<long(long)>>>` from the valid steps (lambdas capturing N), then apply them in order, printing `<step> -> <value>` after each, and finally `result <value>`. Unknown or malformed steps print `skip <step>` and are left out.

```cpp starter
#include <functional>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

int main() {
    long x;
    std::cin >> x >> std::ws;
    std::string line;
    std::getline(std::cin, line);
    std::vector<std::pair<std::string, std::function<long(long)>>> steps;
    // your code here
    std::cout << "result " << x << '\n';
}
```

```cpp solution
#include <charconv>
#include <functional>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

std::optional<std::function<long(long)>> make_step(const std::string &word) {
    if (word == "neg") {
        return [](long v) { return -v; };
    }
    if (word == "sq") {
        return [](long v) { return v * v; };
    }
    auto colon = word.find(':');
    if (colon == std::string::npos) {
        return std::nullopt;
    }
    std::string name = word.substr(0, colon), arg = word.substr(colon + 1);
    long n = 0;
    auto [end, error] = std::from_chars(arg.data(), arg.data() + arg.size(), n);
    if (arg.empty() || error != std::errc() || end != arg.data() + arg.size()) {
        return std::nullopt;
    }
    if (name == "add") {
        return [n](long v) { return v + n; };
    }
    if (name == "mul") {
        return [n](long v) { return v * n; };
    }
    return std::nullopt;
}

int main() {
    long x;
    std::cin >> x >> std::ws;
    std::string line;
    std::getline(std::cin, line);
    std::vector<std::pair<std::string, std::function<long(long)>>> steps;
    std::istringstream words(line);
    for (std::string w; words >> w;) {
        if (auto f = make_step(w)) {
            steps.emplace_back(w, *f);
        } else {
            std::cout << "skip " << w << '\n';
        }
    }
    for (const auto &[name, f] : steps) {
        x = f(x);
        std::cout << name << " -> " << x << '\n';
    }
    std::cout << "result " << x << '\n';
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** Every lambda has its own type, so `std::function<long(long)>` is what lets different lambdas sit in one vector. `[n](long v) { return v + n; }` copies `n` into the lambda, so it stays valid after `make_step` returns. `std::optional` reports malformed steps without exceptions.

**Practice.** `std::cin >> x >> std::ws` skips the newline so the following `std::getline` reads the step line (or nothing).
<!-- /task -->
