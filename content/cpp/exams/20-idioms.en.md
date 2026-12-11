---
title: Exam: Idioms and style
---

<!-- quiz -->
1. Which parameter type is best for read-only text?
   - [x] `std::string_view`
   - [ ] `std::string`
   - [ ] `char*`
   > No copy, accepts literals and strings.
2. What is the rule of zero?
   - [x] Let members manage resources so you write no destructor or copy functions
   - [ ] Start counting at zero
   - [ ] Initialise to zero
   > Containers and smart pointers already do it right.
3. Why prefer an algorithm such as `std::ranges::count_if` over a hand-written loop?
   - [x] It names the intent and avoids index mistakes
   - [ ] Loops are forbidden
   - [ ] It is always faster
   > Readers see what, not how.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but is written like C (raw array, index loops, a magic sentinel for the maximum). Rewrite `std::string summary(std::span<const long> nums)` idiomatically: algorithms, `std::optional` or `max_element` instead of a sentinel, and `std::format`. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are clean integers, and print the summary.

```cpp starter
#include <cstdlib>
#include <iostream>
#include <span>
#include <string>
#include <vector>

std::string summary(std::span<const long> nums) {
    long sum = 0, max = -999999999;
    int evens = 0;
    for (std::size_t i = 0; i < nums.size(); i++) {
        sum = sum + nums[i];
        if (nums[i] > max)
            max = nums[i];
        if (nums[i] % 2 == 0)
            evens = evens + 1;
    }
    // your code here
    return "count=" + std::to_string(nums.size()) + " sum=" + std::to_string(sum) +
           " max=" + (nums.size() == 0 ? std::string("-") : std::to_string(max)) +
           " evens=" + std::to_string(evens);
}

int main() {
    std::vector<long> nums;
    std::string line;
    while (std::getline(std::cin, line)) {
        char *end;
        long v = std::strtol(line.c_str(), &end, 10);
        if (end != line.c_str() && *end == '\0')
            nums.push_back(v);
    }
    std::cout << summary(nums) << '\n';
}
```

```cpp solution
#include <algorithm>
#include <charconv>
#include <format>
#include <iostream>
#include <numeric>
#include <optional>
#include <span>
#include <string>
#include <string_view>
#include <vector>

std::optional<long> parse_long(std::string_view text) {
    long value = 0;
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (error != std::errc() || end != text.data() + text.size()) {
        return std::nullopt;
    }
    return value;
}

std::string summary(std::span<const long> nums) {
    const long sum = std::accumulate(nums.begin(), nums.end(), 0L);
    const auto evens = std::ranges::count_if(nums, [](long n) { return n % 2 == 0; });
    const auto max = std::ranges::max_element(nums);
    const std::string max_text = max == nums.end() ? "-" : std::to_string(*max);
    return std::format("count={} sum={} max={} evens={}", nums.size(), sum, max_text, evens);
}

int main() {
    std::vector<long> nums;
    for (std::string line; std::getline(std::cin, line);) {
        if (auto v = parse_long(line)) {
            nums.push_back(*v);
        }
    }
    std::cout << summary(nums) << '\n';
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Theory.** The starter's `-999999999` sentinel breaks for inputs below it, like -2 000 000 000; `std::ranges::max_element` returns `end()` for an empty range instead, so no magic number is needed. Each statistic is one named algorithm, `std::span<const long>` accepts the vector without copying, and parsing lives in a small `parse_long` that returns `std::optional`.

**Practice.** `-4 % 2` is 0 in C++, so negative even numbers count.
<!-- /task -->

<!-- task -->
## Orders with defaults

Define `struct Order { std::string item = "unknown"; int qty = 1; bool express = false; std::optional<std::string> note; };`. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); missing keys keep the defaults, unknown keys and bad numbers are ignored. Print `<qty>x <item>`, followed by ` (express)` when express is `true`, then ` - <note>` when a note is present.

```cpp starter
#include <charconv>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

struct Order {
    std::string item = "unknown";
    int qty = 1;
    bool express = false;
    std::optional<std::string> note;
};

int main() {
    for (std::string line; std::getline(std::cin, line);) {
        Order o;
        // your code here
        std::cout << o.qty << "x " << o.item << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

struct Order {
    std::string item = "unknown";
    int qty = 1;
    bool express = false;
    std::optional<std::string> note;
};

void apply(Order &o, const std::string &key, const std::string &value) {
    if (key == "item") {
        o.item = value;
    } else if (key == "qty") {
        int q = 0;
        auto [end, error] = std::from_chars(value.data(), value.data() + value.size(), q);
        if (error == std::errc() && end == value.data() + value.size()) {
            o.qty = q;
        }
    } else if (key == "express") {
        o.express = value == "true";
    } else if (key == "note") {
        o.note = value;
    }
}

int main() {
    for (std::string line; std::getline(std::cin, line);) {
        Order o;
        std::istringstream pairs(line);
        for (std::string pair; pairs >> pair;) {
            if (auto eq = pair.find('='); eq != std::string::npos) {
                apply(o, pair.substr(0, eq), pair.substr(eq + 1));
            }
        }
        std::cout << o.qty << "x " << o.item << (o.express ? " (express)" : "");
        if (o.note) {
            std::cout << " - " << *o.note;
        }
        std::cout << '\n';
    }
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Theory.** Default member initialisers put sensible starting values in the type itself, so `Order o;` is always complete and parsing only overrides what the line mentions. `std::optional<std::string>` makes "no note" explicit instead of overloading an empty string. Declaring `line` and `pair` inside their `for` statements keeps each variable's scope as small as possible.

**Practice.** An `if` with an initialiser keeps `eq` local to the one test that uses it.
<!-- /task -->
