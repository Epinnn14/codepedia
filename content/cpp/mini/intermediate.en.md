---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```cpp starter
#include <iostream>
#include <map>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    std::vector<int> scores;

    // Ten times the average, rounded half up: 85.5 is 855.
    int average10() const {
        // your code here
        return 0;
    }

    std::string line() const {
        // your code here
        return name;
    }
};

// Exceptions are off in this compiler, so every operation that can fail returns its error message.
using Error = std::optional<std::string>;

class Gradebook {
  public:
    Error add(const std::string &name, const std::string &text) {
        // your code here
        return std::nullopt;
    }

    Error remove(const std::string &name) {
        // your code here
        return std::nullopt;
    }

    std::vector<const Student *> ranking() const {
        // your code here
        return {};
    }

    size_t size() const { return students_.size(); }

  private:
    std::map<std::string, Student> students_;
};

// Carries out one command, printing its lines; returns the error message if it fails.
Error run(Gradebook &book, const std::vector<std::string> &words) {
    // your code here
    return std::nullopt;
}

int main() {
    Gradebook book;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::istringstream in(raw);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        if (auto err = run(book, words)) {
            std::cout << "error: " << *err << '\n';
        }
    }
    std::cout << "students " << book.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    std::vector<int> scores;

    // Ten times the average, rounded half up: 85.5 is 855.
    int average10() const {
        int n = static_cast<int>(scores.size());
        return (std::accumulate(scores.begin(), scores.end(), 0) * 10 + n / 2) / n;
    }

    std::string line() const {
        int a = average10();
        return name + " avg " + std::to_string(a / 10) + "." + std::to_string(a % 10) + " best " +
               std::to_string(*std::max_element(scores.begin(), scores.end())) + " n " + std::to_string(scores.size());
    }
};

// Exceptions are off in this compiler, so every operation that can fail returns its error message.
using Error = std::optional<std::string>;

// the value of a short run of digits, or -1
int whole(const std::string &text) {
    if (text.empty() || text.size() > 6 || !std::all_of(text.begin(), text.end(), [](unsigned char c) { return std::isdigit(c); })) {
        return -1;
    }
    return std::stoi(text);
}

class Gradebook {
  public:
    Error add(const std::string &name, const std::string &text) {
        int score = whole(text);
        if (score < 0 || score > 100) {
            return "bad score " + text;
        }
        auto [it, added] = students_.try_emplace(name, Student{name, {}});
        it->second.scores.push_back(score);
        return std::nullopt;
    }

    Error remove(const std::string &name) {
        if (students_.erase(name) == 0) {
            return "no student " + name;
        }
        return std::nullopt;
    }

    std::vector<const Student *> ranking() const {
        std::vector<const Student *> all;
        for (const auto &[name, s] : students_) {
            all.push_back(&s);
        }
        std::stable_sort(all.begin(), all.end(), [](const Student *a, const Student *b) { return a->average10() > b->average10(); });
        return all; // the map is sorted by name, and the stable sort keeps that order for equal averages
    }

    size_t size() const { return students_.size(); }

  private:
    std::map<std::string, Student> students_;
};

// Carries out one command, printing its lines; returns the error message if it fails.
Error run(Gradebook &book, const std::vector<std::string> &words) {
    const std::string &command = words[0];
    size_t args = words.size() - 1;
    if (command == "add") {
        return args == 2 ? book.add(words[1], words[2]) : Error("usage: add <name> <score>");
    }
    if (command == "remove") {
        if (args != 1) {
            return "usage: remove <name>";
        }
        if (auto err = book.remove(words[1])) {
            return err;
        }
        std::cout << "removed " << words[1] << '\n';
        return std::nullopt;
    }
    if (command == "top") {
        if (args != 1) {
            return "usage: top <k>";
        }
        int k = whole(words[1]);
        if (k < 1) {
            return "bad number " + words[1];
        }
        auto ranked = book.ranking();
        if (ranked.empty()) {
            std::cout << "(no students)\n";
            return std::nullopt;
        }
        std::cout << "top: ";
        for (size_t i = 0; i < ranked.size() && i < static_cast<size_t>(k); ++i) {
            std::cout << (i > 0 ? ", " : "") << ranked[i]->name;
        }
        std::cout << '\n';
        return std::nullopt;
    }
    if (command == "report") {
        auto ranked = book.ranking();
        if (ranked.empty()) {
            std::cout << "(no students)\n";
        }
        for (const Student *s : ranked) {
            std::cout << s->line() << '\n';
        }
        return std::nullopt;
    }
    return "unknown command " + command;
}

int main() {
    Gradebook book;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::istringstream in(raw);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        if (auto err = run(book, words)) {
            std::cout << "error: " << *err << '\n';
        }
    }
    std::cout << "students " << book.size() << '\n';
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
