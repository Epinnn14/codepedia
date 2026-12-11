---
title: Gaya fungsional dan iterator
level: advanced
minutes: 25
summary: Lambda dan method reference, Stream API dengan map, filter, dan reduce, collector untuk mengelompokkan dan menggabungkan, Optional, serta class Iterable buatan sendiri.
---

## Stream

**Stream** adalah pipeline atas sebuah sumber (koleksi, array, rentang): langkah perantara seperti `filter`, `map`, `sorted`, dan `distinct` menggambarkan pekerjaannya, dan langkah akhir seperti `toList`, `sum`, `count`, atau `collect` menjalankannya. Stream tidak pernah mengubah sumbernya, dan bersifat malas: tidak ada yang terjadi sampai langkah akhir.

<!-- diagram: pipeline -->

```java run
import java.util.List;

public class Main {
    record Order(String customer, int total, boolean paid) {}

    public static void main(String[] args) {
        List<Order> orders = List.of(
            new Order("Ana", 120_000, true),
            new Order("Budi", 45_000, false),
            new Order("Ana", 80_000, true),
            new Order("Cici", 200_000, true));

        List<Integer> paidTotals = orders.stream().filter(Order::paid).map(Order::total).toList();
        int revenue = orders.stream().filter(Order::paid).mapToInt(Order::total).sum();
        long bigOnes = orders.stream().filter(o -> o.total() >= 100_000).count();
        List<String> names = orders.stream().map(Order::customer).distinct().sorted().toList();
        System.out.println(paidTotals + " " + revenue + " " + bigOnes + " " + names);
        System.out.println(orders.stream().anyMatch(o -> !o.paid()) + " " + orders.stream().allMatch(o -> o.total() > 0));
    }
}
```
```output
[120000, 80000, 200000] 400000 2 [Ana, Budi, Cici]
true true
```

`mapToInt` menghasilkan `IntStream` dengan helper angka (`sum`, `average`, `max`) dan tanpa boxing. `Order::paid` adalah method reference untuk `o -> o.paid()`.

## Collector

`collect` dengan sebuah `Collector` membangun hasil yang lebih kaya: `Collectors.joining` membuat string, `groupingBy` membuat map berisi kelompok, `counting` dan `summingInt` mengagregasi setiap kelompok, `partitioningBy` membagi menjadi true dan false.

```java run
import java.util.*;
import java.util.stream.*;

public class Main {
    record Sale(String city, String item, int amount) {}

    public static void main(String[] args) {
        List<Sale> sales = List.of(
            new Sale("Bandung", "tea", 120), new Sale("Medan", "cake", 80),
            new Sale("Bandung", "rice", 45), new Sale("Solo", "tea", 200));

        Map<String, Integer> byCity = sales.stream()
            .collect(Collectors.groupingBy(Sale::city, TreeMap::new, Collectors.summingInt(Sale::amount)));
        Map<String, Long> itemCounts = sales.stream()
            .collect(Collectors.groupingBy(Sale::item, TreeMap::new, Collectors.counting()));
        Map<Boolean, List<String>> big = sales.stream()
            .collect(Collectors.partitioningBy(s -> s.amount() >= 100, Collectors.mapping(Sale::item, Collectors.toList())));
        String cities = sales.stream().map(Sale::city).distinct().collect(Collectors.joining(", ", "[", "]"));
        System.out.println(byCity);
        System.out.println(itemCounts);
        System.out.println(big);
        System.out.println(cities);
    }
}
```
```output
{Bandung=165, Medan=80, Solo=200}
{cake=1, rice=1, tea=2}
{false=[cake, rice], true=[tea, tea]}
[Bandung, Medan, Solo]
```

## reduce dan Optional

`reduce` melipat stream menjadi satu nilai. Tanpa nilai awal ia mengembalikan `Optional`, karena stream kosong tidak punya jawaban; `max`, `min`, dan `findFirst` melakukan hal yang sama.

```java run
import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = List.of(4, 8, 15, 16, 23, 42);
        int product = nums.stream().limit(3).reduce(1, (a, b) -> a * b);
        Optional<Integer> largest = nums.stream().reduce(Integer::max);
        Optional<Integer> none = Stream.<Integer>empty().reduce(Integer::max);
        System.out.println(product + " " + largest.orElse(-1) + " " + none.orElse(-1) + " " + none.isPresent());

        Optional<String> firstLong = Stream.of("go", "java", "kotlin").filter(s -> s.length() > 4).findFirst();
        System.out.println(firstLong.map(String::toUpperCase).orElse("none"));
        System.out.println(IntStream.rangeClosed(1, 5).map(i -> i * i).boxed().toList());
    }
}
```
```output
480 42 -1 false
KOTLIN
[1, 4, 9, 16, 25]
```

## Iterator dan barisan yang malas

Class apa pun yang mengimplementasikan `Iterable<T>` bisa dipakai di enhanced `for`; ia hanya butuh method `iterator()` yang mengembalikan `Iterator` dengan `hasNext` dan `next`. `Stream.iterate` dan `Stream.generate` membuat stream **tanpa akhir** yang dipotong oleh `limit` atau `takeWhile`.

```java run
import java.util.Iterator;
import java.util.stream.Stream;

public class Main {
    record Range(int from, int to, int step) implements Iterable<Integer> {
        public Iterator<Integer> iterator() {
            return new Iterator<>() {
                private int next = from;
                public boolean hasNext() { return next < to; }
                public void remove() { throw new UnsupportedOperationException(); } // needed in the browser build only
                public Integer next() {
                    int v = next;
                    next += step;
                    return v;
                }
            };
        }
    }

    public static void main(String[] args) {
        for (int n : new Range(0, 20, 5)) System.out.print(n + " ");
        System.out.println();
        System.out.println(Stream.iterate(new long[] {0, 1}, p -> new long[] {p[1], p[0] + p[1]})
            .map(p -> p[0]).limit(10).toList());
        System.out.println(Stream.iterate(1, n -> n * 2).takeWhile(n -> n < 100).toList());
    }
}
```
```output
0 5 10 15 
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[1, 2, 4, 8, 16, 32, 64]
```

<!-- quiz -->
1. Kapan pipeline stream benar-benar berjalan?
   - [ ] Di setiap langkah perantara
   - [x] Ketika operasi akhir dipanggil
   - [ ] Tidak pernah
   > Stream bersifat malas.
2. Apakah `list.stream().map(…)` mengubah `list`?
   - [ ] Ya
   - [x] Tidak, ia menghasilkan nilai baru
   - [ ] Hanya untuk ArrayList
   > Kumpulkan hasilnya dengan toList().
3. Mengapa `reduce(Integer::max)` mengembalikan Optional?
   - [x] Stream kosong tidak punya maksimum
   - [ ] Agar cepat
   - [ ] Integer bisa null
   > Berikan nilai awal untuk mendapat hasil biasa.
4. Apa yang dibutuhkan sebuah class agar bisa dipakai di enhanced `for`?
   - [ ] Mewarisi ArrayList
   - [x] Mengimplementasikan Iterable
   - [ ] Method size()
   > iterator()-nya menyediakan nilainya.
<!-- /quiz -->
