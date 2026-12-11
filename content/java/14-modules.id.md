---
title: Modul dan pustaka standar
level: intermediate
minutes: 25
summary: Package dan import, tingkat akses, membangun dengan Maven dan Gradle, dependensi, sekilas tentang sistem modul, dan tur pustaka standar.
---

## Package

Kode Java diorganisasi dalam **package**: path folder seperti `com/example/shop/cart` sesuai dengan `package com.example.shop.cart;` di awal setiap file di dalamnya. `import` membawa nama dari package lain, sehingga kamu bisa menulis `List` alih-alih `java.util.List`. Semua yang ada di `java.lang` (String, Math, Integer…) diimpor otomatis.

```text
src/main/java/com/example/shop/
├── App.java              package com.example.shop;
└── cart/
    ├── Cart.java         package com.example.shop.cart;  (public class)
    └── TaxRules.java     package-private helper
```

```java
// cart/Cart.java
package com.example.shop.cart;

import java.util.ArrayList;
import java.util.List;

public class Cart {
    private final List<Integer> prices = new ArrayList<>();

    public void add(int price) { prices.add(price); }

    public int total() {
        int sub = prices.stream().mapToInt(Integer::intValue).sum();
        return TaxRules.withTax(sub);
    }
}

// cart/TaxRules.java: no "public", so only code in this package can use it
class TaxRules {
    static int withTax(int amount) { return (int) Math.round(amount * 1.11); }
}
```

## Tingkat akses

| Modifier | Terlihat oleh |
| --- | --- |
| `public` | semua orang |
| `protected` | package itu dan subclass |
| (tanpa modifier, "package-private") | hanya package yang sama |
| `private` | hanya class yang sama |

Jaga semuanya seprivat mungkin; jadikan publik hanya yang benar-benar dibutuhkan package lain.

## Build tool dan dependensi

Proyek sungguhan memakai **Maven** (`pom.xml`) atau **Gradle** (`build.gradle.kts`) untuk mengompilasi, menguji, dan mengemas kode, serta mengunduh pustaka dari Maven Central. Sebuah dependensi ditulis satu baris berisi group, artifact, dan versinya.

```kotlin
// build.gradle.kts
plugins { application }

repositories { mavenCentral() }

dependencies {
    implementation("com.google.code.gson:gson:2.11.0")
    testImplementation("org.junit.jupiter:junit-jupiter:5.11.0")
}

application { mainClass = "com.example.shop.App" }
```

`./gradlew run` membangun dan menjalankan aplikasinya, `./gradlew test` menjalankan tes. Dengan Maven: `mvn package`, `mvn test`.

**Sistem modul** (Java 9+) menambahkan `module-info.java`, tempat sebuah modul menyatakan package mana yang di-`exports` dan modul mana yang di-`requires`. Pustaka dan aplikasi besar memakainya; proyek kecil boleh mengabaikannya.

## Pustaka standar

JDK sudah mencakup banyak hal tanpa dependensi apa pun:

| Package | Untuk |
| --- | --- |
| `java.util` | koleksi, `Optional`, `Scanner`, `Random` |
| `java.util.stream`, `java.util.function` | stream dan functional interface |
| `java.time` | tanggal, waktu, durasi, zona waktu |
| `java.math` | `BigDecimal`, `BigInteger` |
| `java.io`, `java.nio.file` | stream dan file |
| `java.net.http` | klien HTTP |
| `java.util.concurrent` | thread pool, future, koleksi konkuren |

```java run
import java.math.BigDecimal;
import java.math.BigInteger;
import java.math.RoundingMode;
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.Period;
import java.util.Random;

public class Main {
    public static void main(String[] args) {
        LocalDate day = LocalDate.of(2026, 8, 17);
        System.out.println(day + " " + day.getDayOfWeek() + " " + day.plusDays(30));
        System.out.println(Period.between(LocalDate.of(2000, 1, 15), day).getYears() + " years");
        System.out.println(day.getDayOfWeek() == DayOfWeek.MONDAY);

        BigDecimal price = new BigDecimal("19.99");
        BigDecimal total = price.multiply(new BigDecimal("3")).setScale(2, RoundingMode.HALF_UP);
        System.out.println(total + " " + new BigDecimal("0.1").add(new BigDecimal("0.2")));
        System.out.println(BigInteger.TWO.pow(100));

        Random a = new Random(42), b = new Random(42);
        System.out.println(a.nextInt(100) == b.nextInt(100) && a.nextInt(100) == b.nextInt(100));
    }
}
```
```output
2026-08-17 MONDAY 2026-09-16
26 years
true
59.97 0.3
1267650600228229401496703205376
false
```

`java.time` menggantikan class lama `Date` dan `Calendar`: tipenya tidak bisa diubah dan dinamai sesuai artinya (`LocalDate`, `LocalDateTime`, `ZonedDateTime`, `Duration`). `BigDecimal` melakukan aritmetika desimal yang tepat untuk uang. `Random` dengan seed tetap mengulang angka yang sama, berguna untuk tes.

<!-- quiz -->
1. Apa yang dilakukan `import java.util.List;`?
   - [ ] Menyalin kode sumber List
   - [x] Membuatmu bisa menulis `List` alih-alih `java.util.List`
   - [ ] Mengunduh pustaka
   > Import hanya soal nama.
2. Siapa yang bisa memakai class yang dideklarasikan tanpa modifier akses?
   - [ ] Semua orang
   - [x] Hanya kode di package yang sama
   - [ ] Hanya subclass
   > Ini package-private.
3. Dari mana Gradle dan Maven mendapatkan pustaka?
   - [x] Maven Central dan repository lain
   - [ ] JDK
   - [ ] Hanya GitHub
   > Setiap dependensi menyebut group, artifact, dan versi.
4. Class mana yang tepat untuk aritmetika uang yang persis?
   - [ ] `double`
   - [x] `BigDecimal`
   - [ ] `float`
   > Floating point biner tidak bisa merepresentasikan 0.1 dengan tepat.
<!-- /quiz -->
