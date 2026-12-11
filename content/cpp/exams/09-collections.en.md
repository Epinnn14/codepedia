---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. What does `v.erase(v.begin() + 1)` remove?
   - [x] The element at index 1
   - [ ] The first element
   - [ ] Everything after index 1
   > Later elements shift left.
2. Which algorithm keeps equal elements in their original order?
   - [x] `std::stable_sort`
   - [ ] `std::sort`
   - [ ] `std::unique`
   > std::sort makes no such promise.
3. What does `std::unique` do on its own?
   - [x] Moves consecutive duplicates to the end and returns where they start
   - [ ] Deletes all duplicates
   - [ ] Sorts
   > Follow it with erase.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).

```cpp starter
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Player {
    std::string name;
    int score;
};

int main() {
    std::vector<Player> players;
    Player p;
    while (std::cin >> p.name >> p.score) {
        players.push_back(p);
    }
    // your code here
    std::cout << players.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Player {
    std::string name;
    int score;
};

int main() {
    std::vector<Player> players;
    Player p;
    while (std::cin >> p.name >> p.score) {
        players.push_back(p);
    }
    std::ranges::sort(players, [](const Player &a, const Player &b) {
        return a.score != b.score ? a.score > b.score : a.name < b.name;
    });
    std::size_t rank = 0;
    for (std::size_t i = 0; i < players.size(); ++i) {
        if (i == 0 || players[i].score != players[i - 1].score) {
            rank = i + 1;
        }
        std::cout << rank << ". " << players[i].name << ' ' << players[i].score << '\n';
    }
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Theory.** The comparison lambda returns `true` when `a` should come first: higher score first, then smaller name. Shared ranks ("competition ranking") change only when the score differs from the previous player, and then jump to position `i + 1`.

**Practice.** `std::ranges::sort` takes the whole container; no `begin()`/`end()` needed.
<!-- /task -->

<!-- task -->
## Rotate and window

The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.

```cpp starter
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<long> nums;
    for (long x; in >> x;) {
        nums.push_back(x);
    }
    std::size_t k;
    std::cin >> k;
    // your code here
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<long> nums;
    for (long x; in >> x;) {
        nums.push_back(x);
    }
    std::size_t k;
    std::cin >> k;

    std::vector<long> rotated = nums;
    if (!rotated.empty()) {
        std::ranges::rotate(rotated, rotated.begin() + k % rotated.size());
    }
    for (std::size_t i = 0; i < rotated.size(); ++i) {
        std::cout << (i ? " " : "") << rotated[i];
    }
    std::cout << '\n';
    if (nums.size() < 3) {
        std::cout << "too short\n";
    } else {
        long best = nums[0] + nums[1] + nums[2];
        for (std::size_t i = 1; i + 2 < nums.size(); ++i) {
            best = std::max(best, nums[i] + nums[i + 1] + nums[i + 2]);
        }
        std::cout << best << '\n';
    }
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Theory.** `std::ranges::rotate(v, middle)` moves `middle` to the front in place; `k % size` handles `k` larger than the list, and an empty list is skipped because `% 0` is undefined. The window loop starts `best` from the first window rather than 0, so all-negative inputs still work.

**Practice.** Copy before rotating so the window sums use the original order.
<!-- /task -->
