---
title: Modules and packages
level: intermediate
minutes: 25
summary: Header and source files, declarations and definitions, #pragma once, namespaces, internal linkage with anonymous namespaces, inline variables, C++20 modules, and building with CMake.
---

## Headers, sources and namespaces

Like C, a C++ library is usually a header (`money.hpp`) with declarations and a source file (`money.cpp`) with definitions; `#pragma once` stops a header from being included twice. C++ adds **namespaces**, which group names so that two libraries can both have a `format` function: `money::format` and `report::format`. Code in an **anonymous namespace** (or marked `static`) is private to its source file.

```cpp
// money.hpp
#pragma once
#include <string>

namespace money {
std::string rupiah(long amount);
inline constexpr long MAX_TRANSFER = 50'000'000; // one definition shared by every file
}

// money.cpp
#include "money.hpp"
namespace {                    // private to money.cpp
std::string group(std::string digits) { … }
}
std::string money::rupiah(long amount) { … }

// main.cpp
#include "money.hpp"
int main() { std::cout << money::rupiah(1250000); }
```

```text
# CMakeLists.txt
cmake_minimum_required(VERSION 3.20)
project(shop CXX)
set(CMAKE_CXX_STANDARD 20)
add_executable(shop main.cpp money.cpp)

$ cmake -B build && cmake --build build && ./build/shop
```

**CMake** is the most common build tool: it lists the source files and settings once and generates build files for any compiler. Package managers such as vcpkg and Conan download libraries. C++20 also introduces **modules** (`export module money;` / `import money;`), which replace headers with compiled interfaces and speed up builds; compiler and tool support is still catching up, so headers remain the norm.

The runner on this page compiles a single file, so the example keeps the module's parts together but uses a namespace and an anonymous namespace as a real library would.

```cpp run
#include <iostream>
#include <string>

namespace money {
inline constexpr char SEPARATOR = '.';
std::string rupiah(long amount); // the public API
} // namespace money

namespace { // private helpers
std::string group(const std::string &digits) {
    std::string out;
    for (std::size_t i = 0; i < digits.size(); ++i) {
        if (i > 0 && (digits.size() - i) % 3 == 0) {
            out += money::SEPARATOR;
        }
        out += digits[i];
    }
    return out;
}
} // namespace

std::string money::rupiah(long amount) {
    std::string sign = amount < 0 ? "-" : "";
    return sign + "Rp" + group(std::to_string(amount < 0 ? -amount : amount));
}

namespace report {
std::string rupiah(long amount) { // same name, different namespace
    return "IDR " + std::to_string(amount);
}
} // namespace report

int main() {
    for (long a : {0L, 999L, 1250000L, -38500L}) {
        std::cout << money::rupiah(a) << " | " << report::rupiah(a) << '\n';
    }
    using money::rupiah; // bring one name into scope
    std::cout << rupiah(1000) << '\n';
}
```
```output
Rp0 | IDR 0
Rp999 | IDR 999
Rp1.250.000 | IDR 1250000
-Rp38.500 | IDR -38500
Rp1.000
```

`using money::rupiah;` imports a single name. Avoid `using namespace std;` in headers: it pours every standard name into every file that includes it, which invites clashes.

<!-- quiz -->
1. What problem do namespaces solve?
   - [x] Two libraries using the same name
   - [ ] Slow builds
   - [ ] Memory leaks
   > money::rupiah and report::rupiah can coexist.
2. What does an anonymous namespace do?
   - [x] Makes its contents private to the source file
   - [ ] Makes them global
   - [ ] Nothing
   > Same effect as static for functions.
3. Why avoid `using namespace std;` in a header?
   - [x] It leaks every std name into all files that include it
   - [ ] It is slower
   - [ ] It is invalid
   > Name clashes become likely.
4. What does CMake do?
   - [x] Describes the build once and generates build files for many compilers
   - [ ] It is a compiler
   - [ ] It formats code
   > add_executable lists the sources.
<!-- /quiz -->
