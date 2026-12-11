---
title: Fungsi
level: beginner
minutes: 25
summary: Mendeklarasikan dan mendefinisikan fungsi, pass by value, by reference, dan by const reference, mengembalikan nilai, argumen bawaan, overloading, rekursi, dan call stack.
---

## Fungsi dan parameter

Fungsi punya tipe kembalian, nama, parameter, dan badan. Cara parameter ditulis menentukan apa yang diterima fungsi:

- `int n` (**by value**): sebuah salinan; perubahan tetap di dalam fungsi.
- `int& n` (**by reference**): alias untuk variabel pemanggil; perubahan terlihat oleh pemanggil.
- `const std::string& s` (**by const reference**): tanpa salinan dan tanpa perubahan, pilihan yang lazim untuk input besar.

Fungsi harus dideklarasikan sebelum dipakai; prototipe seperti `int add(int, int);` di bagian atas sudah cukup.

<!-- diagram: call-stack -->

```cpp run
#include <iostream>
#include <string>
#include <vector>

void try_reset(int n) {
    n = 0; // the copy only
}

void reset(int &n) {
    n = 0; // the caller's variable
}

double average(const std::vector<int> &values) { // no copy, read-only
    if (values.empty()) {
        return 0;
    }
    long sum = 0;
    for (int v : values) {
        sum += v;
    }
    return static_cast<double>(sum) / values.size();
}

struct MinMax {
    int lo, hi;
};

MinMax min_max(const std::vector<int> &v) {
    MinMax r{v[0], v[0]};
    for (int x : v) {
        r.lo = std::min(r.lo, x);
        r.hi = std::max(r.hi, x);
    }
    return r;
}

int main() {
    int score = 42;
    try_reset(score);
    std::cout << score << ' ';
    reset(score);
    std::cout << score << '\n';
    std::vector<int> data = {7, 3, 9, 4};
    auto [lo, hi] = min_max(data);
    std::cout << average(data) << ' ' << lo << ' ' << hi << '\n';
}
```
```output
42 0
5.75 3 9
```

Mengembalikan struct kecil lalu membongkarnya dengan **structured binding** (`auto [lo, hi] = …`) adalah cara modern mengembalikan beberapa nilai, alih-alih parameter output.

## Argumen bawaan dan overloading

Parameter boleh punya **nilai bawaan** (`int width = 10`), yang boleh dihilangkan pemanggil. Beberapa fungsi boleh berbagi nama jika tipe parameternya berbeda (**overloading**); compiler memilih yang paling cocok saat kompilasi.

```cpp run
#include <format>
#include <iostream>
#include <string>

std::string line(const std::string &label, int width = 10, char fill = '.') {
    std::string out = label;
    while (out.size() < static_cast<std::size_t>(width)) {
        out += fill;
    }
    return out;
}

std::string show(int n) {
    return std::format("int {}", n);
}
std::string show(double d) {
    return std::format("double {:.2f}", d);
}
std::string show(const std::string &s) {
    return "string \"" + s + "\"";
}

int main() {
    std::cout << line("tea") << "|\n" << line("rice", 6) << "|\n" << line("cake", 8, '-') << "|\n";
    std::cout << show(3) << ", " << show(2.5) << ", " << show(std::string("hi")) << '\n';
}
```
```output
tea.......|
rice..|
cake----|
int 3, double 2.50, string "hi"
```

## Rekursi

Fungsi boleh memanggil dirinya sendiri. Setiap pemanggilan mendapat frame sendiri di call stack dengan parameter dan variabel lokalnya sendiri, dan sebuah **kasus dasar** harus menghentikan rekursinya. Rekursi yang dalam bisa membuat stack meluap, jadi utamakan loop ketika sama jelasnya.

```cpp run
#include <iostream>
#include <string>

long long factorial(int n) {
    return n <= 1 ? 1 : n * factorial(n - 1);
}

int gcd(int a, int b) {
    return b == 0 ? a : gcd(b, a % b);
}

void countdown(int n, const std::string &indent = "") {
    if (n == 0) {
        std::cout << indent << "liftoff\n";
        return;
    }
    std::cout << indent << n << '\n';
    countdown(n - 1, indent + "  ");
}

int main() {
    std::cout << factorial(5) << ' ' << factorial(20) << ' ' << gcd(84, 36) << '\n';
    countdown(3);
}
```
```output
120 2432902008176640000 12
3
  2
    1
      liftoff
```

<!-- quiz -->
1. Parameter mana yang membuat fungsi bisa mengubah int milik pemanggil?
   - [ ] `int n`
   - [x] `int& n`
   - [ ] `const int& n`
   > Referensi adalah alias.
2. Mengapa mengirim vector besar sebagai `const std::vector<int>&`?
   - [x] Tanpa salinan, dan fungsi tidak bisa mengubahnya
   - [ ] Diwajibkan
   - [ ] Untuk mengubahnya
   > By value akan menyalin setiap elemen.
3. Apa itu function overloading?
   - [x] Beberapa fungsi dengan satu nama dan tipe parameter berbeda
   - [ ] Memanggil fungsi terlalu sering
   - [ ] Rekursi
   > Dipilih saat kompilasi.
4. Apa yang dilakukan `auto [lo, hi] = min_max(v);`?
   - [x] Membongkar struct yang dikembalikan menjadi dua variabel
   - [ ] Membuat array
   - [ ] Mendeklarasikan lambda
   > Structured binding.
<!-- /quiz -->
