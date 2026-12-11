---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Apa yang disediakan method `default` di sebuah interface?
   - [x] Isi yang didapat setiap pengimplementasi kecuali ia meng-override-nya
   - [ ] Constructor
   - [ ] Field static
   > Interface bisa berkembang tanpa merusak pengimplementasinya.
2. Apa yang diizinkan `<T extends Comparable<T>>` di dalam method?
   - [x] Memanggil compareTo pada nilai T
   - [ ] Membuat objek T baru
   - [ ] Tidak ada
   > Batasannya menjamin method itu ada.
3. Mengapa mengembalikan `Optional<T>` dari `pop()`?
   - [x] Untuk menunjukkan di tipe bahwa stack bisa kosong
   - [ ] Agar cepat
   - [ ] Generic mewajibkannya
   > Pemanggil menanganinya dengan orElse.
<!-- /quiz -->

<!-- task -->
## Stack generic

Implementasikan `class Stack<T>` dengan `push(T)`, `Optional<T> pop()`, `Optional<T> peek()`, dan `int size()`. Perintah: `push x`, `pop`, `peek`, `size`. Cetak hasil setiap perintah kecuali `push`, dengan `empty` ketika pop atau peek tidak menemukan apa pun.

```java starter
import java.util.*;

public class Main {
    static class Stack<T> {
        // tulis kodemu di sini
        void push(T item) {}
        Optional<T> pop() { return Optional.empty(); }
        Optional<T> peek() { return Optional.empty(); }
        int size() { return 0; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Stack<String> stack = new Stack<>();
        while (in.hasNext()) {
            switch (in.next()) {
                case "push" -> stack.push(in.next());
                case "pop" -> System.out.println(stack.pop().orElse("empty"));
                case "peek" -> System.out.println(stack.peek().orElse("empty"));
                default -> System.out.println(stack.size());
            }
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class Stack<T> {
        private final List<T> items = new ArrayList<>();
        void push(T item) { items.add(item); }
        Optional<T> pop() { return items.isEmpty() ? Optional.empty() : Optional.of(items.remove(items.size() - 1)); }
        Optional<T> peek() { return items.isEmpty() ? Optional.empty() : Optional.of(items.get(items.size() - 1)); }
        int size() { return items.size(); }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Stack<String> stack = new Stack<>();
        while (in.hasNext()) {
            switch (in.next()) {
                case "push" -> stack.push(in.next());
                case "pop" -> System.out.println(stack.pop().orElse("empty"));
                case "peek" -> System.out.println(stack.peek().orElse("empty"));
                default -> System.out.println(stack.size());
            }
        }
    }
}
```

```tests
in:
push a
push b
peek
pop
size
out:
b
b
1
---
in:
pop
peek
size
out:
empty
empty
0
---
in:
push x
pop
pop
out:
x
empty
```

<!-- explain -->
**Teori.** `Stack<T>` ditulis sekali untuk setiap tipe elemen; `new Stack<String>()` menetapkan `T`, sehingga mendorong `Integer` tidak akan terkompilasi. `Optional` memasukkan "mungkin kosong" ke dalam tipe kembali.

**Praktik.** Serahkan ke `ArrayList` privat: puncak stack adalah elemen terakhir. Periksa `isEmpty()` sebelum menghapus agar tidak ada exception yang dilempar.
<!-- /task -->

<!-- task -->
## Pembayaran sealed

Definisikan `sealed interface Payment` dengan record `Cash(long amount)`, `Card(long amount, String last4)`, dan `Transfer(long amount, String bank)`, serta method interface `long fee()`: cash 0, card 2% dibulatkan ke bawah, transfer 2500. Barisnya `cash 50000`, `card 120000 4242`, atau `transfer 75000 BCA`. Cetak deskripsi dengan pattern switch (`cash 50000 fee 0`, `card ****4242 120000 fee 2400`, `transfer BCA 75000 fee 2500`), lalu `fees <total>`.

```java starter
import java.util.*;

public class Main {
    // tulis kodemu di sini

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        long fees = 0;
        while (in.hasNextLine()) {
            String[] p = in.nextLine().split(" ");
            System.out.println(String.join("/", p));
        }
        System.out.println("fees " + fees);
    }
}
```

```java solution
import java.util.*;

public class Main {
    sealed interface Payment permits Cash, Card, Transfer {
        long fee();
    }
    record Cash(long amount) implements Payment {
        public long fee() { return 0; }
    }
    record Card(long amount, String last4) implements Payment {
        public long fee() { return amount * 2 / 100; }
    }
    record Transfer(long amount, String bank) implements Payment {
        public long fee() { return 2500; }
    }

    static Payment parse(String[] p) {
        long amount = Long.parseLong(p[1]);
        return switch (p[0]) {
            case "cash" -> new Cash(amount);
            case "card" -> new Card(amount, p[2]);
            default -> new Transfer(amount, p[2]);
        };
    }

    static String describe(Payment pay) {
        return switch (pay) {
            case Cash c -> "cash " + c.amount();
            case Card c -> "card ****" + c.last4() + " " + c.amount();
            case Transfer t -> "transfer " + t.bank() + " " + t.amount();
        } + " fee " + pay.fee();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        long fees = 0;
        while (in.hasNextLine()) {
            Payment pay = parse(in.nextLine().split(" "));
            System.out.println(describe(pay));
            fees += pay.fee();
        }
        System.out.println("fees " + fees);
    }
}
```

```tests
in:
cash 50000
out:
cash 50000 fee 0
fees 0
---
in:
card 120000 4242
transfer 75000 BCA
out:
card ****4242 120000 fee 2400
transfer BCA 75000 fee 2500
fees 4900
---
in:
card 99 1111
cash 1
out:
card ****1111 99 fee 1
cash 1 fee 0
fees 1
```

<!-- explain -->
**Teori.** Method interface `fee()` adalah perilaku polimorfik yang diimplementasikan setiap record; hierarki sealed memungkinkan `switch` pola mencakup setiap tipe tanpa `default`, dan menambahkan tipe pembayaran keempat akan menggagalkan build sampai `describe` menanganinya.

**Praktik.** Method record yang mengimplementasikan interface harus `public`. `amount * 2 / 100` mengalikan lebih dulu agar pembagian bilangan bulat membulatkan ke bawah di akhir.
<!-- /task -->
