---
title: Lists, arrays and tuples
level: intermediate
minutes: 30
summary: std::vector and std::array, adding and removing, at versus [], sorting with std::sort and lambdas, common algorithms, 2D vectors, and std::pair, std::tuple and structured bindings.
---

## std::vector

`std::vector<T>` is the default container: a growable array that manages its own memory. `push_back` (or `emplace_back`) appends, `pop_back` removes the last element, `insert` and `erase` work at any position (moving later elements), `size()` counts, and `front()`/`back()` read the ends. `std::array<T, N>` is the fixed-size version with no heap allocation.

<!-- diagram: list-index -->

```cpp run
#include <array>
#include <iostream>
#include <string>
#include <vector>

void print(const std::vector<std::string> &v) {
    for (const auto &s : v) {
        std::cout << s << ' ';
    }
    std::cout << "(" << v.size() << ")\n";
}

int main() {
    std::vector<std::string> queue = {"Ana", "Budi", "Cici"};
    queue.push_back("Dedi");
    queue.insert(queue.begin(), "Eka");
    queue.erase(queue.begin() + 2); // removes "Budi"
    print(queue);
    queue.pop_back();
    std::cout << queue.front() << ' ' << queue.back() << ' ' << queue[1] << '\n';

    std::array<int, 7> week{}; // seven zeros
    week[2] = 5;
    std::cout << week.size() << ' ' << week[2] << '\n';

    std::vector<std::vector<int>> grid(3, std::vector<int>(4, 0));
    grid[1][2] = 7;
    for (const auto &row : grid) {
        for (int x : row) {
            std::cout << x;
        }
        std::cout << '\n';
    }
}
```
```output
Eka Ana Cici Dedi (4)
Eka Cici Ana
7 5
0000
0070
0000
```

`queue.begin() + 2` is an **iterator** pointing at index 2; containers and algorithms meet through iterators. `std::vector<int>(4, 0)` makes four zeros, and the outer constructor copies that row three times.

## Algorithms and lambdas

`<algorithm>` has ready-made loops: `std::sort`, `std::find`, `std::count_if`, `std::max_element`, `std::reverse`, `std::unique`. C++20 adds **ranges** versions that take the whole container: `std::ranges::sort(v)`. A comparison or test is passed as a **lambda**, a small inline function such as `[](int a, int b) { return a > b; }`. `std::stable_sort` keeps equal elements in their order.

```cpp run
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Product {
    std::string name;
    int price;
};

int main() {
    std::vector<int> nums = {10, 9, 1, 25, 9};
    std::ranges::sort(nums);
    auto last = std::unique(nums.begin(), nums.end()); // moves duplicates to the end
    nums.erase(last, nums.end());
    for (int n : nums) {
        std::cout << n << ' ';
    }
    std::cout << '\n';
    auto it = std::ranges::find(nums, 25);
    std::cout << "25 at index " << (it - nums.begin()) << ", max "
              << *std::ranges::max_element(nums) << ", evens "
              << std::ranges::count_if(nums, [](int n) { return n % 2 == 0; }) << '\n';

    std::vector<Product> products = {
        {"tea", 5000}, {"cake", 18000}, {"rice", 12000}, {"milk", 12000}};
    std::ranges::sort(products, [](const Product &a, const Product &b) {
        return a.price != b.price ? a.price > b.price : a.name < b.name;
    });
    for (const auto &p : products) {
        std::cout << p.name << ':' << p.price << ' ';
    }
    std::cout << '\n';
}
```
```output
1 9 10 25 
25 at index 3, max 25, evens 1
cake:18000 milk:12000 rice:12000 tea:5000 
```

`std::unique` only moves consecutive duplicates to the end and returns where they start; `erase` then removes them (the "erase-unique" idiom). The comparison lambda sorts by price descending and breaks ties by name.

## Pairs, tuples and structured bindings

`std::pair<A, B>` holds two values (`.first`, `.second`) and `std::tuple` holds any number. **Structured bindings** `auto [name, age] = person;` unpack them, and also unpack struct fields and map entries. For data with meaning, a small `struct` with named fields reads better than `.first` and `std::get<2>`.

```cpp run
#include <iostream>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

std::pair<int, int> min_max(const std::vector<int> &v) {
    int lo = v[0], hi = v[0];
    for (int x : v) {
        lo = std::min(lo, x);
        hi = std::max(hi, x);
    }
    return {lo, hi};
}

int main() {
    std::pair<std::string, int> person{"Sari", 24};
    auto [name, age] = person;
    std::cout << name << ' ' << age << ' ' << person.first << '\n';

    auto [lo, hi] = min_max({7, 3, 9, 4});
    std::cout << lo << ' ' << hi << '\n';

    std::tuple<std::string, int, double> row{"tea", 2, 5000.0};
    std::cout << std::get<0>(row) << ' ' << std::get<1>(row) * std::get<2>(row) << '\n';

    std::vector<std::pair<std::string, int>> scores = {{"Ana", 80}, {"Budi", 95}};
    for (const auto &[who, score] : scores) {
        std::cout << who << '=' << score << ' ';
    }
    std::cout << '\n';
}
```
```output
Sari 24 Sari
3 9
tea 10000
Ana=80 Budi=95 
```

<!-- quiz -->
1. What does `v.at(10)` do on a 3-element vector here?
   - [ ] Returns 0
   - [x] Stops with an out_of_range message
   - [ ] Reads garbage
   > v[10] would be undefined behaviour.
2. Which container has a fixed size known at compile time?
   - [ ] `std::vector`
   - [x] `std::array`
   - [ ] `std::string`
   > No heap allocation.
3. What is a lambda?
   - [x] A small inline function you can pass around
   - [ ] A loop
   - [ ] A container
   > Algorithms take lambdas as comparisons and tests.
4. What does `auto [a, b] = some_pair;` do?
   - [x] Unpacks the pair into two variables
   - [ ] Creates an array
   - [ ] Compares a and b
   > Structured bindings.
<!-- /quiz -->
