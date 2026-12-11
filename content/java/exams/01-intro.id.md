---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Harus bernama apa class publik di `Main.java`?
   - [ ] Apa saja
   - [x] `Main`
   - [ ] `main`
   > Nama file sama dengan class publiknya.
2. Apa perbedaan `print` dan `println`?
   - [ ] Tidak ada
   - [x] `println` mengakhiri baris
   - [ ] `print` menambah spasi
   > Pakai `print` untuk terus menulis di baris yang sama.
3. Apa hasil `"2 + 3 = " + 2 + 3`?
   - [ ] `2 + 3 = 5`
   - [x] `2 + 3 = 23`
   - [ ] Error kompilasi
   > Bungkus penjumlahannya dengan tanda kurung.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Java.`, dan `<nama> has <n> letters.` dengan `n` panjang nama itu.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        String name = in.nextLine();
        // tulis kodemu di sini
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        String name = in.nextLine();
        System.out.println("Hello, " + name + "!");
        System.out.println("Welcome to Java.");
        System.out.println(name + " has " + name.length() + " letters.");
    }
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Java.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Java.
Budi Santoso has 12 letters.
---
in:
X
out:
Hello, X!
Welcome to Java.
X has 1 letters.
```

<!-- explain -->
**Teori.** `Scanner.nextLine()` membaca seluruh baris pertama, termasuk spasi. `length()` adalah method pada `String` (dengan tanda kurung), berbeda dengan field `length` milik array.

**Praktik.** Setiap `println` mencetak satu baris. `+` menggabungkan nama dan angka menjadi satu string; output dibandingkan baris demi baris, jadi ejaan dan tanda baca harus sama persis.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        String name = new Scanner(System.in).nextLine();
        // tulis kodemu di sini
        System.out.println(name);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        String name = new Scanner(System.in).nextLine();
        String border = "+" + "-".repeat(name.length() + 2) + "+";
        System.out.println(border);
        System.out.println("| " + name + " |");
        System.out.println(border);
    }
}
```

```tests
in:
Sari
out:
+------+
| Sari |
+------+
---
in:
Go
out:
+----+
| Go |
+----+
---
in:
Java 21
out:
+---------+
| Java 21 |
+---------+
```

<!-- explain -->
**Teori.** `String.repeat(n)` membangun string berisi `n` salinan; string digabung dengan `+`. Menyimpan garis tepi di variabel menghindari menulis ekspresi yang sama dua kali.

**Praktik.** Garis tepinya dua karakter lebih panjang dari nama karena spasi di dalam kotak. Hitung tanda strip di output yang diharapkan untuk memeriksa rumusmu.
<!-- /task -->
