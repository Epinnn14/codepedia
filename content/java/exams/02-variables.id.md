---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Tipe mana yang menampung `10_000_000_000`?
   - [ ] `int`
   - [x] `long` (ditulis dengan L)
   - [ ] `short`
   > int berhenti di sekitar 2,1 miliar.
2. Apa yang dilakukan `Integer.parseInt("x")`?
   - [ ] Mengembalikan 0
   - [x] Melempar NumberFormatException
   - [ ] Mengembalikan null
   > Tangkap untuk menangani input yang salah.
3. Apa yang dicegah `final int x = 5;`?
   - [ ] Membaca x
   - [x] Memberi nilai baru ke x
   - [ ] Mencetak x
   > Variabel final diisi sekali.
<!-- /quiz -->

<!-- task -->
## Angka yang aman

Untuk setiap baris input cetak `<n> doubled is <2n>` jika barisnya bilangan bulat (pakai `Integer.parseInt` pada baris yang sudah di-strip), selain itu `"<teks>" is not a number` dengan baris aslinya dalam tanda kutip.

```java starter
import java.util.Scanner;

public class Main {
    static String describe(String line) {
        // tulis kodemu di sini
        return line;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(describe(in.nextLine()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String describe(String line) {
        try {
            int n = Integer.parseInt(line.strip());
            return n + " doubled is " + (n * 2);
        } catch (NumberFormatException e) {
            return "\"" + line + "\" is not a number";
        }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(describe(in.nextLine()));
    }
}
```

```tests
in:
21
out:
21 doubled is 42
---
in:
abc
-4
out:
"abc" is not a number
-4 doubled is -8
---
in:
3.5
 7 
out:
"3.5" is not a number
7 doubled is 14
```

<!-- explain -->
**Teori.** Mengurai teks bisa gagal, dan Java menandainya dengan exception, bukan nilai khusus. `NumberFormatException` termasuk unchecked, jadi menangkapnya adalah pilihanmu.

**Praktik.** Strip lebih dulu agar ` 7 ` diterima, dan taruh penguraiannya di dalam `try`. Escape tanda kutip di dalam string Java dengan `\"`.
<!-- /task -->

<!-- task -->
## Total besar

Baca bilangan bulat (berapa pun banyaknya, dipisah spasi atau baris baru) yang mungkin mendekati batas `int`. Cetak jumlahnya dan hasil kalinya modulo 1.000.000.007, masing-masing satu baris. Pakai `long` agar tidak ada yang meluap.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        final long MOD = 1_000_000_007L;
        long sum = 0, product = 1;
        while (in.hasNextLong()) {
            long n = in.nextLong();
            // tulis kodemu di sini
        }
        System.out.println(sum);
        System.out.println(product);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        final long MOD = 1_000_000_007L;
        long sum = 0, product = 1;
        while (in.hasNextLong()) {
            long n = in.nextLong();
            sum += n;
            product = product * (n % MOD) % MOD;
        }
        System.out.println(sum);
        System.out.println(product);
    }
}
```

```tests
in:
2147483647 2147483647
out:
4294967294
850618742
---
in:
3 4 5
out:
12
60
---
in:
1000000007
2
out:
1000000009
0
```

<!-- explain -->
**Teori.** `int` meluap diam-diam di sekitar 2,1 miliar; `long` mencapai sekitar 9,2 × 10¹⁸. Bahkan `long` akan meluap ketika mengalikan banyak angka besar, jadi hasil kalinya dijaga tetap kecil dengan `% MOD` setelah setiap langkah.

**Praktik.** Kecilkan `n` dulu (`n % MOD`), kalikan, lalu kecilkan lagi. `final` menandai `MOD` sebagai konstanta yang tidak bisa diberi nilai baru secara tidak sengaja.
<!-- /task -->
