---
title: Functional programming
level: advanced
minutes: 30
summary: Lambdas and their captures, std::function, algorithms such as transform, copy_if and accumulate, C++20 ranges and views, lazy pipelines, and returning functions.
---

## Lambdas

A lambda `[capture](params) { body }` is an unnamed function object. The **capture list** says which outside variables it may use: `[x]` copies `x`, `[&x]` refers to it, `[=]` and `[&]` capture everything used by copy or by reference. A lambda that changes its own copies needs `mutable`. Be careful with `[&]` when the lambda outlives the variables it refers to. `std::function<R(Args…)>` can store any callable with that signature, at a small run-time cost.

```cpp run
#include <functional>
#include <iostream>
#include <string>
#include <vector>

std::function<int(int)> make_adder(int n) {
    return [n](int x) { return x + n; }; // n is copied into the lambda
}

int apply_twice(const std::function<int(int)> &f, int x) {
    return f(f(x));
}

int main() {
    int tax = 11;
    auto with_tax = [tax](int price) { return price + price * tax / 100; };
    std::cout << with_tax(10000) << ' ' << apply_twice([](int x) { return x * 3; }, 2) << '\n';

    auto add5 = make_adder(5);
    std::cout << apply_twice(add5, 1) << '\n';

    int calls = 0;
    auto counted = [&calls](int x) {
        ++calls;
        return x * x;
    }; // refers to calls
    counted(3);
    counted(4);
    std::cout << "calls " << calls << '\n';

    auto next_id = [id = 0]() mutable { return ++id; }; // its own counter
    std::cout << next_id() << next_id() << next_id() << '\n';

    std::vector<std::function<std::string(const std::string &)>> steps = {
        [](const std::string &s) { return s + "!"; },
        [](const std::string &s) { return "<" + s + ">"; },
    };
    std::string text = "hi";
    for (const auto &step : steps) {
        text = step(text);
    }
    std::cout << text << '\n';
}
```
```output
11100 18
11
calls 2
123
<hi!>
```

`[id = 0]` is an **init capture**: it creates a new variable owned by the lambda, and `mutable` lets the lambda change it between calls.

## Algorithms

`<algorithm>` and `<numeric>` replace many hand-written loops: `std::transform` maps, `std::copy_if` filters, `std::accumulate` folds, `std::count_if`, `std::any_of` and `std::all_of` test. Each one names its intent, so the reader does not have to decode a loop.

```cpp run
#include <algorithm>
#include <iostream>
#include <iterator>
#include <numeric>
#include <vector>

int main() {
    std::vector<int> prices = {12000, 5000, 18000, 7500, 30000};
    std::vector<int> cheap;
    std::copy_if(prices.begin(), prices.end(), std::back_inserter(cheap),
                 [](int p) { return p < 15000; });
    std::vector<int> doubled(prices.size());
    std::transform(prices.begin(), prices.end(), doubled.begin(), [](int p) { return p * 2; });
    long total = std::accumulate(prices.begin(), prices.end(), 0L);
    long product = std::accumulate(prices.begin(), prices.begin() + 2, 1L,
                                   [](long acc, int p) { return acc * p; });

    for (int p : cheap) {
        std::cout << p << ' ';
    }
    std::cout << "| " << doubled[0] << " | " << total << " | " << product << '\n';
    std::cout << std::boolalpha
              << std::any_of(prices.begin(), prices.end(), [](int p) { return p > 25000; }) << ' '
              << std::all_of(prices.begin(), prices.end(), [](int p) { return p > 0; }) << '\n';
}
```
```output
12000 5000 7500 | 24000 | 72500 | 60000000
true true
```

## Ranges and views

C++20 **ranges** let algorithms take a whole container (`std::ranges::sort(v)`), and **views** build lazy pipelines with `|`: `v | std::views::filter(pred) | std::views::transform(f) | std::views::take(3)`. Nothing is computed until you loop over the result, and no intermediate vectors are created. `std::views::iota(1)` is an endless sequence 1, 2, 3, …, safe to use as long as something like `take` limits it.

<!-- diagram: pipeline -->

```cpp run
#include <iostream>
#include <map>
#include <ranges>
#include <string>
#include <vector>

int main() {
    std::vector<int> nums = {1, 2, 3, 4, 5, 6, 7, 8};
    auto even_squares = nums | std::views::filter([](int n) { return n % 2 == 0; }) |
                        std::views::transform([](int n) { return n * n; });
    for (int x : even_squares) {
        std::cout << x << ' ';
    }
    std::cout << '\n';

    for (int x : std::views::iota(1) | std::views::filter([](int n) { return n % 7 == 0; }) |
                     std::views::take(3)) {
        std::cout << x << ' ';
    }
    for (int x : nums | std::views::reverse | std::views::take(2)) {
        std::cout << x << ' ';
    }
    std::cout << '\n';

    std::map<std::string, int> stock = {{"rice", 25}, {"salt", 0}, {"tea", 4}};
    for (const auto &name : stock | std::views::filter([](const auto &kv) {
                                return kv.second > 0;
                            }) | std::views::keys) {
        std::cout << name << ' ';
    }
    std::cout << '\n';
}
```
```output
4 16 36 64 
7 14 21 8 7 
rice tea 
```

`std::views::keys` picks the first element of each pair, so the last pipeline lists the items that are in stock without building any new container.

<!-- quiz -->
1. What does `[&calls]` in a lambda mean?
   - [x] The lambda refers to the outside variable calls
   - [ ] It copies calls
   - [ ] calls is a parameter
   > [calls] would copy it.
2. Why does `[id = 0]() mutable { return ++id; }` need mutable?
   - [x] Captured copies are const unless the lambda is mutable
   - [ ] id is global
   - [ ] It does not
   > mutable allows changing its own copies.
3. When is `nums | std::views::filter(f)` evaluated?
   - [ ] Immediately into a new vector
   - [x] Lazily, when you iterate over it
   - [ ] Never
   > Views compute on demand.
4. Which algorithm folds a range into one value?
   - [x] `std::accumulate`
   - [ ] `std::copy_if`
   - [ ] `std::sort`
   > From <numeric>.
<!-- /quiz -->
