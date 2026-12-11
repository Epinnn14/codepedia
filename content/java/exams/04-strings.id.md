---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa hasil `"  a b  ".strip().split(" ")`?
   - [x] `[a, b]`
   - [ ] `["", "", a, b]`
   - [ ] `[a b]`
   > strip membuang spasi luar lebih dulu.
2. Mengapa memakai StringBuilder di dalam loop?
   - [x] Ia menghindari pembuatan string baru setiap kali
   - [ ] String tidak bisa digabung
   - [ ] Ia mengurutkan
   > String tidak bisa diubah.
3. Apa hasil `"%-5s|".formatted("ab")`?
   - [x] `ab   |`
   - [ ] `   ab|`
   - [ ] `ab|`
   > Tanda minus membuat rata kiri.
<!-- /quiz -->

<!-- task -->
## Huruf awal kapital

Untuk setiap baris cetak dalam bentuk huruf awal kapital: kata-kata dipisah rangkaian spasi; setiap kata mendapat huruf pertama kapital dan sisanya huruf kecil; kata digabung dengan satu spasi.

```java starter
import java.util.Scanner;

public class Main {
    static String titleCase(String line) {
        // tulis kodemu di sini
        return line;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(titleCase(in.nextLine()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String titleCase(String line) {
        StringBuilder sb = new StringBuilder();
        for (String w : line.strip().split("\\s+")) {
            if (w.isEmpty()) continue;
            if (sb.length() > 0) sb.append(' ');
            sb.append(Character.toUpperCase(w.charAt(0))).append(w.substring(1).toLowerCase());
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(titleCase(in.nextLine()));
    }
}
```

```tests
in:
nasi goreng spesial
out:
Nasi Goreng Spesial
---
in:
  hELLO   wORLD  
out:
Hello World
---
in:
a
JAVA is FUN
out:
A
Java Is Fun
```

<!-- explain -->
**Teori.** String tidak bisa diubah, jadi setiap langkah (`strip`, `split`, `substring`, `toLowerCase`) mengembalikan string baru; `StringBuilder` mengumpulkan hasilnya dengan efisien.

**Praktik.** Pecah dengan `\\s+` agar rangkaian spasi dianggap satu pemisah, tambahkan spasi hanya di antara kata, dan bangun setiap kata dari karakter pertamanya yang dikapitalkan ditambah sisanya dalam huruf kecil.
<!-- /task -->

<!-- task -->
## Palindrom

Untuk setiap baris, abaikan semua yang bukan huruf atau angka dan abaikan huruf besar kecil. Cetak `yes` jika yang tersisa terbaca sama dari belakang, selain itu `no`. Baris tanpa huruf atau angka dihitung `yes`.

```java starter
import java.util.Scanner;

public class Main {
    static boolean isPalindrome(String s) {
        // tulis kodemu di sini
        return false;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(isPalindrome(in.nextLine()) ? "yes" : "no");
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static boolean isPalindrome(String s) {
        StringBuilder kept = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) kept.append(Character.toLowerCase(c));
        }
        String forward = kept.toString();
        return forward.equals(kept.reverse().toString());
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(isPalindrome(in.nextLine()) ? "yes" : "no");
    }
}
```

```tests
in:
Kasur ini rusak
out:
yes
---
in:
A man, a plan, a canal: Panama!
hello
out:
yes
no
---
in:
?!
Racecar 2
out:
yes
no
```

<!-- explain -->
**Teori.** `Character.isLetterOrDigit` dan `toLowerCase` bekerja per karakter; `StringBuilder.reverse()` membalik di tempat, jadi ambil string maju sebelum membalik.

**Praktik.** Normalkan dulu (simpan huruf dan angka, huruf kecil), lalu bandingkan teks dengan kebalikannya memakai `equals`, jangan pernah `==`.
<!-- /task -->
