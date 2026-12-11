---
title: Exam: Functions
---

<!-- quiz -->
1. How should a function receive a large vector it only reads?
   - [x] `const std::vector<int>&`
   - [ ] `std::vector<int>`
   - [ ] `std::vector<int>&`
   > No copy and no changes.
2. What lets two functions share a name?
   - [x] Different parameter types (overloading)
   - [ ] Different return types only
   - [ ] Nothing
   > The return type alone is not enough.
3. What is a clean way to return min and max together?
   - [x] Return a struct or pair and use structured bindings
   - [ ] Two return statements
   - [ ] Global variables
   > auto [lo, hi] = f();
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `bool is_prime(std::int64_t n)` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.

```cpp starter
#include <cstdint>
#include <iostream>

bool is_prime(std::int64_t n) {
    // your code here
    return n == 2;
}

int main() {
    std::int64_t n;
    while (std::cin >> n) {
        std::cout << n << ' ' << is_prime(n) << '\n';
    }
}
```

```cpp solution
#include <cstdint>
#include <iostream>

bool is_prime(std::int64_t n) {
    if (n < 2) {
        return false;
    }
    for (std::int64_t d = 2; d * d <= n; ++d) {
        if (n % d == 0) {
            return false;
        }
    }
    return true;
}

int main() {
    std::int64_t n;
    int count = 0;
    while (std::cin >> n) {
        bool prime = is_prime(n);
        count += prime;
        std::cout << n << (prime ? " prime" : " not prime") << '\n';
    }
    std::cout << "primes: " << count << '\n';
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Theory.** A divisor above √n pairs with one below √n, so testing while `d * d <= n` is enough: about 31 623 tries for 1 000 000 007. Returning `false` as soon as a divisor is found keeps the function short.

**Practice.** Handle 0 and 1 first; `count += prime` adds 1 or 0 because `bool` converts to an integer.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `std::optional<Stats> stats(const std::vector<int>& v)` where `Stats` holds `min`, `max` and `mean`, returning `std::nullopt` for an empty vector. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.

```cpp starter
#include <format>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Stats {
    int min, max;
    double mean;
};

std::optional<Stats> stats(const std::vector<int> &v) {
    // your code here
    return std::nullopt;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << line << '\n';
    }
}
```

```cpp solution
#include <algorithm>
#include <format>
#include <iostream>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Stats {
    int min, max;
    double mean;
};

std::optional<Stats> stats(const std::vector<int> &v) {
    if (v.empty()) {
        return std::nullopt;
    }
    auto [lo, hi] = std::ranges::minmax_element(v);
    double mean = std::accumulate(v.begin(), v.end(), 0L) / static_cast<double>(v.size());
    return Stats{*lo, *hi, mean};
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        std::vector<int> values;
        for (int x; in >> x;) {
            values.push_back(x);
        }
        if (auto s = stats(values)) {
            std::cout << std::format("min={} max={} mean={:.1f}\n", s->min, s->max, s->mean);
        } else {
            std::cout << "empty\n";
        }
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Theory.** Returning a struct inside `std::optional` gives three results and an explicit "no result" without output parameters. `std::ranges::minmax_element` finds both ends in one pass and returns iterators, unpacked with structured bindings. `std::accumulate` with `0L` sums into a `long`.

**Practice.** `for (int x; in >> x;)` reads numbers from the line until none are left.
<!-- /task -->
