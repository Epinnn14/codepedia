---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. What happens to local objects when an exception propagates out of a function?
   - [x] Their destructors run
   - [ ] They leak
   - [ ] Nothing
   > Stack unwinding.
2. Which return type says "a value or nothing"?
   - [x] `std::optional<T>`
   - [ ] `std::vector<T>`
   - [ ] `void`
   > Use value_or for a fallback.
3. What does `std::get_if<int>(&v)` return when the variant holds something else?
   - [x] `nullptr`
   - [ ] 0
   - [ ] It stops the program
   > std::get would fail instead.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Write `std::variant<Entry, ConfigError> parse_line(std::string_view line)` where `Entry` holds a key and a value from 0 to 65535 and `ConfigError` is an `enum class` with `MissingEquals`, `EmptyKey` and `BadNumber`, printed as `missing '='`, `empty key` and `bad number`. Trim spaces around key and value. Print `<key> = <value>` or `line <n>: <error>`.

```cpp starter
#include <charconv>
#include <iostream>
#include <string>
#include <string_view>
#include <variant>

struct Entry {
    std::string key;
    int value;
};

enum class ConfigError { MissingEquals, EmptyKey, BadNumber };

std::variant<Entry, ConfigError> parse_line(std::string_view line) {
    // your code here
    return ConfigError::MissingEquals;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << parse_line(line).index() << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <string>
#include <string_view>
#include <variant>

struct Entry {
    std::string key;
    int value;
};

enum class ConfigError { MissingEquals, EmptyKey, BadNumber };

std::string_view message(ConfigError e) {
    switch (e) {
        case ConfigError::MissingEquals: return "missing '='";
        case ConfigError::EmptyKey: return "empty key";
        case ConfigError::BadNumber: return "bad number";
    }
    return "unknown";
}

std::string_view trim(std::string_view s) {
    while (!s.empty() && s.front() == ' ') {
        s.remove_prefix(1);
    }
    while (!s.empty() && s.back() == ' ') {
        s.remove_suffix(1);
    }
    return s;
}

std::variant<Entry, ConfigError> parse_line(std::string_view line) {
    auto eq = line.find('=');
    if (eq == std::string_view::npos) {
        return ConfigError::MissingEquals;
    }
    auto key = trim(line.substr(0, eq));
    auto text = trim(line.substr(eq + 1));
    if (key.empty()) {
        return ConfigError::EmptyKey;
    }
    int value = 0;
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (text.empty() || error != std::errc() || end != text.data() + text.size() || value < 0 ||
        value > 65535) {
        return ConfigError::BadNumber;
    }
    return Entry{std::string(key), value};
}

int main() {
    std::string line;
    int n = 0;
    while (std::getline(std::cin, line)) {
        ++n;
        auto result = parse_line(line);
        if (auto entry = std::get_if<Entry>(&result)) {
            std::cout << entry->key << " = " << entry->value << '\n';
        } else {
            std::cout << "line " << n << ": " << message(std::get<ConfigError>(result)) << '\n';
        }
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Theory.** Without exceptions, a `std::variant<Entry, ConfigError>` returns either the result or the reason it failed, and the caller must look at which one it got. `std::string_view` trims and slices without copying; only the final key is copied into a `std::string`. `from_chars` rejects anything that is not a clean number, and the range check rejects 70000 and -1.

**Practice.** Keep messages in one function over the `enum class`, so adding an error kind makes the compiler point there.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with integer division. Write `std::optional<long> chain(const std::vector<long>& nums)` returning `std::nullopt` if any divisor is zero. Print the result, `undefined` for a zero divisor, or `invalid` when a word on the line is not a number.

```cpp starter
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

std::optional<long> chain(const std::vector<long> &nums) {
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
#include <charconv>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

std::optional<long> chain(const std::vector<long> &nums) {
    if (nums.empty()) {
        return std::nullopt;
    }
    long acc = nums[0];
    for (std::size_t i = 1; i < nums.size(); ++i) {
        if (nums[i] == 0) {
            return std::nullopt;
        }
        acc /= nums[i];
    }
    return acc;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream words(line);
        std::vector<long> nums;
        bool valid = true;
        for (std::string w; words >> w;) {
            long v = 0;
            auto [end, error] = std::from_chars(w.data(), w.data() + w.size(), v);
            if (error != std::errc() || end != w.data() + w.size()) {
                valid = false;
                break;
            }
            nums.push_back(v);
        }
        if (!valid) {
            std::cout << "invalid\n";
        } else if (auto r = chain(nums)) {
            std::cout << *r << '\n';
        } else {
            std::cout << "undefined\n";
        }
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** Division by zero is undefined behaviour, so the function checks every divisor before dividing and reports failure through `std::optional`. Parsing each word with `from_chars` separates "not a number" from "cannot divide". Integer division truncates toward zero, so -9 / 2 is -4.

**Practice.** `if (auto r = chain(nums))` tests and binds in one step.
<!-- /task -->
