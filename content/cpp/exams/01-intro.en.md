---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which header provides `std::cout`?
   - [x] `<iostream>`
   - [ ] `<stdio.h>`
   - [ ] `<string>`
   > <format> provides std::format.
2. What does `std::format("{} + {}", 2, 3)` return?
   - [x] The string "2 + 3"
   - [ ] 5
   - [ ] It prints directly
   > Send it to std::cout to print.
3. What happens with `v.at(5)` on a 2-element vector on this page?
   - [x] The program stops with an out_of_range message
   - [ ] It returns 0
   - [ ] It reads garbage
   > With exceptions on, it would throw.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to C++.` and `<name> has <n> characters.` where `n` is the name's length.

```cpp starter
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    // your code here
    std::cout << name << '\n';
}
```

```cpp solution
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    std::cout << "Hello, " << name << "!\n";
    std::cout << "Welcome to C++.\n";
    std::cout << name << " has " << name.size() << " characters.\n";
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to C++.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to C++.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to C++.
Al has 2 characters.
```

<!-- explain -->
**Theory.** `std::getline` reads the whole line without its newline, so names with spaces stay intact; `std::cin >> name` would stop at the first space. `name.size()` counts bytes, which equals characters for ASCII names.

**Practice.** `<<` chains several values in one statement.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```cpp starter
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    // your code here
    std::cout << "| " << name << " |\n";
}
```

```cpp solution
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    const std::string edge = "+" + std::string(name.size() + 2, '-') + "+";
    std::cout << edge << '\n' << "| " << name << " |\n" << edge << '\n';
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Theory.** `std::string(count, ch)` builds a string of one repeated character, and `+` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

**Practice.** `const` documents that the edge does not change after it is built.
<!-- /task -->
