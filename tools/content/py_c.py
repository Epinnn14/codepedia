from gen import *
L = 'python'

exam(L, 'oop', [
  Q(('What is `self` in a method?', 'Apa itu `self` dalam sebuah method?'),
    [('The class itself', 'Class itu sendiri'), ('The object the method was called on', 'Objek tempat method itu dipanggil'), ('A reserved keyword like `this`', 'Kata kunci khusus seperti `this`')], 1,
    ('`a.deposit(5)` is `Account.deposit(a, 5)`: Python passes the object as the first parameter, named `self` by convention.', '`a.deposit(5)` sama dengan `Account.deposit(a, 5)`: Python mengoper objeknya sebagai parameter pertama, yang menurut kebiasaan dinamai `self`.')),
  Q(('When does `__init__` run?', 'Kapan `__init__` dijalankan?'),
    [('When the class is defined', 'Saat class didefinisikan'), ('When an object is created', 'Saat objek dibuat'), ('When the program ends', 'Saat program selesai')], 1,
    ('`Account("Nina")` creates the object and then calls `__init__` on it to set up its attributes.', '`Account("Nina")` membuat objek lalu memanggil `__init__` padanya untuk menyiapkan atributnya.')),
  Q(('What does `super().__init__(name)` do in a subclass?', 'Apa yang dilakukan `super().__init__(name)` di subclass?'),
    [('Creates a second object', 'Membuat objek kedua'), ('Runs the parent class setup on this object', 'Menjalankan penyiapan class induk pada objek ini'), ('Copies all methods', 'Menyalin semua method')], 1,
    ('`super()` reaches the parent class, so the parent can set its own attributes before the subclass adds more.', '`super()` menjangkau class induk, sehingga induk bisa menyiapkan atributnya sendiri sebelum subclass menambah yang lain.')),
  Q(('Which method controls what `print(obj)` shows?', 'Method mana yang menentukan tampilan `print(obj)`?'),
    [('`__str__` (or `__repr__` if there is none)', '`__str__` (atau `__repr__` jika tidak ada)'), ('`__print__`', '`__print__`'), ('`__init__`', '`__init__`')], 0,
    ('`print` uses `str(obj)`, which calls `__str__` and falls back to `__repr__`.', '`print` memakai `str(obj)`, yang memanggil `__str__` dan kembali ke `__repr__` jika tidak ada.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Complete the class `Account`. `deposit(amount)` adds money; `withdraw(amount)` removes it but must raise `ValueError` when the balance is too small. The program reads commands until the input ends: `deposit 100`, `withdraw 30` or `balance`. Print the balance for `balance`, and `refused` when a withdrawal fails.
    ''', '''
    Lengkapi class `Account`. `deposit(amount)` menambah uang; `withdraw(amount)` menguranginya tetapi harus memunculkan `ValueError` jika saldo tidak cukup. Program membaca perintah sampai input habis: `deposit 100`, `withdraw 30`, atau `balance`. Cetak saldo untuk `balance`, dan `refused` ketika penarikan gagal.
    '''),
    '''
    import sys


    class Account:
        def __init__(self):
            self.balance = 0

        def deposit(self, amount):
            @TODO@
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
    ''',
    '''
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
    ''',
    [('deposit 100\nwithdraw 30\nbalance\n', '70\n'), ('withdraw 5\nbalance\n', 'refused\n0\n'), ('deposit 50\nwithdraw 50\nbalance\nwithdraw 1\n', '0\nrefused\n'), ('balance\ndeposit 7\ndeposit 8\nbalance\n', '0\n15\n')],
    ('''
    **Theory.** An object bundles data (`self.balance`) with the methods that change it, so the rule "never below zero" lives in one place. Raising an exception lets the method refuse without deciding how the program reports it.

    **Practice.** Change the attribute through `self` (`self.balance += amount`); a plain `balance += amount` creates a local variable and fails. Check before you subtract, so a refused withdrawal leaves the balance untouched.
    ''', '''
    **Teori.** Objek menggabungkan data (`self.balance`) dengan method yang mengubahnya, sehingga aturan "tidak pernah di bawah nol" berada di satu tempat. Memunculkan exception membuat method bisa menolak tanpa menentukan cara program melaporkannya.

    **Praktik.** Ubah atribut lewat `self` (`self.balance += amount`); `balance += amount` saja membuat variabel lokal dan gagal. Periksa sebelum mengurangi, agar penarikan yang ditolak tidak mengubah saldo.
    ''')),
  T(('Rectangles', 'Persegi-persegi panjang'),
    ('''
    Write a class `Rectangle` with `width` and `height`, methods `area()` and `perimeter()`, and `__str__` returning `Rectangle(WxH)`. Read rectangles (`width height` per line) until the input ends and print each one as `Rectangle(WxH) area=A perimeter=P`, sorted by area from largest to smallest (keep input order for equal areas).
    ''', '''
    Tulis class `Rectangle` dengan `width` dan `height`, method `area()` dan `perimeter()`, serta `__str__` yang mengembalikan `Rectangle(WxH)`. Baca persegi panjang (`lebar tinggi` per baris) sampai input habis lalu cetak masing-masing sebagai `Rectangle(WxH) area=A perimeter=P`, diurutkan menurut luas dari terbesar ke terkecil (pertahankan urutan input untuk luas yang sama).
    '''),
    '''
    import sys


    class Rectangle:
        @TODO@
        pass


    shapes = [Rectangle(*map(int, line.split())) for line in sys.stdin if line.strip()]
    for r in sorted(shapes, key=lambda r: r.area(), reverse=True):
        print(f"{r} area={r.area()} perimeter={r.perimeter()}")
    ''',
    '''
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
    ''',
    [('2 3\n5 5\n', 'Rectangle(5x5) area=25 perimeter=20\nRectangle(2x3) area=6 perimeter=10\n'), ('1 1\n', 'Rectangle(1x1) area=1 perimeter=4\n'), ('2 6\n3 4\n10 1\n', 'Rectangle(2x6) area=12 perimeter=16\nRectangle(3x4) area=12 perimeter=14\nRectangle(10x1) area=10 perimeter=22\n')],
    ('''
    **Theory.** `__init__` stores the data, methods compute from it, and `__str__` decides how the object prints inside an f-string. `sorted` with `reverse=True` is stable: equal keys keep their original order.

    **Practice.** Compute `area()` from the attributes instead of storing it, so it can never be out of date. Let the class describe itself (`__str__`) rather than formatting its fields from outside.
    ''', '''
    **Teori.** `__init__` menyimpan data, method menghitung dari data itu, dan `__str__` menentukan tampilan objek di dalam f-string. `sorted` dengan `reverse=True` bersifat stabil: kunci yang sama tetap pada urutan aslinya.

    **Praktik.** Hitung `area()` dari atribut alih-alih menyimpannya, agar tidak pernah basi. Biarkan class mendeskripsikan dirinya (`__str__`) daripada memformat field-nya dari luar.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What is "duck typing"?', 'Apa itu "duck typing"?'),
    [('Checking `type(x)` before every call', 'Memeriksa `type(x)` sebelum setiap panggilan'), ('Using any object that has the needed methods, whatever its class', 'Memakai objek apa pun yang punya method yang dibutuhkan, apa pun class-nya'), ('A way to copy objects', 'Cara menyalin objek')], 1,
    ('If it has `area()`, it can be used as a shape. Python checks the method when it is called, not the class.', 'Jika punya `area()`, ia bisa dipakai sebagai bentuk. Python memeriksa method saat dipanggil, bukan class-nya.')),
  Q(('What happens when you create an object from an ABC with an unimplemented `@abstractmethod`?', 'Apa yang terjadi saat membuat objek dari ABC dengan `@abstractmethod` yang belum diimplementasi?'),
    [('It works, the method returns `None`', 'Berhasil, method-nya mengembalikan `None`'), ('`TypeError`: cannot instantiate', '`TypeError`: tidak bisa dibuat objeknya'), ('A warning only', 'Hanya peringatan')], 1,
    ('Abstract base classes refuse to create objects until every abstract method is implemented.', 'Abstract base class menolak membuat objek sampai setiap method abstrak diimplementasi.')),
  Q(('What does a `typing.Protocol` give you?', 'Apa yang diberikan `typing.Protocol`?'),
    [('A runtime check on every call', 'Pemeriksaan saat program berjalan di setiap panggilan'), ('A structural type that checkers like mypy verify, with no inheritance needed', 'Tipe struktural yang diperiksa alat seperti mypy, tanpa perlu pewarisan'), ('Faster method calls', 'Panggilan method lebih cepat')], 1,
    ('Protocols describe the shape an object must have; static checkers confirm it, while Python itself stays duck-typed.', 'Protocol menjelaskan bentuk yang harus dimiliki objek; pemeriksa statis memastikannya, sementara Python sendiri tetap duck-typed.')),
  Q(('In `def first[T](items: list[T]) -> T`, what is `T`?', 'Pada `def first[T](items: list[T]) -> T`, apa itu `T`?'),
    [('A type variable: the result has the same type as the items', 'Variabel tipe: hasilnya bertipe sama dengan item-itemnya'), ('A class named T', 'Class bernama T'), ('A runtime parameter', 'Parameter saat program berjalan')], 0,
    ('Generics (Python 3.12 syntax) link types together for checkers; they do nothing at run time.', 'Generic (sintaks Python 3.12) menghubungkan tipe untuk pemeriksa; tidak berpengaruh saat program berjalan.')),
], [
  T(('Shapes by area', 'Bentuk menurut luas'),
    ('''
    Each input line describes a shape: `circle r`, `square s` or `rect w h` (numbers may have decimals). Complete the classes so each has `area()` and `name()`, then print each shape as `name: area` with two decimals, from the largest area to the smallest. Use `math.pi`.
    ''', '''
    Setiap baris input menjelaskan sebuah bentuk: `circle r`, `square s`, atau `rect w h` (angka bisa berdesimal). Lengkapi class-nya sehingga masing-masing punya `area()` dan `name()`, lalu cetak setiap bentuk sebagai `nama: luas` dengan dua desimal, dari luas terbesar ke terkecil. Pakai `math.pi`.
    '''),
    '''
    import math
    import sys
    from abc import ABC, abstractmethod


    class Shape(ABC):
        @abstractmethod
        def area(self) -> float: ...

        @abstractmethod
        def name(self) -> str: ...


    @TODO@


    def parse(line: str) -> Shape:
        kind, *nums = line.split()
        values = [float(x) for x in nums]
        return {"circle": Circle, "square": Square, "rect": Rect}[kind](*values)


    shapes = [parse(line) for line in sys.stdin if line.strip()]
    for s in sorted(shapes, key=lambda s: s.area(), reverse=True):
        print(f"{s.name()}: {s.area():.2f}")
    ''',
    '''
    import math
    import sys
    from abc import ABC, abstractmethod


    class Shape(ABC):
        @abstractmethod
        def area(self) -> float: ...

        @abstractmethod
        def name(self) -> str: ...


    class Circle(Shape):
        def __init__(self, r):
            self.r = r

        def area(self):
            return math.pi * self.r ** 2

        def name(self):
            return "circle"


    class Square(Shape):
        def __init__(self, s):
            self.s = s

        def area(self):
            return self.s ** 2

        def name(self):
            return "square"


    class Rect(Shape):
        def __init__(self, w, h):
            self.w, self.h = w, h

        def area(self):
            return self.w * self.h

        def name(self):
            return "rect"


    def parse(line: str) -> Shape:
        kind, *nums = line.split()
        values = [float(x) for x in nums]
        return {"circle": Circle, "square": Square, "rect": Rect}[kind](*values)


    shapes = [parse(line) for line in sys.stdin if line.strip()]
    for s in sorted(shapes, key=lambda s: s.area(), reverse=True):
        print(f"{s.name()}: {s.area():.2f}")
    ''',
    [('circle 1\nsquare 2\nrect 2 3\n', 'rect: 6.00\nsquare: 4.00\ncircle: 3.14\n'), ('square 1.5\n', 'square: 2.25\n'), ('rect 10 0.5\ncircle 2\n', 'circle: 12.57\nrect: 5.00\n')],
    ('''
    **Theory.** The abstract base class `Shape` is a contract: every subclass must provide `area()` and `name()`, otherwise creating it fails. The sorting loop only calls those two methods, so it works for any shape, including ones added later.

    **Practice.** Each class stores what it needs and implements both methods. The `parse` function maps a word to a class with a dictionary, which is cleaner than a long `if` chain and fails loudly (`KeyError`) on unknown shapes.
    ''', '''
    **Teori.** Abstract base class `Shape` adalah kontrak: setiap subclass wajib menyediakan `area()` dan `name()`, jika tidak pembuatan objeknya gagal. Loop pengurutan hanya memanggil kedua method itu, sehingga bekerja untuk bentuk apa pun, termasuk yang ditambahkan nanti.

    **Praktik.** Setiap class menyimpan yang dibutuhkannya dan mengimplementasikan kedua method. Fungsi `parse` memetakan kata ke class dengan dictionary, lebih rapi daripada rangkaian `if` yang panjang dan langsung gagal (`KeyError`) pada bentuk yang tidak dikenal.
    ''')),
  T(('A generic pair maximum', 'Maksimum generik'),
    ('''
    Write a generic function `largest[T](items: list[T], key) -> T` that returns the item with the largest `key(item)`, keeping the **first** one on ties, without using `max`. Read words on one line and print the longest word (first one on ties), then read numbers on the next line and print the one with the largest absolute value (first one on ties).
    ''', '''
    Tulis fungsi generik `largest[T](items: list[T], key) -> T` yang mengembalikan item dengan `key(item)` terbesar, mempertahankan yang **pertama** jika seri, tanpa memakai `max`. Baca kata-kata dalam satu baris lalu cetak kata terpanjang (yang pertama jika seri), lalu baca angka di baris berikutnya dan cetak angka dengan nilai mutlak terbesar (yang pertama jika seri).
    '''),
    '''
    from typing import Callable


    def largest[T](items: list[T], key: Callable[[T], float]) -> T:
        @TODO@
        return items[0]


    words = input().split()
    numbers = [int(x) for x in input().split()]
    print(largest(words, len))
    print(largest(numbers, abs))
    ''',
    '''
    from typing import Callable


    def largest[T](items: list[T], key: Callable[[T], float]) -> T:
        best = items[0]
        for item in items[1:]:
            if key(item) > key(best):
                best = item
        return best


    words = input().split()
    numbers = [int(x) for x in input().split()]
    print(largest(words, len))
    print(largest(numbers, abs))
    ''',
    [('kiwi banana fig cherry\n3 -7 5\n', 'banana\n-7\n'), ('a bb cc\n-4 4\n', 'bb\n-4\n'), ('solo\n0\n', 'solo\n0\n')],
    ('''
    **Theory.** The type parameter `T` says "the result has the same type as the items", so a checker knows `largest(words, len)` is a `str`. Passing `key` as a function makes one algorithm work for any comparison.

    **Practice.** Use a strict `>` so a later item with an equal key does not replace the first one; `>=` would return the last tie instead. Start from `items[0]` and loop over the rest.
    ''', '''
    **Teori.** Parameter tipe `T` berarti "hasilnya bertipe sama dengan item-itemnya", sehingga pemeriksa tahu `largest(words, len)` adalah `str`. Mengoper `key` sebagai fungsi membuat satu algoritma bekerja untuk perbandingan apa pun.

    **Praktik.** Pakai `>` yang ketat agar item berikutnya dengan kunci sama tidak menggantikan yang pertama; `>=` justru mengembalikan nilai seri yang terakhir. Mulai dari `items[0]` lalu loop atas sisanya.
    ''')),
])

exam(L, 'errors', [
  Q(('Which block runs only if the `try` block raised nothing?', 'Blok mana yang hanya berjalan jika blok `try` tidak memunculkan apa pun?'),
    [('`except`', '`except`'), ('`else`', '`else`'), ('`finally`', '`finally`')], 1,
    ('`else` runs on success, `finally` always runs, `except` runs on a matching error.', '`else` berjalan saat berhasil, `finally` selalu berjalan, `except` berjalan saat ada error yang cocok.')),
  Q(('Why should custom exceptions inherit from `Exception`?', 'Mengapa exception buatan sendiri sebaiknya mewarisi `Exception`?'),
    [('So `except Exception` and your own base class can catch them', 'Agar `except Exception` dan class dasar milikmu bisa menangkapnya'), ('Because Python forbids other classes', 'Karena Python melarang class lain'), ('To make them faster', 'Agar lebih cepat')], 0,
    ('Exceptions form a hierarchy; inheriting from `Exception` (not `BaseException`) puts yours where normal error handling expects them.', 'Exception membentuk hierarki; mewarisi `Exception` (bukan `BaseException`) menaruh milikmu di tempat yang diharapkan penanganan error biasa.')),
  Q(('What does `raise ValueError("bad") from e` add?', 'Apa yang ditambahkan `raise ValueError("bad") from e`?'),
    [('It hides `e`', 'Menyembunyikan `e`'), ('It records `e` as the cause, shown in the traceback', 'Mencatat `e` sebagai penyebab, ditampilkan di traceback'), ('It retries', 'Mengulang')], 1,
    ('Chaining keeps the original error visible while giving the caller a clearer message.', 'Chaining menjaga error aslinya tetap terlihat sambil memberi pesan yang lebih jelas.')),
  Q(('What is wrong with a bare `except:` around a whole program?', 'Apa salahnya `except:` polos di sekitar seluruh program?'),
    [('Nothing', 'Tidak ada'), ('It also swallows bugs and even Ctrl+C, hiding real problems', 'Ia juga menelan bug bahkan Ctrl+C, menyembunyikan masalah sebenarnya'), ('It is a syntax error', 'Error sintaks')], 1,
    ('Catch the specific exceptions you can handle and let the rest surface.', 'Tangkap exception spesifik yang bisa kamu tangani dan biarkan sisanya terlihat.')),
], [
  T(('Robust number parsing', 'Membaca angka dengan aman'),
    ('''
    Read lines until the input ends. Each line should hold a whole number. Print the sum of the valid numbers on the first line and the count of invalid lines on the second. Use `try`/`except ValueError`, not string checks. Blank lines count as invalid.
    ''', '''
    Baca baris sampai input habis. Setiap baris seharusnya berisi bilangan bulat. Cetak jumlah angka yang valid di baris pertama dan banyaknya baris tidak valid di baris kedua. Pakai `try`/`except ValueError`, bukan pemeriksaan string. Baris kosong dihitung tidak valid.
    '''),
    '''
    import sys

    total = 0
    bad = 0
    for line in sys.stdin:
        @TODO@
        pass
    print(total)
    print(bad)
    ''',
    '''
    import sys

    total = 0
    bad = 0
    for line in sys.stdin:
        try:
            total += int(line)
        except ValueError:
            bad += 1
    print(total)
    print(bad)
    ''',
    [('10\n20\nabc\n-5\n', '25\n1\n'), ('x\ny\n', '0\n2\n'), ('7\n\n3.5\n 8 \n', '15\n2\n'), ('100\n', '100\n0\n')],
    ('''
    **Theory.** `int()` raises `ValueError` for text that is not a whole number, including `3.5` and an empty line, and it ignores surrounding spaces and the newline. EAFP ("easier to ask forgiveness than permission") means trying the conversion and handling the failure.

    **Practice.** Keep the `try` block tiny: only the line that can fail. Catch `ValueError` specifically, so a real bug such as a typo in a variable name still shows up.
    ''', '''
    **Teori.** `int()` memunculkan `ValueError` untuk teks yang bukan bilangan bulat, termasuk `3.5` dan baris kosong, dan ia mengabaikan spasi di sekitarnya serta karakter baris baru. EAFP ("lebih mudah minta maaf daripada minta izin") berarti mencoba konversinya lalu menangani kegagalannya.

    **Praktik.** Buat blok `try` sekecil mungkin: hanya baris yang bisa gagal. Tangkap `ValueError` secara spesifik, agar bug sungguhan seperti salah ketik nama variabel tetap terlihat.
    ''')),
  T(('Safe calculator', 'Kalkulator aman'),
    ('''
    Each line holds `a op b` with whole numbers and `op` one of `+ - * /`. Print the result of each line (for `/` print the float result with two decimals). Instead of crashing, print `error: division by zero` for a zero divisor, `error: bad number` when a or b is not a whole number, and `error: unknown operator` for any other operator.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan `op` salah satu dari `+ - * /`. Cetak hasil setiap baris (untuk `/` cetak hasil float dengan dua desimal). Alih-alih crash, cetak `error: division by zero` untuk pembagi nol, `error: bad number` jika a atau b bukan bilangan bulat, dan `error: unknown operator` untuk operator lain.
    '''),
    '''
    import sys


    def calc(a: int, op: str, b: int):
        @TODO@
        return 0


    for line in sys.stdin:
        x, op, y = line.split()
        print(calc(int(x), op, int(y)))
    ''',
    '''
    import sys


    class UnknownOperator(Exception):
        pass


    def calc(a: int, op: str, b: int) -> str:
        if op == "+":
            return str(a + b)
        if op == "-":
            return str(a - b)
        if op == "*":
            return str(a * b)
        if op == "/":
            return f"{a / b:.2f}"
        raise UnknownOperator(op)


    for line in sys.stdin:
        x, op, y = line.split()
        try:
            print(calc(int(x), op, int(y)))
        except ZeroDivisionError:
            print("error: division by zero")
        except ValueError:
            print("error: bad number")
        except UnknownOperator:
            print("error: unknown operator")
    ''',
    [('6 * 7\n7 / 2\n', '42\n3.50\n'), ('1 / 0\n', 'error: division by zero\n'), ('two + 2\n5 % 2\n9 - 12\n', 'error: bad number\nerror: unknown operator\n-3\n'), ('10 / 4\n0 - 0\n', '2.50\n0\n')],
    ('''
    **Theory.** Different failures raise different exception types: `ZeroDivisionError` from `/`, `ValueError` from `int()`. A custom exception (`UnknownOperator`) gives your own error case a name the caller can catch. Several `except` clauses handle each case differently.

    **Practice.** Let `calc` report problems by raising, and decide how to print them in one place (the loop). Note that `int(x)` runs before `calc` is called, so the `ValueError` comes from the conversion; keep it inside the `try`.
    ''', '''
    **Teori.** Kegagalan yang berbeda memunculkan jenis exception berbeda: `ZeroDivisionError` dari `/`, `ValueError` dari `int()`. Exception buatan sendiri (`UnknownOperator`) memberi nama pada kasus error milikmu sehingga pemanggil bisa menangkapnya. Beberapa klausa `except` menangani setiap kasus secara berbeda.

    **Praktik.** Biarkan `calc` melaporkan masalah dengan memunculkan exception, lalu tentukan cara mencetaknya di satu tempat (loop-nya). Perhatikan bahwa `int(x)` dijalankan sebelum `calc` dipanggil, jadi `ValueError` berasal dari konversi; letakkan di dalam `try`.
    ''')),
])

exam(L, 'modules', [
  Q(('What is the difference between `import math` and `from math import sqrt`?', 'Apa beda `import math` dan `from math import sqrt`?'),
    [('None at all', 'Tidak ada sama sekali'), ('The first gives the module name (`math.sqrt`), the second the function name directly (`sqrt`)', 'Yang pertama memberi nama modul (`math.sqrt`), yang kedua langsung nama fungsinya (`sqrt`)'), ('The second loads faster code', 'Yang kedua memuat kode lebih cepat')], 1,
    ('Both load the whole module once; they differ only in which names appear in your file.', 'Keduanya memuat seluruh modul sekali; bedanya hanya nama mana yang muncul di filemu.')),
  Q(('What is `__name__` in a module that is imported?', 'Apa isi `__name__` di modul yang di-import?'),
    [('`"__main__"`', '`"__main__"`'), ("The module's name, such as `\"shapes\"`", 'Nama modulnya, seperti `"shapes"`'), ('`None`', '`None`')], 1,
    ('Only the file you run directly gets `"__main__"`.', 'Hanya file yang dijalankan langsung yang mendapat `"__main__"`.')),
  Q(('Which module gives you `Counter`, `defaultdict` and `deque`?', 'Modul mana yang menyediakan `Counter`, `defaultdict`, dan `deque`?'),
    [('`itertools`', '`itertools`'), ('`collections`', '`collections`'), ('`functools`', '`functools`')], 1,
    ('`collections` holds the specialised containers.', '`collections` berisi wadah-wadah khusus.')),
  Q(('Where do third-party packages usually come from?', 'Dari mana package pihak ketiga biasanya berasal?'),
    [('PyPI, installed with `pip`', 'PyPI, dipasang dengan `pip`'), ('They are always part of Python', 'Selalu bagian dari Python'), ('`import` downloads them automatically', '`import` mengunduhnya otomatis')], 0,
    ('Install into a virtual environment with `python -m pip install name`.', 'Pasang ke virtual environment dengan `python -m pip install nama`.')),
], [
  T(('Statistics', 'Statistik'),
    ('''
    Read whole numbers on one line. Using the `statistics` module, print the mean with two decimals, the median, and the mode (the smallest one if several are equally common), each on its own line.
    ''', '''
    Baca bilangan bulat dalam satu baris. Dengan modul `statistics`, cetak rata-rata dengan dua desimal, median, dan modus (yang terkecil jika beberapa sama seringnya), masing-masing di barisnya sendiri.
    '''),
    '''
    import statistics

    nums = [int(x) for x in input().split()]
    @TODO@
    ''',
    '''
    import statistics

    nums = [int(x) for x in input().split()]
    print(f"{statistics.mean(nums):.2f}")
    print(statistics.median(nums))
    print(min(statistics.multimode(nums)))
    ''',
    [('1 2 2 3 9\n', '3.40\n2\n2\n'), ('4 1 3 2\n', '2.50\n2.5\n1\n'), ('5\n', '5.00\n5\n5\n'), ('7 7 3 3 5\n', '5.00\n5\n3\n')],
    ('''
    **Theory.** The standard library already solves common problems: `statistics.mean`, `median` and `multimode` are tested and handle edge cases. `import statistics` keeps the module name visible, so readers know where each function comes from.

    **Practice.** `median` of an even count is the average of the middle two, which can be a float (`2.5`). `statistics.mode` returns the first mode it meets, so with ties use `multimode` and choose with `min`.
    ''', '''
    **Teori.** Pustaka standar sudah menyelesaikan masalah umum: `statistics.mean`, `median`, dan `multimode` sudah teruji dan menangani kasus tepian. `import statistics` menjaga nama modul tetap terlihat, sehingga pembaca tahu asal setiap fungsi.

    **Praktik.** Median dari jumlah data genap adalah rata-rata dua nilai tengah, yang bisa berupa float (`2.5`). `statistics.mode` mengembalikan modus pertama yang ditemuinya, jadi saat seri pakai `multimode` lalu pilih dengan `min`.
    ''')),
  T(('Day of the week', 'Nama hari'),
    ('''
    Read dates in the form `YYYY-MM-DD`, one per line, until the input ends. For each, print the English day of the week and the day of the year, like `Monday 229`. Use the `datetime` module.
    ''', '''
    Baca tanggal dengan bentuk `YYYY-MM-DD`, satu per baris, sampai input habis. Untuk masing-masing, cetak nama hari dalam bahasa Inggris dan urutan hari dalam tahun, seperti `Monday 229`. Pakai modul `datetime`.
    '''),
    '''
    import sys
    from datetime import date

    for line in sys.stdin:
        @TODO@
        pass
    ''',
    '''
    import sys
    from datetime import date

    for line in sys.stdin:
        d = date.fromisoformat(line.strip())
        print(d.strftime("%A"), d.timetuple().tm_yday)
    ''',
    [('2026-08-17\n', 'Monday 229\n'), ('2024-12-31\n', 'Tuesday 366\n'), ('2000-01-01\n2023-03-01\n', 'Saturday 1\nWednesday 60\n')],
    ('''
    **Theory.** `datetime.date` understands calendars, leap years included: `date.fromisoformat` parses `YYYY-MM-DD`, `strftime("%A")` gives the weekday name, and `timetuple().tm_yday` the day of the year.

    **Practice.** Computing weekdays by hand (Zeller's formula) is easy to get wrong; the module is tested. Strip the newline before parsing, because `fromisoformat` does not accept trailing whitespace.
    ''', '''
    **Teori.** `datetime.date` memahami kalender, termasuk tahun kabisat: `date.fromisoformat` mengurai `YYYY-MM-DD`, `strftime("%A")` memberi nama hari, dan `timetuple().tm_yday` urutan hari dalam tahun.

    **Praktik.** Menghitung hari secara manual (rumus Zeller) mudah salah; modulnya sudah teruji. Buang karakter baris baru sebelum mengurai, karena `fromisoformat` tidak menerima spasi di akhir.
    ''')),
])

exam(L, 'files', [
  Q(('What does opening an existing file with mode `"a"` do?', 'Apa yang terjadi saat membuka file yang sudah ada dengan mode `"a"`?'),
    [('Empties it', 'Mengosongkannya'), ('Adds new text at the end', 'Menambah teks baru di akhir'), ('Raises an error', 'Memunculkan error')], 1,
    ('`"a"` appends; `"w"` would empty the file first.', '`"a"` menambah di akhir; `"w"` akan mengosongkan file lebih dulu.')),
  Q(('Why pass `encoding="utf-8"` to `open`?', 'Mengapa memberi `encoding="utf-8"` pada `open`?'),
    [('It makes files smaller', 'Agar file lebih kecil'), ('The default encoding differs between computers', 'Encoding bawaan berbeda antarkomputer'), ('It is required for binary files', 'Wajib untuk file biner')], 1,
    ('Without it, the same program can read accented text differently on Windows and Linux.', 'Tanpanya, program yang sama bisa membaca teks beraksen secara berbeda di Windows dan Linux.')),
  Q(('What type does `json.loads("[1, 2]")` return?', 'Tipe apa yang dikembalikan `json.loads("[1, 2]")`?'),
    [('`tuple`', '`tuple`'), ('`list`', '`list`'), ('`str`', '`str`')], 1,
    ('JSON arrays become lists, objects become dicts, `null` becomes `None`.', 'Array JSON menjadi list, objek menjadi dict, `null` menjadi `None`.')),
  Q(('Why use the `csv` module instead of `line.split(",")`?', 'Mengapa memakai modul `csv` alih-alih `line.split(",")`?'),
    [('Values may contain commas inside quotes', 'Nilai bisa berisi koma di dalam tanda kutip'), ('`split` is slower', '`split` lebih lambat'), ('CSV files are binary', 'File CSV berformat biner')], 0,
    ('`"Rice, 5 kg",72000` has two fields; `split(",")` would give three.', '`"Rice, 5 kg",72000` punya dua field; `split(",")` akan memberi tiga.')),
], [
  T(('Save and reload', 'Simpan lalu muat ulang'),
    ('''
    Read lines until the input ends and write them, unchanged, to a file named `notes.txt` (UTF-8). Then open the file again and print how many lines it has, how many of them are non-empty, and the longest line (the first one on ties).
    ''', '''
    Baca baris sampai input habis lalu tulis, tanpa diubah, ke file bernama `notes.txt` (UTF-8). Lalu buka file itu lagi dan cetak berapa banyak barisnya, berapa yang tidak kosong, dan baris terpanjang (yang pertama jika seri).
    '''),
    '''
    import sys

    text = sys.stdin.read()
    @TODO@
    ''',
    '''
    import sys

    text = sys.stdin.read()
    with open("notes.txt", "w", encoding="utf-8") as f:
        f.write(text)

    with open("notes.txt", encoding="utf-8") as f:
        lines = f.read().splitlines()

    print(len(lines))
    print(sum(1 for line in lines if line.strip()))
    print(max(lines, key=len) if lines else "")
    ''',
    [('first\n\nthe longest line\nend\n', '4\n3\nthe longest line\n'), ('only\n', '1\n1\nonly\n'), ('ab\n\ncd\n', '3\n2\nab\n'), ('Café crème\n', '1\n1\nCafé crème\n')],
    ('''
    **Theory.** `with open(...)` closes the file when the block ends, which flushes the written text to disk before you read it back. Mode `"w"` creates or empties the file; reading with `splitlines()` gives the lines without their `\\n`.

    **Practice.** Write and read with the same `encoding="utf-8"`, or "Café" can come back garbled. `max(lines, key=len)` returns the first longest line, and guarding the empty case avoids `ValueError` on empty input.
    ''', '''
    **Teori.** `with open(...)` menutup file ketika blok selesai, sehingga teks yang ditulis tersimpan ke disk sebelum kamu membacanya kembali. Mode `"w"` membuat atau mengosongkan file; membaca dengan `splitlines()` memberi baris tanpa `\\n`-nya.

    **Praktik.** Tulis dan baca dengan `encoding="utf-8"` yang sama, atau "Café" bisa kembali dalam bentuk rusak. `max(lines, key=len)` mengembalikan baris terpanjang yang pertama, dan menjaga kasus kosong menghindari `ValueError` pada input kosong.
    ''')),
  T(('CSV to JSON', 'CSV ke JSON'),
    ('''
    The input is a CSV table with a header row `name,city,score`. Values may be quoted and contain commas. Print one JSON array with an object per row, with `score` as a number, using `json.dumps` with default settings.

    ```text
    input:  name,city,score              output: [{"name": "Ana", "city": "Bandung", "score": 90}]
            Ana,Bandung,90
    ```
    ''', '''
    Inputnya tabel CSV dengan baris header `name,city,score`. Nilai bisa diberi tanda kutip dan berisi koma. Cetak satu array JSON dengan satu objek per baris, dengan `score` sebagai angka, memakai `json.dumps` dengan pengaturan bawaan.

    ```text
    input:  name,city,score              output: [{"name": "Ana", "city": "Bandung", "score": 90}]
            Ana,Bandung,90
    ```
    '''),
    '''
    import csv
    import json
    import sys

    rows = list(csv.DictReader(sys.stdin))
    @TODO@
    ''',
    '''
    import csv
    import json
    import sys

    rows = list(csv.DictReader(sys.stdin))
    for row in rows:
        row["score"] = int(row["score"])
    print(json.dumps(rows))
    ''',
    [('name,city,score\nAna,Bandung,90\n', '[{"name": "Ana", "city": "Bandung", "score": 90}]\n'),
     ('name,city,score\n"Lee, Jr.",Medan,75\nBudi,"Jakarta, Pusat",80\n', '[{"name": "Lee, Jr.", "city": "Medan", "score": 75}, {"name": "Budi", "city": "Jakarta, Pusat", "score": 80}]\n'),
     ('name,city,score\n', '[]\n')],
    ('''
    **Theory.** `csv.DictReader` reads the header and turns each row into a dictionary, handling quotes and commas inside values. `json.dumps` turns lists and dicts into JSON text; numbers stay numbers only if they are numbers in Python.

    **Practice.** CSV gives every value as a string, so convert `score` with `int()` before dumping, or the JSON shows `"90"` in quotes. Both modules accept any file-like object, including `sys.stdin`.
    ''', '''
    **Teori.** `csv.DictReader` membaca header lalu mengubah setiap baris menjadi dictionary, sambil menangani tanda kutip dan koma di dalam nilai. `json.dumps` mengubah list dan dict menjadi teks JSON; angka tetap angka hanya jika di Python memang angka.

    **Praktik.** CSV memberi setiap nilai sebagai string, jadi ubah `score` dengan `int()` sebelum di-dump, atau JSON menampilkan `"90"` dengan tanda kutip. Kedua modul menerima objek mirip file apa pun, termasuk `sys.stdin`.
    ''')),
])
