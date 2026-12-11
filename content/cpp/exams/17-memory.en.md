---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. What does `std::move(a)` do by itself?
   - [x] Marks a as movable; the move happens when it is assigned or passed on
   - [ ] Deletes a
   - [ ] Copies a
   > It is a cast to an rvalue reference.
2. Which smart pointer has exactly one owner?
   - [x] `std::unique_ptr`
   - [ ] `std::shared_ptr`
   - [ ] `std::weak_ptr`
   > It can be moved, not copied.
3. Why is a dangling reference dangerous?
   - [x] It refers to an object that no longer exists
   - [ ] It is slow
   - [ ] It cannot be printed
   > Using it is undefined behaviour.
<!-- /quiz -->

<!-- task -->
## Linked stack with unique_ptr

Implement a stack of ints as a linked list of nodes owned by `std::unique_ptr<Node>` (each node owns the next). Provide `push`, `pop` returning `std::optional<int>`, `peek` returning `std::optional<int>`, and `size`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <size>`. No `new` or `delete`.

```cpp starter
#include <iostream>
#include <memory>
#include <optional>
#include <string>

class Stack {
    struct Node {
        int value;
        std::unique_ptr<Node> next;
    };

  public:
    // your code here

  private:
    std::unique_ptr<Node> top_;
    std::size_t size_ = 0;
};

int main() {
    std::string cmd;
    while (std::cin >> cmd) {
        if (cmd == "push") {
            int v;
            std::cin >> v;
        }
    }
    std::cout << "left 0\n";
}
```

```cpp solution
#include <iostream>
#include <memory>
#include <optional>
#include <string>
#include <utility>

class Stack {
    struct Node {
        int value;
        std::unique_ptr<Node> next;
    };

  public:
    void push(int value) {
        top_ = std::make_unique<Node>(Node{value, std::move(top_)});
        ++size_;
    }

    std::optional<int> pop() {
        if (!top_) {
            return std::nullopt;
        }
        int value = top_->value;
        top_ = std::move(top_->next); // the old top node is destroyed here
        --size_;
        return value;
    }

    std::optional<int> peek() const {
        return top_ ? std::optional<int>(top_->value) : std::nullopt;
    }

    std::size_t size() const {
        return size_;
    }

  private:
    std::unique_ptr<Node> top_;
    std::size_t size_ = 0;
};

int main() {
    Stack s;
    std::string cmd;
    while (std::cin >> cmd) {
        if (cmd == "push") {
            int v;
            std::cin >> v;
            s.push(v);
        } else if (cmd == "pop") {
            auto v = s.pop();
            v ? std::cout << "popped " << *v << '\n' : std::cout << "empty\n";
        } else {
            auto v = s.peek();
            v ? std::cout << "peeked " << *v << '\n' : std::cout << "empty\n";
        }
    }
    std::cout << "left " << s.size() << '\n';
}
```

```tests
in:
push 1
push 2
peek
pop
pop
pop
out:
peeked 2
popped 2
popped 1
empty
left 0
---
in:
peek
push 5
push 6
push 7
pop
out:
empty
popped 7
left 2
---
in:
push -3
out:
left 1
```

<!-- explain -->
**Theory.** Each node owns the next through `std::unique_ptr`, so destroying the top destroys the whole chain and nothing leaks. `push` moves the old top into the new node's `next`; `pop` saves the value, then moves `next` into `top_`, which destroys the old node automatically. Ownership moves; nothing is ever copied.

**Practice.** `std::optional<int>` replaces the "empty" special case without sentinel values.
<!-- /task -->

<!-- task -->
## Shared playlist

Two users share one playlist through `std::shared_ptr<std::vector<std::string>>`; each user holds a copy of the `shared_ptr`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `owners <use_count>`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

int main() {
    auto playlist = std::make_shared<std::vector<std::string>>();
    // your code here
    std::cout << "owners " << playlist.use_count() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

int main() {
    auto playlist = std::make_shared<std::vector<std::string>>();
    auto a = playlist, b = playlist;
    std::string user, cmd;
    while (std::cin >> user >> cmd) {
        std::string song;
        std::getline(std::cin, song); // the rest of this line
        if (!song.empty() && song[0] == ' ') {
            song.erase(0, 1);
        }
        auto &list = *(user == "a" ? a : b);
        if (cmd == "add") {
            list.push_back(song);
        } else if (cmd == "remove") {
            auto it = std::ranges::find(list, song);
            if (it == list.end()) {
                std::cout << "not found\n";
            } else {
                list.erase(it);
            }
        } else {
            std::cout << user << ": ";
            if (list.empty()) {
                std::cout << "empty";
            }
            for (std::size_t i = 0; i < list.size(); ++i) {
                std::cout << (i ? ", " : "") << list[i];
            }
            std::cout << '\n';
        }
    }
    std::cout << "owners " << playlist.use_count() << '\n';
}
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
owners 3
---
in:
b show
a remove X
out:
b: empty
not found
owners 3
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
owners 3
```

<!-- explain -->
**Theory.** Copying a `std::shared_ptr` shares the same vector and increments the owner count: the original plus `a` and `b` gives 3. Changes made through either user are visible to both because there is only one vector. Without the shared pointer, copying the vector would give each user an independent playlist.

**Practice.** After `>>` reads the user and command, `std::getline` reads the rest of the same line (empty for `show`), so song titles can contain spaces; dropping the leading space gives the title.
<!-- /task -->
