---
title: Maps, dictionaries and sets
level: intermediate
minutes: 25
summary: std::map and std::unordered_map, operator[] versus find and contains, counting and grouping, iterating in order, std::set and std::unordered_set, and custom keys.
---

## map and unordered_map

`std::map<K, V>` keeps its keys **sorted** (a balanced tree, O(log n) lookups); `std::unordered_map<K, V>` is a **hash table** with no order and average O(1) lookups. Both offer `m[key]`, `insert`, `erase`, `find`, `contains` (C++20) and `size`. Careful: `m[key]` **inserts** a default value when the key is missing, so use `contains` or `find` just to look.

<!-- diagram: hash-buckets -->

```cpp run
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>

int main() {
    std::map<std::string, int> stock = {{"rice", 25}, {"salt", 4}};
    stock["coffee"] = 7;
    stock["salt"] -= 1;
    std::cout << std::boolalpha << stock.contains("tea") << ' ' << stock.size() << '\n';
    int tea = stock["tea"]; // inserts tea = 0!
    std::cout << tea << ' ' << stock.size() << '\n';
    if (auto it = stock.find("rice"); it != stock.end()) {
        std::cout << it->first << " has " << it->second << '\n';
    }
    stock.erase("tea");
    for (const auto &[item, qty] : stock) { // sorted by key
        std::cout << item << '=' << qty << ' ';
    }
    std::cout << '\n';

    std::unordered_map<std::string, int> prices = {{"tea", 5000}, {"cake", 18000}};
    std::cout << prices.at("cake") << ' ' << prices.count("milk") << '\n';
}
```
```output
false 3
0 4
rice has 25
coffee=7 rice=25 salt=3 
18000 0
```

`find` returns an iterator to the entry (`it->first` is the key, `it->second` the value) or `end()` when missing. `at` throws (here: stops) for a missing key instead of inserting.

## Counting and grouping

Because `m[key]` creates a zero (or empty) value on first use, counting is `++counts[word]` and grouping is `groups[key].push_back(item)`. To show the top entries, copy the pairs into a vector and sort it.

```cpp run
#include <algorithm>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string text = "the cat and the hat and the bat";
    std::map<std::string, int> counts;
    std::map<char, std::vector<std::string>> by_letter;
    std::istringstream words(text);
    std::string w;
    while (words >> w) {
        ++counts[w];
        by_letter[w[0]].push_back(w);
    }
    for (const auto &[word, n] : counts) {
        std::cout << word << ':' << n << ' ';
    }
    std::cout << '\n';
    for (const auto &[letter, list] : by_letter) {
        std::cout << letter << '=' << list.size() << ' ';
    }
    std::cout << '\n';

    std::vector<std::pair<std::string, int>> top(counts.begin(), counts.end());
    std::ranges::stable_sort(top, [](const auto &a, const auto &b) { return a.second > b.second; });
    std::cout << top[0].first << ' ' << top[1].first << '\n';
}
```
```output
and:2 bat:1 cat:1 hat:1 the:3 
a=2 b=1 c=1 h=1 t=3 
the and
```

`stable_sort` keeps the map's alphabetical order among equal counts, so ties come out sorted by word.

## Sets and custom keys

`std::set<T>` and `std::unordered_set<T>` store unique values; `insert` returns a pair whose `.second` is `false` if the value was already there. `<algorithm>` provides `std::set_intersection`, `std::set_union` and `std::set_difference` for sorted ranges. A `std::map` key needs `<` (C++20 can generate it with `operator<=>`); an `unordered_map` key needs `==` and a hash function.

```cpp run
#include <algorithm>
#include <iostream>
#include <iterator>
#include <map>
#include <set>
#include <string>
#include <vector>

struct Cell {
    int row, col;
    auto operator<=>(const Cell &) const = default; // gives <, ==, …
};

void show(const std::vector<std::string> &v) {
    for (const auto &s : v) {
        std::cout << s << ' ';
    }
    std::cout << "| ";
}

int main() {
    std::set<std::string> morning = {"Ana", "Budi", "Cici"};
    std::set<std::string> evening = {"Cici", "Dedi"};
    std::cout << std::boolalpha << morning.insert("Ana").second << ' ' << morning.contains("Budi")
              << '\n';

    std::vector<std::string> both, all, only_morning;
    std::ranges::set_intersection(morning, evening, std::back_inserter(both));
    std::ranges::set_union(morning, evening, std::back_inserter(all));
    std::ranges::set_difference(morning, evening, std::back_inserter(only_morning));
    show(both);
    show(all);
    show(only_morning);
    std::cout << '\n';

    std::map<Cell, char> board;
    board[{0, 0}] = 'X';
    board[{1, 1}] = 'O';
    std::cout << board[{1, 1}] << ' ' << board.contains({2, 2}) << ' ' << board.size() << '\n';
}
```
```output
false true
Cici | Ana Budi Cici Dedi | Ana Budi | 
O false 2
```

<!-- quiz -->
1. Which map keeps its keys sorted?
   - [x] `std::map`
   - [ ] `std::unordered_map`
   - [ ] Both
   > unordered_map is a hash table.
2. What does `m["x"]` do when "x" is missing?
   - [ ] Returns an error
   - [x] Inserts "x" with a default value
   - [ ] Nothing
   > Use contains or find to only look.
3. What does `set.insert(x).second` tell you?
   - [x] Whether x was newly inserted
   - [ ] The size
   - [ ] x itself
   > false means it was already there.
4. What does a struct need to be a `std::map` key?
   - [x] A `<` comparison, for example from `operator<=>`
   - [ ] A hash
   - [ ] Nothing
   > unordered_map needs == and a hash instead.
<!-- /quiz -->
