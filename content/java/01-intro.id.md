---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Apa itu Java dan di mana ia berjalan, bentuk program Java, System.out.println, komentar, serta membaca error kompilasi dan exception.
---

## Apa itu Java

Java adalah bahasa berorientasi objek dengan tipe statis yang dikompilasi menjadi **bytecode** untuk Java Virtual Machine (JVM). Program yang sama yang sudah dikompilasi berjalan di mesin mana pun yang punya JVM, itulah sebabnya Java menjalankan sistem bank, aplikasi Android (lewat platform yang sama dengan Kotlin), alat big data, dan banyak sekali back end web. Bahasa ini punya garbage collection, pustaka standar yang sangat besar, dan ekosistem yang sangat matang.

Di halaman ini kodemu dikompilasi dengan `javac` lalu diubah menjadi WebAssembly oleh **TeaVM**, sehingga ia berjalan di browsermu tanpa JVM. Hampir seluruh bahasanya bekerja; beberapa bagian pustaka tidak (thread, file), dan pelajaran menyebutkannya di tempat yang penting.

<!-- diagram: how-code-runs -->

## Program pertamamu

Semua kode Java berada di dalam sebuah **class**. Program dimulai di method `public static void main(String[] args)`. `System.out.println` mencetak sebuah nilai lalu mengakhiri baris; `System.out.print` tidak mengakhirinya. Pernyataan diakhiri titik koma.

```java run
public class Main {
    public static void main(String[] args) {
        System.out.println("hello what can we build now?");
        System.out.print("no newline, ");
        System.out.println("then one");
        System.out.println("2 + 3 = " + (2 + 3));
    }
}
```
```output
hello what can we build now?
no newline, then one
2 + 3 = 5
```

- `public class Main` harus sama dengan nama file `Main.java`.
- `public` berarti terlihat di mana saja, `static` berarti method itu milik class, bukan milik objek, `void` berarti ia tidak mengembalikan apa pun.
- `+` menggabungkan teks; tanda kurung di sekitar `2 + 3` membuat penjumlahannya terjadi sebelum penggabungan, kalau tidak kamu akan mendapat `23`.

## Komentar

Komentar `//` berlaku sampai akhir baris, `/* … */` bisa mencakup beberapa baris, dan `/** … */` di atas class atau method adalah **Javadoc**, sumber pembuatan halaman dokumentasi.

## Error kompilasi

`javac` memeriksa seluruh program sebelum apa pun berjalan. Kesalahan seperti memberikan teks ke `int` dilaporkan bersama file, baris, dan deskripsinya, dan tidak ada yang dijalankan.

```java run
public class Main {
    /** Prints a greeting. */
    public static void main(String[] args) {
        System.out.println("start");
        int year = "2026"; // text is not a number
        System.out.println(year);
    }
}
```
```output
Main.java:5: error: incompatible types: java.lang.String cannot be converted to int
```

## Exception saat berjalan

Beberapa masalah baru muncul ketika program berjalan, seperti memanggil method pada `null`. Java lalu melempar **exception**: program berhenti dan mencetak jenisnya serta barisnya (`Main.java:5`). Output yang tercetak sebelumnya tetap ada.

```java run
public class Main {
    public static void main(String[] args) {
        System.out.println("start");
        String name = null;
        System.out.println(name.length());
    }
}
```
```output
start
Exception in thread "main" java.lang.NullPointerException
	at Main.main(Main.java:5)
```

## Menjalankan Java di komputermu

Pasang JDK (misalnya Eclipse Temurin 21 atau 25). Satu file langsung berjalan dengan `java Main.java`. Untuk program yang lebih besar, `javac Main.java` mengompilasi menjadi `Main.class` dan `java Main` menjalankannya; proyek sungguhan memakai build tool seperti **Gradle** atau **Maven** dan editor seperti IntelliJ IDEA atau VS Code dengan ekstensi Java.

<!-- quiz -->
1. Di mana program Java dimulai?
   - [ ] Di baris pertama file
   - [x] Di `public static void main(String[] args)`
   - [ ] Di constructor
   > JVM memanggil `main` dari class yang kamu jalankan.
2. Apa yang dicetak `System.out.println("1" + 2 + 3)`?
   - [ ] `6`
   - [x] `123`
   - [ ] `15`
   > Begitu ada string, `+` menggabungkan dari kiri ke kanan.
3. Untuk apa komentar `/** … */`?
   - [ ] Menonaktifkan kode
   - [x] Dokumentasi Javadoc
   - [ ] Pengaturan compiler
   > Alat mengubahnya menjadi dokumentasi HTML.
4. Kapan error kompilasi muncul?
   - [x] Sebelum apa pun berjalan
   - [ ] Hanya ketika baris itu berjalan
   - [ ] Tidak pernah di Java
   > javac memeriksa seluruh program lebih dulu.
<!-- /quiz -->
