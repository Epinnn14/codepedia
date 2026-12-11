---
title: Conditions and decisions
level: beginner
minutes: 20
summary: if and else, if with an initialiser, the ternary operator, switch on integers and enum class, fall-through and [[fallthrough]], and keeping branches readable.
---

## if and else

`if (condition) { … } else if (…) { … } else { … }` runs the first branch whose condition is true. Since C++17 an `if` can start with an **initialiser**: `if (auto pos = s.find('@'); pos != std::string::npos) { … }` declares `pos` only for the `if` and its `else`, which keeps helper variables from leaking into the rest of the function.

```cpp run
#include <iostream>
#include <string>

std::string grade(int score) {
    if (score < 0 || score > 100) {
        return "invalid";
    } else if (score >= 85) {
        return "A";
    } else if (score >= 70) {
        return "B";
    } else if (score >= 55) {
        return "C";
    }
    return "D";
}

int main() {
    for (int s : {92, 70, 69, 12, 101}) {
        std::cout << s << " -> " << grade(s) << '\n';
    }
    std::string email = "budi@example.com";
    if (auto at = email.find('@'); at != std::string::npos) {
        std::cout << "domain: " << email.substr(at + 1) << '\n';
    } else {
        std::cout << "no domain\n";
    }
    int items = 3;
    std::cout << items << (items == 1 ? " item\n" : " items\n");
}
```
```output
92 -> A
70 -> B
69 -> C
12 -> D
101 -> invalid
domain: example.com
3 items
```

`for (int s : {92, 70, …})` loops over a brace list directly. The ternary `cond ? a : b` picks one of two values of the same type.

## switch and enum class

`switch` jumps to the matching `case` of an integer, character or enumeration. Without `break`, execution falls into the next case; mark intentional fall-through with `[[fallthrough]];` so the compiler knows it is deliberate. `enum class` creates a scoped enumeration: its values are written `Status::Paid`, do not convert to `int` silently, and a `switch` over it can warn when a value is not handled.

```cpp run
#include <iostream>
#include <string>

enum class Status { Pending, Paid, Shipped, Cancelled };

std::string describe(Status s) {
    switch (s) {
        case Status::Pending: return "waiting for payment";
        case Status::Paid: return "paid, packing soon";
        case Status::Shipped: return "on the way";
        case Status::Cancelled: return "cancelled";
    }
    return "unknown";
}

int main() {
    for (Status s : {Status::Pending, Status::Shipped, Status::Cancelled}) {
        std::cout << describe(s) << '\n';
    }
    for (char c : std::string("aqx?d")) {
        switch (c) {
            case 'a':
            case 'd': std::cout << c << ": move\n"; break;
            case 'q': std::cout << c << ": quit\n"; break;
            case 'x': std::cout << c << ": delete, "; [[fallthrough]];
            case '?': std::cout << c << ": show help\n"; break;
            default: std::cout << c << ": unknown\n";
        }
    }
}
```
```output
waiting for payment
on the way
cancelled
a: move
q: quit
x: delete, x: show help
?: show help
d: move
```

`describe` has no `default`: if someone adds `Status::Refunded` later, the compiler warns that the `switch` does not handle it, which is exactly what you want. To branch on strings, use `if` with `==`.

<!-- quiz -->
1. What is the benefit of `if (auto pos = …; pos != npos)`?
   - [x] pos only exists inside the if and else
   - [ ] It is faster
   - [ ] It allows strings in switch
   > Narrow scopes prevent mistakes.
2. How do you write a value of `enum class Status`?
   - [ ] `Paid`
   - [x] `Status::Paid`
   - [ ] `"Paid"`
   > Scoped enums need the type name.
3. What does `[[fallthrough]];` tell the compiler?
   - [x] Falling into the next case is intended
   - [ ] Skip the next case
   - [ ] End the switch
   > It silences the fall-through warning.
4. Why leave out `default` in a switch over an enum class?
   - [x] So the compiler warns about unhandled values
   - [ ] default is not allowed
   - [ ] It is faster
   > New enum values then show up as warnings.
<!-- /quiz -->
