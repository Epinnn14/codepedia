---
title: Exam: Strings and text
---

<!-- quiz -->
1. What does `s.substr(2, 3)` return for s = "abcdefg"?
   - [x] "cde"
   - [ ] "bcd"
   - [ ] "cd"
   > Start at index 2, take 3 characters.
2. What does `std::string_view` own?
   - [x] Nothing, it views characters owned elsewhere
   - [ ] A copy of the text
   - [ ] A file
   > It must not outlive the text.
3. How do you test whether `s` contains "abc"?
   - [x] `s.find("abc") != std::string::npos`
   - [ ] `s == "abc"`
   - [ ] `s.size() > 3`
   > C++23 adds contains().
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.

```cpp starter
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    // your code here
    std::cout << line << '\n';
}
```

```cpp solution
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream words(line);
    std::string word, titled, initials;
    while (words >> word) {
        for (std::size_t i = 0; i < word.size(); ++i) {
            auto c = static_cast<unsigned char>(word[i]);
            word[i] = static_cast<char>(i == 0 ? std::toupper(c) : std::tolower(c));
        }
        titled += (titled.empty() ? "" : " ") + word;
        initials += word[0];
        initials += '.';
    }
    std::cout << titled << '\n' << initials << '\n';
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Theory.** `>>` from an `std::istringstream` skips any amount of whitespace, so it splits words and collapses extra spaces for free. Each character is cast to `unsigned char` before `std::toupper`/`std::tolower`, which avoids undefined behaviour for bytes above 127.

**Practice.** Adding a separator only when `titled` is not empty avoids a leading space.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```cpp starter
#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        // your code here
        std::cout << line << '\n';
    }
}
```

```cpp solution
#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::string clean;
        for (unsigned char c : line) {
            if (std::isalnum(c)) {
                clean += static_cast<char>(std::tolower(c));
            }
        }
        bool same = std::equal(clean.begin(), clean.begin() + clean.size() / 2, clean.rbegin());
        std::cout << (same ? "yes" : "no") << '\n';
    }
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Theory.** First build a cleaned, lower-case copy; then `std::equal` compares the first half with the string read backwards through reverse iterators (`rbegin`), with no reversed copy needed.

**Practice.** Looping with `unsigned char c` gives the ctype functions a safe value directly.
<!-- /task -->
