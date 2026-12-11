---
title: Memory, references and copying
level: advanced
minutes: 35
summary: Stack and heap, references versus pointers, value semantics and copies, std::unique_ptr and std::shared_ptr, move semantics, and the rule of zero.
---

## Values, references and pointers

C++ types have **value semantics** by default: assigning a `std::vector` or a struct copies all of it, so the two variables are independent. A **reference** `T&` is another name for an existing object; it must be initialised and cannot be re-seated. A **pointer** `T*` holds an address, can be `nullptr` and can be changed to point elsewhere. Prefer references for "this function works on the caller's object", and pointers (usually smart ones) when "maybe nothing" or re-pointing is needed.

<!-- diagram: names-objects -->

```cpp run
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<int> a = {1, 2, 3};
    std::vector<int> b = a; // a full copy
    b.push_back(4);
    std::cout << a.size() << ' ' << b.size() << '\n';

    std::vector<int> &r = a; // another name for a
    r.push_back(99);
    std::cout << a.size() << ' ' << a.back() << '\n';

    int x = 10, y = 20;
    int *p = &x;
    *p = 15;
    p = &y; // a pointer can be re-pointed
    *p += 1;
    std::cout << x << ' ' << y << ' ' << (p == &y) << '\n';

    std::string *nothing = nullptr;
    std::cout << (nothing ? "something" : "nullptr") << '\n';
}
```
```output
3 4
4 99
15 21 1
nullptr
```

## Heap memory without new and delete

Objects created with `new` live on the heap until someone calls `delete`; forgetting is a leak, doing it twice or using the object afterwards is undefined behaviour. Modern C++ hands that job to **smart pointers**:

- `std::unique_ptr<T>` (from `std::make_unique`) is the single owner and deletes the object when it goes out of scope. It cannot be copied, only **moved**.
- `std::shared_ptr<T>` (from `std::make_shared`) counts its owners and deletes the object when the last one disappears.

Raw `new` and `delete` in everyday code are a code smell.

```cpp run
#include <iostream>
#include <memory>
#include <string>
#include <utility>
#include <vector>

struct Noisy {
    std::string name;
    explicit Noisy(std::string n) : name(std::move(n)) {
        std::cout << "create " << name << '\n';
    }
    ~Noisy() {
        std::cout << "destroy " << name << '\n';
    }
};

int main() {
    {
        auto owner = std::make_unique<Noisy>("unique");
        auto new_owner = std::move(owner); // ownership moves, nothing is copied
        std::cout << "owner empty? " << (owner == nullptr) << '\n';
    } // destroyed here, exactly once

    auto shared = std::make_shared<Noisy>("shared");
    {
        auto alias = shared;
        std::cout << "owners " << shared.use_count() << '\n';
    }
    std::cout << "owners " << shared.use_count() << '\n';

    std::vector<std::unique_ptr<Noisy>> list;
    list.push_back(std::make_unique<Noisy>("in a vector"));
    std::cout << "main ends\n";
}
```
```output
create unique
owner empty? 1
destroy unique
create shared
owners 2
owners 1
create in a vector
main ends
destroy in a vector
destroy shared
```

Objects are destroyed in reverse order of creation at the end of `main`: first the vector's element, then `shared`.

## Copies, moves and the rule of zero

When a class holds only well-behaved members (`std::string`, `std::vector`, smart pointers), the compiler-generated copy and move operations do the right thing, and you write none of them: the **rule of zero**. **Moving** (`std::move`) transfers a resource instead of copying it: the source is left valid but empty. If a class manages a raw resource itself, it must define the destructor, copy and move operations (rule of five), which is a strong reason not to.

<!-- diagram: shallow-copy -->

```cpp run
#include <iostream>
#include <string>
#include <utility>
#include <vector>

struct Playlist { // rule of zero: no destructor, copy or move written by hand
    std::string name;
    std::vector<std::string> songs;
};

int main() {
    Playlist mine{"road trip", {"Bengawan Solo", "Kopi Dangdut"}};
    Playlist copy = mine; // deep copy of the name and every song
    copy.songs.push_back("Rayuan Pulau Kelapa");
    std::cout << mine.songs.size() << ' ' << copy.songs.size() << '\n';

    Playlist moved = std::move(mine); // steals the buffers, no song is copied
    std::cout << moved.songs.size() << " songs moved, source now has " << mine.songs.size() << '\n';

    std::vector<std::string> big(3, "x");
    std::vector<std::string> taken = std::move(big);
    big = {"reused"}; // a moved-from object can be assigned again
    std::cout << taken.size() << ' ' << big.size() << '\n';
}
```
```output
2 3
2 songs moved, source now has 0
3 1
```

Because `std::vector` and `std::string` copy their contents, a `Playlist` copy is a **deep** copy automatically. Shallow-copy bugs appear only when a class holds a raw pointer, which the rule of zero avoids.

<!-- quiz -->
1. What does `std::vector<int> b = a;` do?
   - [x] Copies all elements; a and b are independent
   - [ ] Makes b refer to a
   - [ ] Moves a into b
   > Value semantics.
2. Can a `std::unique_ptr` be copied?
   - [ ] Yes
   - [x] No, only moved
   - [ ] Only if const
   > There is one owner at a time.
3. When does a `std::shared_ptr` delete its object?
   - [x] When the last shared_ptr owning it is gone
   - [ ] Immediately
   - [ ] Never
   > use_count() reports the owners.
4. What is the rule of zero?
   - [x] Use members that manage themselves, so you write no destructor, copy or move
   - [ ] Initialise everything to zero
   - [ ] Avoid classes
   > The compiler-generated versions are correct.
<!-- /quiz -->
