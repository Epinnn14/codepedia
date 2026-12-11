---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Loop mana yang menjalankan isinya minimal sekali?
   - [ ] `while`
   - [x] `do-while`
   - [ ] `for`
   > Pemeriksaannya setelah isi.
2. Apa yang terjadi ketika menghapus dari list di dalam enhanced for?
   - [ ] Berhasil
   - [x] ConcurrentModificationException
   - [ ] Loop-nya diulang
   > Pakai removeIf atau Iterator.
3. Apa yang dilakukan `continue`?
   - [ ] Keluar dari loop
   - [x] Melompat ke putaran berikutnya
   - [ ] Menjeda
   > `break` keluar dari loop.
<!-- /quiz -->

<!-- task -->
## FizzBuzz dalam rentang

Input berisi `dari sampai`. Untuk setiap angka dari `dari` naik sampai `sampai` (inklusif), cetak `FizzBuzz` jika habis dibagi 15, `Fizz` jika habis dibagi 3, `Buzz` jika habis dibagi 5, selain itu angkanya. Jangan cetak apa pun jika `dari > sampai`.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int from = in.nextInt(), to = in.nextInt();
        // tulis kodemu di sini
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int from = in.nextInt(), to = in.nextInt();
        for (int n = from; n <= to; n++) {
            String out = n % 15 == 0 ? "FizzBuzz" : n % 3 == 0 ? "Fizz" : n % 5 == 0 ? "Buzz" : String.valueOf(n);
            System.out.println(out);
        }
    }
}
```

```tests
in:
9 15
out:
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1 2
out:
1
2
---
in:
5 3
out:

```

<!-- explain -->
**Teori.** `for` yang kondisinya salah sejak awal tidak pernah berjalan, sehingga `dari > sampai` tertangani tanpa pemeriksaan tambahan. Ternary berantai terbaca dari atas ke bawah seperti rangkaian `if`/`else if`.

**Praktik.** Uji 15 sebelum 3 dan 5, karena kelipatan 15 adalah kelipatan keduanya.
<!-- /task -->

<!-- task -->
## Kata pertama yang berulang

Baca kata-kata (tanpa membedakan huruf besar kecil) di semua baris. Cetak kata pertama yang muncul untuk kedua kalinya, dalam huruf kecil, beserta posisi (mulai 1) kemunculan kedua itu: `<kata> at <posisi>`. Jika tidak ada yang berulang, cetak `no repeats`.

```java starter
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> seen = new HashSet<>();
        String answer = "no repeats";
        // tulis kodemu di sini
        System.out.println(answer);
    }
}
```

```java solution
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> seen = new HashSet<>();
        String answer = "no repeats";
        int pos = 0;
        while (in.hasNext()) {
            String w = in.next().toLowerCase();
            pos++;
            if (!seen.add(w)) {
                answer = w + " at " + pos;
                break;
            }
        }
        System.out.println(answer);
    }
}
```

```tests
in:
the cat saw The dog
out:
the at 4
---
in:
one two
three two one
out:
two at 4
---
in:
all different words
out:
no repeats
```

<!-- explain -->
**Teori.** `Set.add` mengembalikan `false` ketika nilainya sudah ada, jadi satu pemanggilan sekaligus memeriksa dan mencatat sebuah kata. `Scanner.next()` membaca kata lintas baris.

**Praktik.** Hitung posisi sambil membaca, ubah ke huruf kecil sebelum membandingkan, dan `break` di pengulangan pertama agar sisa input tidak pernah dibaca.
<!-- /task -->
