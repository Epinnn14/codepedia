---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Class dengan field, constructor, dan method, enkapsulasi dengan private, this, anggota static, pewarisan dengan extends dan super, meng-override toString dan equals, serta record.
---

## Class dan objek

**Class** menggambarkan suatu jenis objek: **field**-nya (data) dan **method**-nya (perilaku). `new` membuat sebuah **objek** (instance) dan menjalankan **constructor**, yang menyiapkan field-nya. Di dalam class, `this` merujuk ke objek saat ini.

<!-- diagram: class-instances -->

```java run
public class Main {
    static class Account {
        private final String owner;
        private long balance;

        Account(String owner, long balance) {
            if (balance < 0) throw new IllegalArgumentException("balance cannot be negative");
            this.owner = owner;
            this.balance = balance;
        }

        void deposit(long amount) {
            if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
            balance += amount;
        }

        long getBalance() { return balance; }
        String getOwner() { return owner; }
    }

    public static void main(String[] args) {
        Account a = new Account("Nina", 50_000);
        Account b = new Account("Budi", 0);
        a.deposit(25_000);
        System.out.println(a.getOwner() + " " + a.getBalance() + ", " + b.getOwner() + " " + b.getBalance());
    }
}
```
```output
Nina 75000, Budi 0
```

- **Enkapsulasi**: field bersifat `private`, sehingga kode lain harus lewat method yang menegakkan aturannya (tidak ada saldo negatif).
- Field `final` harus diisi di constructor dan tidak pernah berubah setelahnya.
- `static class Account` menyarangkan class di dalam `Main` agar contohnya tetap satu file; di sebuah proyek, setiap class publik punya filenya sendiri.

## Anggota static

Field atau method `static` milik class itu sendiri, dipakai bersama oleh semua objek: penghitung, konstanta, method pabrik seperti `Temperature.fromFahrenheit`.

```java run
public class Main {
    static class Temperature {
        static int created = 0;
        private final double celsius;

        private Temperature(double celsius) {
            this.celsius = celsius;
            created++;
        }

        static Temperature fromCelsius(double c) { return new Temperature(c); }
        static Temperature fromFahrenheit(double f) { return new Temperature((f - 32) * 5 / 9); }

        @Override
        public String toString() { return String.format("%.1f°C", celsius); }
    }

    public static void main(String[] args) {
        Temperature a = Temperature.fromCelsius(30);
        Temperature b = Temperature.fromFahrenheit(98.6);
        System.out.println(a + " " + b + " created " + Temperature.created);
    }
}
```
```output
30.0°C 37.0°C created 2
```

`toString()` menentukan cara sebuah objek dicetak; `@Override` meminta compiler memastikan bahwa sebuah method memang menggantikan method warisan, sehingga salah ketik seperti `tostring` tertangkap.

## Pewarisan

`class Dog extends Animal` mewarisi field dan method dari Animal. `super(…)` memanggil constructor induknya dan `super.method()` versi method milik induk. Variabel bertipe `Animal` bisa menampung subclass apa pun, dan pemanggilan diteruskan ke override milik subclass (**polimorfisme**). Java hanya mengizinkan satu class induk; utamakan komposisi ketika hubungan "adalah" sebenarnya tidak berlaku.

```java run
import java.util.List;

public class Main {
    static abstract class Shape {
        private final String name;
        Shape(String name) { this.name = name; }
        abstract double area();
        String describe() { return String.format("%s with area %.2f", name, area()); }
    }

    static class Circle extends Shape {
        private final double r;
        Circle(double r) { super("circle"); this.r = r; }
        @Override double area() { return Math.PI * r * r; }
    }

    static class Square extends Shape {
        private final double side;
        Square(double side) { super("square"); this.side = side; }
        @Override double area() { return side * side; }
        @Override String describe() { return super.describe() + " (side " + side + ")"; }
    }

    public static void main(String[] args) {
        List<Shape> shapes = List.of(new Circle(1), new Square(3));
        for (Shape s : shapes) System.out.println(s.describe());
    }
}
```
```output
circle with area 3.14
square with area 9.00 (side 3.0)
```

Class `abstract` tidak bisa dibuat dengan `new` dan boleh mendeklarasikan method `abstract` yang wajib diimplementasikan setiap subclass.

## equals, hashCode, dan record

Secara bawaan `equals` membandingkan identitas. Class yang objeknya merupakan nilai (sebuah titik, sejumlah uang) sebaiknya meng-override `equals` dan `hashCode` bersamaan. **Record** melakukan semua ini untukmu dan merupakan pilihan modern untuk data biasa.

```java run
import java.util.Objects;

public class Main {
    static final class Money {
        private final long amount;
        private final String currency;

        Money(long amount, String currency) {
            this.amount = amount;
            this.currency = currency;
        }

        @Override
        public boolean equals(Object o) {
            return o instanceof Money m && m.amount == amount && m.currency.equals(currency);
        }

        @Override
        public int hashCode() { return Objects.hash(amount, currency); }

        @Override
        public String toString() { return currency + " " + amount; }
    }

    record Point(int x, int y) {
        Point {
            if (x < 0 || y < 0) throw new IllegalArgumentException("negative coordinate");
        }
        double distance() { return Math.sqrt(x * x + y * y); }
    }

    public static void main(String[] args) {
        System.out.println(new Money(500, "IDR").equals(new Money(500, "IDR")) + " " + new Money(500, "IDR"));
        Point p = new Point(3, 4);
        System.out.println(p + " " + p.distance() + " " + p.equals(new Point(3, 4)));
    }
}
```
```output
true IDR 500
Point[x=3, y=4] 5.0 true
```

**Compact constructor** milik record (`Point { … }`) memvalidasi nilainya sebelum field diisi. Record juga boleh punya method, seperti `distance()`.

<!-- quiz -->
1. Mengapa membuat field `private`?
   - [ ] Kecepatan
   - [x] Agar hanya method class itu yang bisa mengubahnya dan menegakkan aturannya
   - [ ] Diwajibkan
   > Inilah enkapsulasi.
2. Apa yang dilakukan `@Override`?
   - [ ] Membuat method lebih cepat
   - [x] Meminta compiler memeriksa bahwa method itu menggantikan method warisan
   - [ ] Menyembunyikan method induk saat berjalan
   > Salah ketik di override menjadi error kompilasi.
3. Berapa class yang bisa diwarisi sebuah class Java?
   - [x] Satu
   - [ ] Berapa pun
   - [ ] Dua
   > Interface memungkinkan mengimplementasikan beberapa tipe.
4. Apa yang harus menyertai override `equals`?
   - [ ] `toString`
   - [x] `hashCode`
   - [ ] `clone`
   > Objek yang sama harus punya hash code yang sama.
<!-- /quiz -->
