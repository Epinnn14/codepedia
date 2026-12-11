---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Apa hasil `"a" == new String("a")`?
   - [ ] `true`
   - [x] `false`
   - [ ] Error kompilasi
   > Objek berbeda; pakai equals untuk isinya.
2. Berapa `-7 % 3` di Java?
   - [ ] `2`
   - [x] `-1`
   - [ ] `1`
   > Tandanya mengikuti sisi kiri; Math.floorMod memberi 2.
3. Apa hasil `x > 0 ? "pos" : "non-pos"` ketika x bernilai 0?
   - [ ] `"pos"`
   - [x] `"non-pos"`
   - [ ] Error
   > Ternary memilih nilai kedua ketika kondisinya false.
<!-- /quiz -->

<!-- task -->
## Uang kembalian dalam koin

Baca jumlah rupiah. Dengan memakai koin 1000 sebanyak mungkin, lalu 500, lalu 100, cetak satu baris per jenis koin yang dipakai sebagai `<koin> x <jumlah>`, dari yang terbesar, lalu `rest <r>` (selalu dicetak).

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int amount = new Scanner(System.in).nextInt();
        int[] coins = {1000, 500, 100};
        // tulis kodemu di sini
        System.out.println("rest " + amount);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int amount = new Scanner(System.in).nextInt();
        int[] coins = {1000, 500, 100};
        for (int coin : coins) {
            int count = amount / coin;
            if (count > 0) System.out.println(coin + " x " + count);
            amount %= coin;
        }
        System.out.println("rest " + amount);
    }
}
```

```tests
in:
2750
out:
1000 x 2
500 x 1
100 x 2
rest 50
---
in:
99
out:
rest 99
---
in:
600
out:
500 x 1
100 x 1
rest 0
```

<!-- explain -->
**Teori.** Dengan dua `int`, `/` adalah pembagian bulat dan `%` sisanya, persis yang dihitung mesin kembalian. `%=` memperbarui jumlahnya di tempat.

**Praktik.** Mulai dari koin terbesar ke bawah dan lewati koin dengan jumlah 0. Sisanya dicetak terakhir, setelah loop.
<!-- /task -->

<!-- task -->
## Membandingkan string

Setiap baris berisi dua kata. Cetak `same` jika keduanya sama, `same ignoring case` jika hanya berbeda huruf besar kecil, selain itu `<pertama> before <kedua>` atau `<kedua> before <pertama>` menurut urutan kamus (`compareTo`).

```java starter
import java.util.Scanner;

public class Main {
    static String compare(String a, String b) {
        // tulis kodemu di sini
        return "same";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(compare(in.next(), in.next()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String compare(String a, String b) {
        if (a.equals(b)) return "same";
        if (a.equalsIgnoreCase(b)) return "same ignoring case";
        return a.compareTo(b) < 0 ? a + " before " + b : b + " before " + a;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(compare(in.next(), in.next()));
    }
}
```

```tests
in:
java java
out:
same
---
in:
Java JAVA
apple banana
out:
same ignoring case
apple before banana
---
in:
pear apple
Zebra apple
out:
apple before pear
Zebra before apple
```

<!-- explain -->
**Teori.** `equals` membandingkan isi, `==` hanya identitas, jadi `equals` adalah uji yang tepat. `compareTo` mengembalikan negatif, nol, atau positif, dan huruf kapital diurutkan sebelum huruf kecil.

**Praktik.** Periksa kasus paling spesifik lebih dulu (persis sama), lalu kesamaan tanpa membedakan huruf besar kecil, lalu urutan dengan operator ternary.
<!-- /task -->
