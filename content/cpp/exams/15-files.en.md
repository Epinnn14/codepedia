---
title: Exam: Files and data formats
---

<!-- quiz -->
1. How do you open a file to add to its end?
   - [x] `std::ofstream f(name, std::ios::app)`
   - [ ] `std::ofstream f(name)`
   - [ ] `std::ifstream f(name)`
   > Without app the file is emptied.
2. How do you make sure data is written before reading it back?
   - [x] Let the ofstream go out of scope (or call close)
   - [ ] Wait one second
   - [ ] Nothing is needed
   > The destructor flushes and closes.
3. What does `std::getline(in, cell, ',')` stop at?
   - [x] The next comma (or end of input)
   - [ ] The next space
   - [ ] The end of the file only
   > The third argument is the delimiter.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`. Then open the file in append mode and add `(<count> notes)`. Finally read the file back and print it exactly.

```cpp starter
#include <fstream>
#include <iostream>
#include <string>

int main() {
    std::ofstream out("notes.txt");
    std::string line;
    while (std::getline(std::cin, line)) {
        // your code here
    }
}
```

```cpp solution
#include <fstream>
#include <iostream>
#include <string>

std::string trim(const std::string &s) {
    auto first = s.find_first_not_of(' ');
    if (first == std::string::npos) {
        return "";
    }
    auto last = s.find_last_not_of(' ');
    return s.substr(first, last - first + 1);
}

int main() {
    int count = 0;
    {
        std::ofstream out("notes.txt");
        std::string line;
        while (std::getline(std::cin, line)) {
            if (auto text = trim(line); !text.empty()) {
                out << ++count << ". " << text << '\n';
            }
        }
    }
    {
        std::ofstream more("notes.txt", std::ios::app);
        more << '(' << count << " notes)\n";
    }
    std::ifstream in("notes.txt");
    std::string line;
    while (std::getline(in, line)) {
        std::cout << line << '\n';
    }
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Theory.** Each stream lives in its own block, so its destructor flushes and closes the file before the next one opens it: RAII instead of explicit `close` calls. The default mode empties the file, `std::ios::app` appends. `find_first_not_of` and `find_last_not_of` locate the text between the spaces.

**Practice.** An `if` with an initialiser keeps `text` local to the branch that uses it.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back, skipping the header. A line must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.

```cpp starter
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main() {
    {
        std::ofstream out("temps.csv");
        out << std::cin.rdbuf(); // copy all input into the file
    }
    // your code here
}
```

```cpp solution
#include <charconv>
#include <format>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <utility>

int main() {
    {
        std::ofstream out("temps.csv");
        out << std::cin.rdbuf(); // copy all input into the file
    }
    std::ifstream in("temps.csv");
    std::string line;
    std::getline(in, line); // header
    std::map<std::string, std::pair<double, int>> cities;
    int bad = 0;
    while (std::getline(in, line)) {
        std::istringstream fields(line);
        std::string city, temp, extra;
        double t = 0;
        bool ok = std::getline(fields, city, ',') && std::getline(fields, temp, ',') &&
                  !std::getline(fields, extra);
        if (ok) {
            auto [end, error] = std::from_chars(temp.data(), temp.data() + temp.size(), t);
            ok = error == std::errc() && end == temp.data() + temp.size();
        }
        if (!ok) {
            ++bad;
            continue;
        }
        auto &[sum, count] = cities[city];
        sum += t;
        ++count;
    }
    for (const auto &[city, data] : cities) {
        std::cout << std::format("{} avg {:.1f}\n", city, data.first / data.second);
    }
    std::cout << "bad lines: " << bad << '\n';
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Theory.** `std::getline(fields, cell, ',')` splits a line at commas; a third successful read means an extra field, so the line is bad. `std::from_chars` for `double` parses the temperature strictly. `std::map<city, pair<sum, count>>` collects the averages and keeps cities sorted, and a structured binding with `auto&` updates the pair in place.

**Practice.** `out << std::cin.rdbuf()` copies the whole input stream into the file in one statement.
<!-- /task -->
