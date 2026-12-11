---
title: Kondisi dan keputusan
level: beginner
minutes: 20
summary: if dan else, if dengan penginisialisasi, operator ternary, switch pada integer dan enum class, fall-through dan [[fallthrough]], serta menjaga cabang tetap mudah dibaca.
---

## if dan else

`if (kondisi) { … } else if (…) { … } else { … }` menjalankan cabang pertama yang kondisinya benar. Sejak C++17, `if` boleh diawali **penginisialisasi**: `if (auto pos = s.find('@'); pos != std::string::npos) { … }` mendeklarasikan `pos` hanya untuk `if` dan `else`-nya, sehingga variabel bantu tidak bocor ke sisa fungsi.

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

`for (int s : {92, 70, …})` langsung melakukan loop atas daftar dalam kurung kurawal. Ternary `kondisi ? a : b` memilih satu dari dua nilai bertipe sama.

## switch dan enum class

`switch` melompat ke `case` yang cocok untuk integer, karakter, atau enumerasi. Tanpa `break`, eksekusi jatuh ke case berikutnya; tandai fall-through yang disengaja dengan `[[fallthrough]];` agar compiler tahu itu memang disengaja. `enum class` membuat enumerasi bercakupan: nilainya ditulis `Status::Paid`, tidak berubah menjadi `int` diam-diam, dan `switch` padanya bisa memperingatkan ketika ada nilai yang belum ditangani.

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

`describe` tidak punya `default`: jika suatu saat ada yang menambahkan `Status::Refunded`, compiler memperingatkan bahwa `switch` itu belum menanganinya, persis seperti yang diinginkan. Untuk bercabang berdasarkan string, pakai `if` dengan `==`.

<!-- quiz -->
1. Apa keuntungan `if (auto pos = …; pos != npos)`?
   - [x] pos hanya ada di dalam if dan else
   - [ ] Lebih cepat
   - [ ] Membolehkan string di switch
   > Cakupan sempit mencegah kesalahan.
2. Bagaimana menulis nilai dari `enum class Status`?
   - [ ] `Paid`
   - [x] `Status::Paid`
   - [ ] `"Paid"`
   > Enum bercakupan butuh nama tipenya.
3. Apa yang diberitahukan `[[fallthrough]];` kepada compiler?
   - [x] Jatuh ke case berikutnya memang disengaja
   - [ ] Lewati case berikutnya
   - [ ] Akhiri switch
   > Ia membungkam warning fall-through.
4. Mengapa tidak menulis `default` di switch atas enum class?
   - [x] Agar compiler memperingatkan nilai yang belum ditangani
   - [ ] default tidak diizinkan
   - [ ] Lebih cepat
   > Nilai enum baru lalu muncul sebagai warning.
<!-- /quiz -->
