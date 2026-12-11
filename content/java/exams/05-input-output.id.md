---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang dikembalikan `readLine()` ketika input sudah habis?
   - [ ] `""`
   - [x] `null`
   - [ ] `"EOF"`
   > Ulang sampai ia mengembalikan null.
2. Pemanggilan Scanner mana yang memeriksa apakah masih ada int berikutnya?
   - [x] `hasNextInt()`
   - [ ] `nextInt() != null`
   - [ ] `isInt()`
   > Ia juga mengembalikan false ketika token berikutnya bukan angka.
3. Format mana yang mencetak 4500.5 sebagai `4,500.50`?
   - [x] `%,.2f`
   - [ ] `%.2d`
   - [ ] `%,s`
   > Koma mengelompokkan ribuan, .2 mengatur desimal.
<!-- /quiz -->

<!-- task -->
## Struk

Setiap baris berisi `item harga jumlah`. Cetak satu baris per item: nama rata kiri dalam 10, `jumlah x harga` rata kiri dalam 10, total baris rata kanan dalam 10. Lalu 30 `-` dan `TOTAL` rata kiri dalam 20 diikuti total keseluruhan rata kanan dalam 10.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int total = 0;
        while (in.hasNext()) {
            String name = in.next();
            int price = in.nextInt(), qty = in.nextInt();
            // tulis kodemu di sini
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int total = 0;
        while (in.hasNext()) {
            String name = in.next();
            int price = in.nextInt(), qty = in.nextInt();
            int sum = price * qty;
            total += sum;
            System.out.printf("%-10s%-10s%10d\n", name, qty + " x " + price, sum);
        }
        System.out.println("-".repeat(30));
        System.out.printf("%-20s%10d\n", "TOTAL", total);
    }
}
```

```tests
in:
tea 5000 2
cake 18000 1
out:
tea       2 x 5000       10000
cake      1 x 18000      18000
------------------------------
TOTAL                    28000
---
in:
rice 12000 3
out:
rice      3 x 12000      36000
------------------------------
TOTAL                    36000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1 x 1              1
b         2 x 2              4
c         3 x 3              9
------------------------------
TOTAL                       14
```

<!-- explain -->
**Teori.** Lebar di `printf` membentuk kolom: `%-10s` mengisi di kanan, `%10d` di kiri. Kolom tengah adalah satu string, jadi dibangun dulu baru diisi.

**Praktik.** `Scanner` membaca satu kata dan dua angka per item tanpa peduli baris baru. Simpan total berjalan di luar loop dan cetak bagian bawah setelahnya.
<!-- /task -->

<!-- task -->
## Statistik

Baca bilangan bulat yang dipisah spasi atau baris baru. Cetak `count <n>`, `min <a>`, `max <b>`, dan `mean <m>` (2 desimal). Jika tidak ada angka, cetak hanya `no data`.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int count = 0;
        // tulis kodemu di sini
        System.out.println(count == 0 ? "no data" : "count " + count);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int count = 0;
        long sum = 0;
        int min = Integer.MAX_VALUE, max = Integer.MIN_VALUE;
        while (in.hasNextInt()) {
            int n = in.nextInt();
            count++;
            sum += n;
            min = Math.min(min, n);
            max = Math.max(max, n);
        }
        if (count == 0) {
            System.out.println("no data");
            return;
        }
        System.out.println("count " + count);
        System.out.println("min " + min);
        System.out.println("max " + max);
        System.out.printf("mean %.2f\n", (double) sum / count);
    }
}
```

```tests
in:
4 8 15
16 23 42
out:
count 6
min 4
max 42
mean 18.00
---
in:
7
out:
count 1
min 7
max 7
mean 7.00
---
in:
out:
no data
```

<!-- explain -->
**Teori.** Memulai `min` dari `Integer.MAX_VALUE` dan `max` dari `Integer.MIN_VALUE` berarti angka pertama selalu menggantikannya. Meng-cast jumlahnya ke `double` sebelum membagi menjaga pecahannya.

**Praktik.** Lacak jumlah data, total, min, dan maks dalam satu kali jalan; kembali lebih awal ketika tidak ada yang terbaca agar tidak ada min atau maks yang tak bermakna tercetak.
<!-- /task -->
