---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Interface dengan default method, mengimplementasikan beberapa interface, sealed interface dengan record, class dan method generic, parameter tipe yang dibatasi, dan wildcard.
---

## Interface

`interface` adalah kontrak: daftar signature method yang dijanjikan sebuah class untuk disediakan dengan `implements`. Sebuah class bisa mengimplementasikan **banyak** interface. Interface juga boleh berisi method `default` dengan isi, yang didapat setiap pengimplementasinya secara gratis, serta method helper `static`.

```java run
import java.util.List;

public class Main {
    interface Shape {
        double area();
        default String describe() { return "shape with area " + String.format("%.2f", area()); }
    }

    interface Named {
        String name();
    }

    record Rect(double w, double h) implements Shape, Named {
        public double area() { return w * h; }
        public String name() { return "rectangle"; }
    }

    record Circle(double r) implements Shape {
        public double area() { return Math.PI * r * r; }
        @Override public String describe() { return "circle with area " + String.format("%.2f", area()); }
    }

    public static void main(String[] args) {
        List<Shape> shapes = List.of(new Rect(2, 3), new Circle(1));
        double total = 0;
        for (Shape s : shapes) {
            System.out.println(s instanceof Named n ? n.name() + ": " + s.describe() : s.describe());
            total += s.area();
        }
        System.out.printf("total %.2f%n", total);
    }
}
```
```output
rectangle: shape with area 6.00
circle with area 3.14
total 9.14
```

`Rect` memakai `describe` bawaan yang didapatnya secara gratis, sedangkan `Circle` meng-override-nya. `s instanceof Named n` memeriksa interface kedua.

## Sealed interface

Interface `sealed` mendaftar dengan tepat tipe mana yang boleh mengimplementasikannya. Dipadukan dengan record dan `switch`, compiler tahu setiap kemungkinan case dan protes jika ada yang terlewat, tanpa `default`.

```java run
public class Main {
    sealed interface Payment permits Cash, Card, Transfer {}
    record Cash(long amount) implements Payment {}
    record Card(long amount, String last4) implements Payment {}
    record Transfer(long amount, String bank) implements Payment {}

    static String receipt(Payment p) {
        return switch (p) {
            case Cash c -> "cash " + c.amount();
            case Card c -> "card ****" + c.last4() + " " + c.amount();
            case Transfer t -> "transfer via " + t.bank() + " " + t.amount();
        };
    }

    public static void main(String[] args) {
        Payment[] payments = {new Cash(50_000), new Card(120_000, "4242"), new Transfer(75_000, "BCA")};
        for (Payment p : payments) System.out.println(receipt(p));
    }
}
```
```output
cash 50000
card ****4242 120000
transfer via BCA 75000
```

## Generic

**Parameter tipe** `<T>` memungkinkan class atau method bekerja dengan tipe apa pun sambil tetap aman tipe: `Box<String>` hanya menampung string, dan compiler tidak menyisipkan cast yang bisa salah. Method generic menaruh parameternya sebelum tipe kembali: `static <T> T first(List<T> list)`.

```java run
import java.util.*;

public class Main {
    static class Stack<T> {
        private final List<T> items = new ArrayList<>();
        void push(T item) { items.add(item); }
        Optional<T> pop() {
            return items.isEmpty() ? Optional.empty() : Optional.of(items.remove(items.size() - 1));
        }
        int size() { return items.size(); }
    }

    static <T> T firstOr(List<T> list, T fallback) {
        return list.isEmpty() ? fallback : list.get(0);
    }

    public static void main(String[] args) {
        Stack<String> stack = new Stack<>();
        stack.push("a");
        stack.push("b");
        System.out.println(stack.pop().orElse("empty") + " " + stack.size());
        System.out.println(stack.pop().orElse("empty") + " " + stack.pop().orElse("empty"));
        System.out.println(firstOr(List.of(3, 4), 0) + " " + firstOr(List.<String>of(), "none"));
    }
}
```
```output
b 1
a empty
3 none
```

`Optional<T>` menyatakan "mungkin ada nilai" di dalam tipe, alih-alih mengembalikan `null`; `orElse`, `map`, dan `isPresent` menangani kedua kasus.

## Batasan dan wildcard

`<T extends Comparable<T>>` membatasi `T` pada tipe yang bisa dibandingkan, sehingga method boleh memanggil `compareTo`. Di parameter, wildcard `List<? extends Number>` menerima list bertipe angka apa pun untuk dibaca; `List<? super Integer>` menerima list yang bisa ditambahi integer. Pegangannya adalah **PECS**: producer `extends`, consumer `super`.

```java run
import java.util.*;

public class Main {
    static <T extends Comparable<T>> T max(List<T> items) {
        T best = items.get(0);
        for (T item : items) {
            if (item.compareTo(best) > 0) best = item;
        }
        return best;
    }

    static double sum(List<? extends Number> numbers) {
        double total = 0;
        for (Number n : numbers) total += n.doubleValue();
        return total;
    }

    static void addSquares(List<? super Integer> out, int n) {
        for (int i = 1; i <= n; i++) out.add(i * i);
    }

    public static void main(String[] args) {
        System.out.println(max(List.of(3, 9, 4)) + " " + max(List.of("kiwi", "apple")));
        System.out.println(sum(List.of(1, 2, 3)) + " " + sum(List.of(0.5, 0.25)));
        List<Number> numbers = new ArrayList<>();
        addSquares(numbers, 4);
        System.out.println(numbers);
    }
}
```
```output
9 kiwi
6.0 0.75
[1, 4, 9, 16]
```

<!-- quiz -->
1. Berapa interface yang bisa diimplementasikan sebuah class?
   - [ ] Satu
   - [x] Berapa pun
   - [ ] Tidak ada
   > Hanya satu class yang bisa diwarisi.
2. Apa yang dimungkinkan interface `sealed` bagi compiler?
   - [ ] Berjalan lebih cepat
   - [x] Memeriksa bahwa switch mencakup setiap tipe yang diizinkan
   - [ ] Menyembunyikan method
   > Tidak perlu case default.
3. Apa arti `<T extends Comparable<T>>`?
   - [ ] T harus subclass dari Comparable
   - [x] T harus bisa dibandingkan dengan dirinya sendiri, sehingga compareTo bisa dipanggil
   - [ ] T tipe apa saja
   > Batasan membuka method dari tipe batasnya.
4. Untuk apa `Optional<T>`?
   - [ ] Parameter opsional
   - [x] Nilai kembali yang mungkin tidak ada, alih-alih null
   - [ ] Lazy loading
   > Ia membuat "mungkin" terlihat di tipe.
<!-- /quiz -->
