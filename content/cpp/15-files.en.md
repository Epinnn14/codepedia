---
title: Files and data formats
level: intermediate
minutes: 25
summary: Writing with std::ofstream, reading lines with std::ifstream and std::getline, append mode, checking whether a file opened, parsing CSV with std::istringstream, and binary files.
---

## File streams

`std::ofstream out("notes.txt")` opens a file for writing (creating or emptying it) and `std::ifstream in("notes.txt")` opens one for reading; both come from `<fstream>` and use the same `<<`, `>>` and `std::getline` as the console. Pass `std::ios::app` to append. A stream converts to `false` when the file could not be opened. Thanks to RAII the file closes itself when the stream goes out of scope, so a pair of braces is enough to make sure data is written before you read it back.

```cpp run
#include <cstdio>
#include <fstream>
#include <iostream>
#include <string>

int main() {
    {
        std::ofstream out("notes.txt");
        out << "buy rice\n"
            << "call Budi\n";
    } // closed and flushed here
    {
        std::ofstream more("notes.txt", std::ios::app);
        more << "pay electricity bill\n";
    }
    std::ifstream in("notes.txt");
    std::string line;
    int n = 0;
    while (std::getline(in, line)) {
        std::cout << ++n << ": " << line << '\n';
    }

    std::ifstream missing("missing.txt");
    if (!missing) {
        std::cout << "missing.txt could not be opened\n";
    }
    std::remove("notes.txt");
}
```
```output
1: buy rice
2: call Budi
3: pay electricity bill
missing.txt could not be opened
```

`std::remove` from `<cstdio>` deletes the file. For files and directories on a desktop, `<filesystem>` adds `std::filesystem::exists`, `file_size`, `create_directories` and directory iteration.

## Parsing CSV

Read each line with `std::getline`, then split it: `std::getline(fields, cell, ',')` reads up to the next comma from a `std::istringstream`. Convert numbers with `std::from_chars` (or `std::stoi` where exceptions are enabled) and count lines that do not fit. Real CSV with quoted fields needs a library.

```cpp run
#include <charconv>
#include <cstdio>
#include <format>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Sale {
    std::string item;
    int qty;
    long price;
};

bool to_number(const std::string &text, long &out) {
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), out);
    return error == std::errc() && end == text.data() + text.size();
}

int main() {
    std::ofstream("sales.csv")
        << "item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n";

    std::ifstream in("sales.csv");
    std::string line;
    std::getline(in, line); // header
    std::vector<Sale> sales;
    int line_no = 1;
    while (std::getline(in, line)) {
        ++line_no;
        std::istringstream fields(line);
        std::string item, qty_text, price_text;
        long qty, price;
        if (std::getline(fields, item, ',') && std::getline(fields, qty_text, ',') &&
            std::getline(fields, price_text) && to_number(qty_text, qty) &&
            to_number(price_text, price)) {
            sales.push_back({item, static_cast<int>(qty), price});
        } else {
            std::cout << "line " << line_no << " skipped\n";
        }
    }
    long total = 0;
    for (const auto &s : sales) {
        std::cout << std::format("{:<5}{:>3} x {:>6}\n", s.item, s.qty, s.price);
        total += s.qty * s.price;
    }
    std::cout << "total " << total << '\n';
    std::remove("sales.csv");
}
```
```output
line 4 skipped
tea    2 x   5000
cake   1 x  18000
rice   3 x  12000
total 64000
```

`std::ofstream("sales.csv") << …` writes through a temporary stream that closes at the end of the statement. Parsing into a struct first and printing afterwards keeps the two concerns apart.

## Binary files

Open with `std::ios::binary` and use `write` and `read` with a byte count to store raw values. As in C, the bytes depend on the machine (type sizes, byte order), so binary files suit caches; for exchanging data, prefer text formats such as CSV or JSON (with a library such as nlohmann/json).

```cpp run
#include <cstdio>
#include <fstream>
#include <iostream>
#include <vector>

struct Item {
    int id;
    double price;
};

int main() {
    std::vector<Item> items = {{1, 5000}, {2, 18000.5}, {3, 12500}};
    {
        std::ofstream out("items.bin", std::ios::binary);
        out.write(reinterpret_cast<const char *>(items.data()), items.size() * sizeof(Item));
    }
    std::ifstream in("items.bin", std::ios::binary | std::ios::ate); // open at the end
    auto bytes = static_cast<std::size_t>(in.tellg());
    in.seekg(0);
    std::vector<Item> loaded(bytes / sizeof(Item));
    in.read(reinterpret_cast<char *>(loaded.data()), bytes);
    std::cout << bytes << " bytes, " << loaded.size() << " items\n";
    for (const auto &it : loaded) {
        std::cout << '#' << it.id << ' ' << it.price << '\n';
    }
    std::remove("items.bin");
}
```
```output
48 bytes, 3 items
#1 5000
#2 18000.5
#3 12500
```

<!-- quiz -->
1. What does `std::ofstream out("a.txt");` do to an existing a.txt?
   - [x] Empties it
   - [ ] Appends
   - [ ] Fails
   > Pass std::ios::app to append.
2. How do you know a file stream failed to open?
   - [x] The stream converts to false
   - [ ] It throws always
   - [ ] It prints an error
   > if (!in) { … }
3. When is a file stream closed?
   - [x] When the stream object is destroyed (RAII)
   - [ ] Never automatically
   - [ ] At program start
   > You can also call close() explicitly.
4. What does `std::getline(fields, cell, ',')` read?
   - [x] Up to the next comma
   - [ ] A whole line
   - [ ] One character
   > The third argument is the delimiter.
<!-- /quiz -->
