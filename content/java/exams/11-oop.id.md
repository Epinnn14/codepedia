---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Apa yang dicapai `private` pada sebuah field?
   - [ ] Akses lebih cepat
   - [x] Hanya class itu sendiri yang bisa menyentuhnya
   - [ ] Ia menjadi konstanta
   > Method yang menjaga aturannya.
2. Apa yang dilakukan `super(name)` di sebuah constructor?
   - [x] Memanggil constructor class induk
   - [ ] Membuat objek induk baru
   - [ ] Tidak ada
   > Ia harus menjadi pernyataan pertama.
3. Method mana yang sebaiknya di-override bersamaan?
   - [x] `equals` dan `hashCode`
   - [ ] `toString` dan `clone`
   - [ ] `main` dan `run`
   > Objek yang sama butuh hash code yang sama.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Implementasikan class `Account` dengan saldo privat, `deposit(long)` dan `withdraw(long)` yang melempar `IllegalArgumentException` dengan `amount must be positive` untuk nominal `<= 0` dan `IllegalStateException` dengan `insufficient funds` ketika saldonya kurang, serta `getBalance()`. Input: nama pemilik, lalu baris `d n` / `w n`. Cetak `pemilik: saldo` setelah setiap perintah, atau `error: <pesan>`.

```java starter
import java.util.Scanner;

public class Main {
    static class Account {
        final String owner;
        // tulis kodemu di sini
        Account(String owner) { this.owner = owner; }
        void deposit(long n) {}
        void withdraw(long n) {}
        long getBalance() { return 0; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Account acc = new Account(in.next());
        while (in.hasNext()) {
            String cmd = in.next();
            long n = in.nextLong();
            try {
                if (cmd.equals("d")) acc.deposit(n);
                else acc.withdraw(n);
                System.out.println(acc.owner + ": " + acc.getBalance());
            } catch (IllegalArgumentException | IllegalStateException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static class Account {
        final String owner;
        private long balance;
        Account(String owner) { this.owner = owner; }

        void deposit(long n) {
            if (n <= 0) throw new IllegalArgumentException("amount must be positive");
            balance += n;
        }

        void withdraw(long n) {
            if (n <= 0) throw new IllegalArgumentException("amount must be positive");
            if (n > balance) throw new IllegalStateException("insufficient funds");
            balance -= n;
        }

        long getBalance() { return balance; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Account acc = new Account(in.next());
        while (in.hasNext()) {
            String cmd = in.next();
            long n = in.nextLong();
            try {
                if (cmd.equals("d")) acc.deposit(n);
                else acc.withdraw(n);
                System.out.println(acc.owner + ": " + acc.getBalance());
            } catch (IllegalArgumentException | IllegalStateException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```tests
in:
Nina
d 100
w 30
out:
Nina: 100
Nina: 70
---
in:
Budi
w 5
d -1
d 5
w 5
out:
error: insufficient funds
error: amount must be positive
Budi: 5
Budi: 0
---
in:
X
d 0
out:
error: amount must be positive
```

<!-- explain -->
**Teori.** Enkapsulasi: saldo bersifat privat dan hanya berubah lewat method yang memeriksa argumennya lebih dulu, sehingga objek tidak pernah mencapai keadaan yang tidak sah. Exception unchecked melaporkan pemakaian yang salah kepada pemanggil.

**Praktik.** Validasi nominal sebelum saldo agar pesannya mengikuti urutan aturannya; multi-catch (`A | B e`) menangani kedua tipe exception dalam satu blok.
<!-- /task -->

<!-- task -->
## Karyawan dan gaji

Buat abstract class `Employee(String name)` dengan `long pay()` yang abstrak, serta subclass `Salaried(name, monthly)` dan `Hourly(name, rate, hours)` dengan jam di atas 160 dibayar 1,5×. Barisnya `s nama bulanan` atau `h nama tarif jam`; cetak `nama: gaji` per karyawan dan `total: <jumlah>`.

```java starter
import java.util.*;

public class Main {
    static abstract class Employee {
        final String name;
        Employee(String name) { this.name = name; }
        abstract long pay();
    }
    // tulis kodemu di sini

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Employee> staff = new ArrayList<>();
        while (in.hasNext()) {
            String kind = in.next(), name = in.next();
        }
        System.out.println("total: " + staff.size());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static abstract class Employee {
        final String name;
        Employee(String name) { this.name = name; }
        abstract long pay();
    }

    static class Salaried extends Employee {
        private final long monthly;
        Salaried(String name, long monthly) { super(name); this.monthly = monthly; }
        @Override long pay() { return monthly; }
    }

    static class Hourly extends Employee {
        private final long rate, hours;
        Hourly(String name, long rate, long hours) { super(name); this.rate = rate; this.hours = hours; }
        @Override long pay() {
            long extra = Math.max(0, hours - 160);
            return rate * (hours - extra) + rate * extra * 3 / 2;
        }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Employee> staff = new ArrayList<>();
        while (in.hasNext()) {
            String kind = in.next(), name = in.next();
            if (kind.equals("s")) staff.add(new Salaried(name, in.nextLong()));
            else staff.add(new Hourly(name, in.nextLong(), in.nextLong()));
        }
        long total = 0;
        for (Employee e : staff) {
            System.out.println(e.name + ": " + e.pay());
            total += e.pay();
        }
        System.out.println("total: " + total);
    }
}
```

```tests
in:
s Ana 8000000
h Budi 50000 100
out:
Ana: 8000000
Budi: 5000000
total: 13000000
---
in:
h Cici 40000 170
out:
Cici: 7000000
total: 7000000
---
in:
s A 1
s B 2
h C 10 160
out:
A: 1
B: 2
C: 1600
total: 1603
```

<!-- explain -->
**Teori.** Abstract class menetapkan apa yang dimiliki setiap karyawan; setiap subclass menyediakan `pay` miliknya. `List<Employee>` menampung kedua jenis dan setiap pemanggilan menjalankan override yang tepat (polimorfisme).

**Praktik.** Panggil `super(name)` lebih dulu di setiap constructor. Kalikan 3 sebelum membagi 2 agar aritmetika bilangan bulat tidak kehilangan setengahnya.
<!-- /task -->
