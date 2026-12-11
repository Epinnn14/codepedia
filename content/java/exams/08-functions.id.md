---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Bagaimana Java menyediakan pemanggilan yang lebih pendek tanpa parameter bawaan?
   - [x] Overloading
   - [ ] Parameter opsional dengan `?`
   - [ ] Makro
   > Overload yang lebih pendek memanggil yang lengkap.
2. Apa yang diterima `int... nums`?
   - [ ] Satu int
   - [x] Int berapa pun sebagai array
   - [ ] Sebuah list
   > Itu parameter varargs.
3. Sebuah method melakukan `n = n * 2` pada parameter int-nya. Apa yang dilihat pemanggil?
   - [ ] Nilai yang digandakan
   - [x] Tidak berubah
   - [ ] Error kompilasi
   > Primitif dioper sebagai salinan.
<!-- /quiz -->

<!-- task -->
## Statistik dengan varargs

Tulis `static double[] stats(double... nums)` yang mengembalikan `{min, max, rata-rata}`, atau array kosong ketika tidak ada angka. Setiap baris input berisi angka-angka; cetak ketiga nilainya dengan 2 desimal dipisah spasi, atau `empty` untuk baris kosong.

```java starter
import java.util.Scanner;

public class Main {
    static double[] stats(double... nums) {
        // tulis kodemu di sini
        return new double[0];
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().strip();
            String[] parts = line.isEmpty() ? new String[0] : line.split("\\s+");
            double[] nums = new double[parts.length];
            for (int i = 0; i < parts.length; i++) nums[i] = Double.parseDouble(parts[i]);
            double[] s = stats(nums);
            System.out.println(s.length == 0 ? "empty" : String.format("%.2f %.2f %.2f", s[0], s[1], s[2]));
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static double[] stats(double... nums) {
        if (nums.length == 0) return new double[0];
        double min = nums[0], max = nums[0], sum = 0;
        for (double n : nums) {
            min = Math.min(min, n);
            max = Math.max(max, n);
            sum += n;
        }
        return new double[] {min, max, sum / nums.length};
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().strip();
            String[] parts = line.isEmpty() ? new String[0] : line.split("\\s+");
            double[] nums = new double[parts.length];
            for (int i = 0; i < parts.length; i++) nums[i] = Double.parseDouble(parts[i]);
            double[] s = stats(nums);
            System.out.println(s.length == 0 ? "empty" : String.format("%.2f %.2f %.2f", s[0], s[1], s[2]));
        }
    }
}
```

```tests
in:
3 9 6
out:
3.00 9.00 6.00
---
in:
2.5

-1 1
out:
2.50 2.50 2.50
empty
-1.00 1.00 0.00
---
in:
10 20 30 40
out:
10.00 40.00 25.00
```

<!-- explain -->
**Teori.** Parameter varargs adalah array di dalam method, jadi `double[]` yang sudah ada bisa dioper langsung. Mengembalikan array kosong (jangan pernah `null`) membuat pemanggil bisa menguji `length`.

**Praktik.** Isi awal `min` dan `max` dengan elemen pertama, lalu ulang sekali untuk memperbarui keduanya dan totalnya. Periksa ketiadaan angka sebelum menyentuh `nums[0]`.
<!-- /task -->

<!-- task -->
## Digit secara rekursif

Tulis method rekursif `digitSum(long n)` (jumlah digit desimal) dan `digitalRoot(long n)` (ulangi jumlah digit sampai tersisa satu digit). Untuk setiap angka tidak negatif di input cetak `n: jumlah akar`.

```java starter
import java.util.Scanner;

public class Main {
    static long digitSum(long n) {
        // tulis kodemu di sini
        return n;
    }

    static long digitalRoot(long n) {
        return n;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLong()) {
            long n = in.nextLong();
            System.out.println(n + ": " + digitSum(n) + " " + digitalRoot(n));
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static long digitSum(long n) {
        return n < 10 ? n : n % 10 + digitSum(n / 10);
    }

    static long digitalRoot(long n) {
        return n < 10 ? n : digitalRoot(digitSum(n));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLong()) {
            long n = in.nextLong();
            System.out.println(n + ": " + digitSum(n) + " " + digitalRoot(n));
        }
    }
}
```

```tests
in:
98765
out:
98765: 35 8
---
in:
0
7
out:
0: 0 0
7: 7 7
---
in:
9999999999
out:
9999999999: 90 9
```

<!-- explain -->
**Teori.** Setiap pemanggilan rekursif mengerjakan masalah yang lebih kecil (`n / 10`), dan base case (`n < 10`) menghentikannya. `digitalRoot` memanggil `digitSum`, lalu dirinya sendiri, sampai tersisa satu digit.

**Praktik.** `n % 10` adalah digit terakhir dan `n / 10` membuangnya. Pakai `long` agar input sepuluh digit muat.
<!-- /task -->
