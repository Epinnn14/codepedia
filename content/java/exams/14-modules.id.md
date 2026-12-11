---
title: Ujian: Modul dan pustaka standar
---

<!-- quiz -->
1. Apa yang terlihat oleh package lain?
   - [x] Hanya anggota `public` (dan `protected` untuk subclass)
   - [ ] Semuanya
   - [ ] Hanya anggota static
   > Package-private dan private tetap tersembunyi.
2. Package mana yang diimpor otomatis?
   - [ ] `java.util`
   - [x] `java.lang`
   - [ ] `java.io`
   > String, Math, dan Integer ada di sana.
3. Tipe mana yang merepresentasikan tanggal tanpa jam atau zona?
   - [x] `LocalDate`
   - [ ] `Date`
   - [ ] `Instant`
   > Tipe java.time tidak bisa diubah.
<!-- /quiz -->

<!-- task -->
## Tanggal jatuh tempo

Setiap baris berisi `YYYY-MM-DD hari`. Dengan `java.time.LocalDate`, tambahkan harinya lalu cetak `<tanggal jatuh tempo> (<HARI>)`, misalnya `2026-09-16 (WEDNESDAY)`. Cetak `invalid date` jika `LocalDate.parse` gagal.

```java starter
import java.util.Scanner;

public class Main {
    static String due(String date, int days) {
        // tulis kodemu di sini
        return date;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(due(in.next(), in.nextInt()));
    }
}
```

```java solution
import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.Scanner;

public class Main {
    static String due(String date, int days) {
        try {
            LocalDate d = LocalDate.parse(date).plusDays(days);
            return d + " (" + d.getDayOfWeek() + ")";
        } catch (DateTimeParseException e) {
            return "invalid date";
        }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(due(in.next(), in.nextInt()));
    }
}
```

```tests
in:
2026-08-17 30
out:
2026-09-16 (WEDNESDAY)
---
in:
2026-12-25 7
2024-02-28 1
out:
2027-01-01 (FRIDAY)
2024-02-29 (THURSDAY)
---
in:
2026-02-30 1
out:
invalid date
```

<!-- explain -->
**Teori.** `java.time` dari pustaka standar menangani panjang bulan dan tahun kabisat; `LocalDate` tidak bisa diubah, jadi `plusDays` mengembalikan tanggal baru. Mengurai tanggal yang mustahil melempar `DateTimeParseException`.

**Praktik.** Impor dari `java.time` dan `java.time.format`. `getDayOfWeek()` mengembalikan enum yang namanya tercetak dalam huruf kapital.
<!-- /task -->

<!-- task -->
## Uang yang tepat

Setiap baris berisi harga dan jumlah, seperti `19.99 3`. Dengan `BigDecimal`, cetak total baris, pajak 11% (dibulatkan HALF_UP ke 2 desimal), dan total dengan pajak, dipisah spasi. Terakhir cetak `grand <jumlah total dengan pajak>`.

```java starter
import java.math.BigDecimal;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        BigDecimal grand = BigDecimal.ZERO;
        while (in.hasNext()) {
            BigDecimal price = new BigDecimal(in.next());
            int qty = in.nextInt();
            // tulis kodemu di sini
        }
        System.out.println("grand " + grand);
    }
}
```

```java solution
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        BigDecimal grand = BigDecimal.ZERO;
        BigDecimal rate = new BigDecimal("0.11");
        while (in.hasNext()) {
            BigDecimal price = new BigDecimal(in.next());
            int qty = in.nextInt();
            BigDecimal total = price.multiply(BigDecimal.valueOf(qty));
            BigDecimal tax = total.multiply(rate).setScale(2, RoundingMode.HALF_UP);
            BigDecimal withTax = total.add(tax);
            System.out.println(total + " " + tax + " " + withTax);
            grand = grand.add(withTax);
        }
        System.out.println("grand " + grand);
    }
}
```

```tests
in:
19.99 3
out:
59.97 6.60 66.57
grand 66.57
---
in:
0.10 3
2.50 1
out:
0.30 0.03 0.33
2.50 0.28 2.78
grand 3.11
---
in:
100 2
out:
200 22.00 222.00
grand 222.00
```

<!-- explain -->
**Teori.** `BigDecimal` menyimpan digit desimal secara tepat, sehingga 0,10 × 3 tepat 0,30, yang tidak bisa dijanjikan `double`. Ia tidak bisa diubah: setiap operasi mengembalikan nilai baru yang harus disimpan.

**Praktik.** Buat nilai dari string (`new BigDecimal("0.11")`), bukan dari double. Bulatkan hanya pajaknya dengan `setScale(2, RoundingMode.HALF_UP)`; totalnya mempertahankan skala alaminya.
<!-- /task -->
