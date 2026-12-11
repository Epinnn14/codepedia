---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. What does `++counts[word]` do for a new word?
   - [x] Inserts it with 0, then increments to 1
   - [ ] Fails
   - [ ] Nothing
   > operator[] creates missing entries.
2. Which container gives sorted unique values?
   - [x] `std::set`
   - [ ] `std::unordered_set`
   - [ ] `std::vector`
   > unordered_set has no order.
3. How do you check for a key without inserting it?
   - [x] `m.contains(k)` or `m.find(k) != m.end()`
   - [ ] `m[k]`
   - [ ] `m.at(k)` always
   > at stops the program here if the key is missing.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>`, ties broken alphabetically. Print fewer if there are fewer distinct words.

```cpp starter
#include <algorithm>
#include <cctype>
#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::map<std::string, int> counts;
    // your code here
    std::cout << counts.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <cctype>
#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::map<std::string, int> counts;
    std::string word;
    char c;
    while (std::cin.get(c)) {
        auto u = static_cast<unsigned char>(c);
        if (std::isalpha(u)) {
            word += static_cast<char>(std::tolower(u));
        } else if (!word.empty()) {
            ++counts[word];
            word.clear();
        }
    }
    if (!word.empty()) {
        ++counts[word];
    }
    std::vector<std::pair<std::string, int>> top(counts.begin(), counts.end());
    std::ranges::stable_sort(top, [](const auto &a, const auto &b) { return a.second > b.second; });
    for (std::size_t i = 0; i < top.size() && i < 3; ++i) {
        std::cout << top[i].first << ' ' << top[i].second << '\n';
    }
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Theory.** `std::cin.get(c)` reads every character, including spaces and punctuation, so letters can be collected into words by hand. `std::map` keeps words alphabetical; copying the pairs into a vector and `stable_sort`-ing by count keeps that alphabetical order among ties.

**Practice.** Count the last word if the text does not end with a separator.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use `std::set` and the set algorithms.

```cpp starter
#include <algorithm>
#include <iostream>
#include <iterator>
#include <set>
#include <sstream>
#include <string>
#include <vector>

std::set<std::string> read_set() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::set<std::string> s;
    for (std::string w; in >> w;) {
        s.insert(w);
    }
    return s;
}

int main() {
    auto a = read_set();
    auto b = read_set();
    // your code here
    std::cout << a.size() << ' ' << b.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <iterator>
#include <set>
#include <sstream>
#include <string>
#include <vector>

std::set<std::string> read_set() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::set<std::string> s;
    for (std::string w; in >> w;) {
        s.insert(w);
    }
    return s;
}

void show(const std::string &label, const std::vector<std::string> &names) {
    std::cout << label << ": ";
    if (names.empty()) {
        std::cout << '-';
    }
    for (std::size_t i = 0; i < names.size(); ++i) {
        std::cout << (i ? ", " : "") << names[i];
    }
    std::cout << '\n';
}

int main() {
    auto a = read_set();
    auto b = read_set();
    std::vector<std::string> both, only_a, only_b;
    std::ranges::set_intersection(a, b, std::back_inserter(both));
    std::ranges::set_difference(a, b, std::back_inserter(only_a));
    std::ranges::set_difference(b, a, std::back_inserter(only_b));
    show("both", both);
    show("only A", only_a);
    show("only B", only_b);
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Theory.** A `std::set` drops repeats and keeps names sorted, which is exactly what the set algorithms need: they walk two sorted ranges once. `std::back_inserter` appends each result to a vector.

**Practice.** One `show` helper formats all three lines, including the empty case.
<!-- /task -->
