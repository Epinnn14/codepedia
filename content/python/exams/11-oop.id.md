---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Apa itu `self` dalam sebuah method?
   - [ ] Class itu sendiri
   - [x] Objek tempat method itu dipanggil
   - [ ] Kata kunci khusus seperti `this`
   > `a.deposit(5)` sama dengan `Account.deposit(a, 5)`: Python mengoper objeknya sebagai parameter pertama, yang menurut kebiasaan dinamai `self`.
2. Kapan `__init__` dijalankan?
   - [ ] Saat class didefinisikan
   - [x] Saat objek dibuat
   - [ ] Saat program selesai
   > `Account("Nina")` membuat objek lalu memanggil `__init__` padanya untuk menyiapkan atributnya.
3. Apa yang dilakukan `super().__init__(name)` di subclass?
   - [ ] Membuat objek kedua
   - [x] Menjalankan penyiapan class induk pada objek ini
   - [ ] Menyalin semua method
   > `super()` menjangkau class induk, sehingga induk bisa menyiapkan atributnya sendiri sebelum subclass menambah yang lain.
4. Method mana yang menentukan tampilan `print(obj)`?
   - [x] `__str__` (atau `__repr__` jika tidak ada)
   - [ ] `__print__`
   - [ ] `__init__`
   > `print` memakai `str(obj)`, yang memanggil `__str__` dan kembali ke `__repr__` jika tidak ada.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Lengkapi class `Account`. `deposit(amount)` menambah uang; `withdraw(amount)` menguranginya tetapi harus memunculkan `ValueError` jika saldo tidak cukup. Program membaca perintah sampai input habis: `deposit 100`, `withdraw 30`, atau `balance`. Cetak saldo untuk `balance`, dan `refused` ketika penarikan gagal.

```python starter
import sys


class Account:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        # tulis kodemu di sini
        pass

    def withdraw(self, amount):
        pass


acc = Account()
for line in sys.stdin:
    cmd, *rest = line.split()
    if cmd == "deposit":
        acc.deposit(int(rest[0]))
    elif cmd == "withdraw":
        try:
            acc.withdraw(int(rest[0]))
        except ValueError:
            print("refused")
    elif cmd == "balance":
        print(acc.balance)
```

```python solution
import sys


class Account:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


acc = Account()
for line in sys.stdin:
    cmd, *rest = line.split()
    if cmd == "deposit":
        acc.deposit(int(rest[0]))
    elif cmd == "withdraw":
        try:
            acc.withdraw(int(rest[0]))
        except ValueError:
            print("refused")
    elif cmd == "balance":
        print(acc.balance)
```

```tests
in:
deposit 100
withdraw 30
balance
out:
70
---
in:
withdraw 5
balance
out:
refused
0
---
in:
deposit 50
withdraw 50
balance
withdraw 1
out:
0
refused
---
in:
balance
deposit 7
deposit 8
balance
out:
0
15
```

<!-- explain -->
**Teori.** Objek menggabungkan data (`self.balance`) dengan method yang mengubahnya, sehingga aturan "tidak pernah di bawah nol" berada di satu tempat. Memunculkan exception membuat method bisa menolak tanpa menentukan cara program melaporkannya.

**Praktik.** Ubah atribut lewat `self` (`self.balance += amount`); `balance += amount` saja membuat variabel lokal dan gagal. Periksa sebelum mengurangi, agar penarikan yang ditolak tidak mengubah saldo.
<!-- /task -->

<!-- task -->
## Persegi-persegi panjang

Tulis class `Rectangle` dengan `width` dan `height`, method `area()` dan `perimeter()`, serta `__str__` yang mengembalikan `Rectangle(WxH)`. Baca persegi panjang (`lebar tinggi` per baris) sampai input habis lalu cetak masing-masing sebagai `Rectangle(WxH) area=A perimeter=P`, diurutkan menurut luas dari terbesar ke terkecil (pertahankan urutan input untuk luas yang sama).

```python starter
import sys


class Rectangle:
    # tulis kodemu di sini
    pass


shapes = [Rectangle(*map(int, line.split())) for line in sys.stdin if line.strip()]
for r in sorted(shapes, key=lambda r: r.area(), reverse=True):
    print(f"{r} area={r.area()} perimeter={r.perimeter()}")
```

```python solution
import sys


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"


shapes = [Rectangle(*map(int, line.split())) for line in sys.stdin if line.strip()]
for r in sorted(shapes, key=lambda r: r.area(), reverse=True):
    print(f"{r} area={r.area()} perimeter={r.perimeter()}")
```

```tests
in:
2 3
5 5
out:
Rectangle(5x5) area=25 perimeter=20
Rectangle(2x3) area=6 perimeter=10
---
in:
1 1
out:
Rectangle(1x1) area=1 perimeter=4
---
in:
2 6
3 4
10 1
out:
Rectangle(2x6) area=12 perimeter=16
Rectangle(3x4) area=12 perimeter=14
Rectangle(10x1) area=10 perimeter=22
```

<!-- explain -->
**Teori.** `__init__` menyimpan data, method menghitung dari data itu, dan `__str__` menentukan tampilan objek di dalam f-string. `sorted` dengan `reverse=True` bersifat stabil: kunci yang sama tetap pada urutan aslinya.

**Praktik.** Hitung `area()` dari atribut alih-alih menyimpannya, agar tidak pernah basi. Biarkan class mendeskripsikan dirinya (`__str__`) daripada memformat field-nya dari luar.
<!-- /task -->
