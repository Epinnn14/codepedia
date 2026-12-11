---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: Mendeklarasikan variabel, delapan tipe primitif, String dan tipe referensi lain, var, konstanta final, casting, dan mengurai angka dari teks.
---

## Mendeklarasikan variabel

Variabel punya tipe, ditulis sebelum namanya: `int count = 3;`. Tipenya tidak pernah berubah. Variabel lokal harus diberi nilai sebelum dibaca; compiler menolak membaca variabel yang belum diisi. `var` membuat compiler menyimpulkan tipe dari nilainya (tipenya tetap tidak berubah).

```java run
public class Main {
    public static void main(String[] args) {
        int count = 3;
        count = count + 1;
        String city = "Bandung";
        var price = 12_500.0; // inferred: double
        boolean open = true;
        char grade = 'A';
        System.out.println(count + " " + city + " " + price + " " + open + " " + grade);
    }
}
```
```output
4 Bandung 12500.0 true A
```

## Tipe primitif dan tipe referensi

Java punya delapan tipe **primitif** yang menyimpan nilai biasa:

| Tipe | Isi |
| --- | --- |
| `int` | bilangan bulat, sekitar ±2,1 miliar |
| `long` | bilangan bulat yang lebih besar (tulis `10_000_000_000L`) |
| `double` | bilangan dengan pecahan (64 bit) |
| `float`, `short`, `byte` | ukuran yang lebih kecil, jarang dibutuhkan |
| `boolean` | `true` atau `false` |
| `char` | satu karakter UTF-16, dalam tanda kutip tunggal |

Selain itu semuanya **tipe referensi**: `String`, array, list, class buatanmu sendiri. Variabel referensi bisa bernilai `null`, artinya tidak merujuk ke apa pun.

```java run
public class Main {
    public static void main(String[] args) {
        int max = Integer.MAX_VALUE;
        System.out.println(max + " " + (max + 1));
        long big = 10_000_000_000L;
        System.out.println(big * 3);
        double d = 7.0 / 2;
        System.out.println(d + " " + (7 / 2));
        String nothing = null;
        System.out.println(nothing == null);
    }
}
```
```output
2147483647 -2147483648
30000000000
3.5 3
true
```

`int` meluap secara diam-diam: satu lewat nilai maksimum berputar ke nilai minimum. Pakai `long` (atau `Math.addExact`, yang melempar error saat meluap) ketika nilainya bisa membesar.

## Konstanta

`final` membuat variabel tidak bisa diubah setelah diisi. Konstanta tingkat class ditulis `static final` dengan `HURUF_BESAR`.

```java run
public class Main {
    static final double TAX_RATE = 0.11;
    static final int MAX_ITEMS = 50;

    public static void main(String[] args) {
        final int price = 150_000;
        double tax = price * TAX_RATE;
        System.out.println(tax + " " + MAX_ITEMS);
        price = 200_000;
    }
}
```
```output
Main.java:9: error: cannot assign a value to final variable price
```

## Casting dan mengurai

Java melebarkan tipe secara otomatis ketika tidak ada informasi yang hilang (`int` ke `long` atau `double`). Menyempitkan butuh **cast**, `(int) 7.9`, yang memotong pecahannya. Teks diubah menjadi angka dengan `Integer.parseInt` dan `Double.parseDouble`, yang melempar `NumberFormatException` untuk input yang salah; `String.valueOf` dan `+ ""` mengubah ke arah sebaliknya.

```java run
public class Main {
    public static void main(String[] args) {
        int items = 3;
        double price = 12500;          // int widened to double
        double total = price * items;  // items widened too
        int whole = (int) 7.9;
        long rounded = Math.round(7.5);
        System.out.println(total + " " + whole + " " + rounded);

        int n = Integer.parseInt("42");
        double x = Double.parseDouble("3.5");
        String s = String.valueOf(99) + "!";
        System.out.println((n + 1) + " " + (x * 2) + " " + s);
        System.out.println(Integer.parseInt("4x2"));
    }
}
```
```output
37500.0 7 8
43 7.0 99!
Exception in thread "main" java.lang.NumberFormatException: String contains digits out of radix 10: 4x2
	at Main.main(Main.java:14)
```

<!-- quiz -->
1. Tipe mana yang menyimpan bilangan berpecahan?
   - [ ] `int`
   - [x] `double`
   - [ ] `char`
   > `int` hanya menyimpan bilangan bulat.
2. Berapa `Integer.MAX_VALUE + 1`?
   - [ ] Error
   - [x] `Integer.MIN_VALUE` (berputar)
   - [ ] Sebuah long
   > Overflow int terjadi diam-diam.
3. Apa hasil `(int) 7.9`?
   - [ ] `8`
   - [x] `7`
   - [ ] Error kompilasi
   > Cast ke int membuang pecahan.
4. Apa yang dideklarasikan `var x = 5;`?
   - [ ] Variabel bertipe apa saja
   - [x] Sebuah `int`, disimpulkan dari nilainya
   - [ ] Sebuah konstanta
   > Tipenya tetap ditetapkan saat kompilasi.
<!-- /quiz -->
