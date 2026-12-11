---
title: Ujian: Gaya fungsional dan iterator
---

<!-- quiz -->
1. Kapan pipeline stream berjalan?
   - [x] Ketika operasi akhir dipanggil
   - [ ] Di setiap pemanggilan map
   - [ ] Saat kompilasi
   > Stream bersifat malas.
2. Apa yang dibangun `Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount))`?
   - [ ] List berisi kota
   - [x] Map dari kota ke total nominal
   - [ ] Sebuah jumlah
   > Collector hilir mengagregasi setiap kelompok.
3. Apa itu `String::length`?
   - [ ] Sebuah field
   - [x] Method reference, seperti `s -> s.length()`
   - [ ] Konstanta
   > Method reference adalah lambda pendek.
<!-- /quiz -->

<!-- task -->
## Penjualan per kota

Setiap baris berisi `kota item nominal`. Dengan stream, simpan penjualan minimal 100, jumlahkan per kota, lalu cetak `kota total` dari total tertinggi ke terendah (A sampai Z jika seri).

```java starter
import java.util.*;
import java.util.stream.*;

public class Main {
    record Sale(String city, String item, int amount) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Sale> sales = new ArrayList<>();
        while (in.hasNext()) sales.add(new Sale(in.next(), in.next(), in.nextInt()));
        // tulis kodemu di sini
    }
}
```

```java solution
import java.util.*;
import java.util.stream.*;

public class Main {
    record Sale(String city, String item, int amount) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Sale> sales = new ArrayList<>();
        while (in.hasNext()) sales.add(new Sale(in.next(), in.next(), in.nextInt()));
        Map<String, Integer> totals = sales.stream()
            .filter(s -> s.amount() >= 100)
            .collect(Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount)));
        totals.entrySet().stream()
            .sorted(Map.Entry.<String, Integer>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()))
            .forEach(e -> System.out.println(e.getKey() + " " + e.getValue()));
    }
}
```

```tests
in:
west tea 150
east cake 90
west rice 200
east tea 300
out:
west 350
east 300
---
in:
north a 50
out:

---
in:
b x 100
a y 100
out:
a 100
b 100
```

<!-- explain -->
**Teori.** Pipeline stream menyatakan apa yang dihitung: saring, kelompokkan, jumlahkan. `groupingBy` dengan collector hilir `summingInt` membangun total per kota dalam satu langkah.

**Praktik.** Urutkan entri map dengan `comparingByValue().reversed()` dan putuskan yang seri dengan `comparingByKey()`. Menyaring lebih dulu berarti kota yang hanya punya penjualan kecil tidak pernah muncul.
<!-- /task -->

<!-- task -->
## Bilangan prima yang malas

Bangun stream bilangan prima tanpa akhir dengan `IntStream.iterate(2, n -> n + 1).filter(Main::isPrime)`. Input berisi `skip take`; cetak bilangan prima yang terpilih dipisah spasi memakai `skip`, `limit`, dan `Collectors.joining`.

```java starter
import java.util.Scanner;
import java.util.stream.*;

public class Main {
    static boolean isPrime(int n) {
        // tulis kodemu di sini
        return false;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int skip = in.nextInt(), take = in.nextInt();
        System.out.println(skip + " " + take);
    }
}
```

```java solution
import java.util.Scanner;
import java.util.stream.*;

public class Main {
    static boolean isPrime(int n) {
        if (n < 2) return false;
        for (int d = 2; (long) d * d <= n; d++) {
            if (n % d == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int skip = in.nextInt(), take = in.nextInt();
        String primes = IntStream.iterate(2, n -> n + 1)
            .filter(Main::isPrime)
            .skip(skip)
            .limit(take)
            .mapToObj(String::valueOf)
            .collect(Collectors.joining(" "));
        System.out.println(primes);
    }
}
```

```tests
in:
0 5
out:
2 3 5 7 11
---
in:
10 3
out:
31 37 41
---
in:
99 1
out:
541
```

<!-- explain -->
**Teori.** `IntStream.iterate` tanpa batas bersifat tanpa akhir, dan itu tidak masalah karena stream bersifat malas: `skip` dan `limit` hanya menarik nilai yang dibutuhkan, lalu pipeline-nya berhenti.

**Praktik.** Pembagian percobaan sampai akar kuadrat sudah cukup untuk `isPrime`. `mapToObj(String::valueOf)` mengubah angka menjadi teks agar `joining` bisa menaruh spasi di antaranya.
<!-- /task -->
