---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Anotasi mana yang menjalankan satu tes per baris data?
   - [x] `@ParameterizedTest`
   - [ ] `@RepeatedTest`
   - [ ] `@Data`
   > Barisnya berasal dari @CsvSource atau sejenisnya.
2. Apa yang dilaporkan `assertEquals(diharapkan, sebenarnya)` saat gagal?
   - [ ] Tidak ada
   - [x] Kedua nilai
   - [ ] Hanya barisnya
   > Urutan argumen penting untuk pesannya.
3. Mengapa mengoper `LocalTime` ke method alih-alih memanggil `LocalTime.now()` di dalamnya?
   - [x] Tes bisa memakai waktu tetap
   - [ ] Lebih cepat
   - [ ] now() sudah dihapus
   > Input yang eksplisit membuat kode mudah diuji.
<!-- /quiz -->

<!-- task -->
## Buat tesnya lolos

Kode awal berisi harness tes kecil dan `slug` yang punya bug. Slug berhuruf kecil, setiap rangkaian karakter selain `a`–`z` dan `0`–`9` diganti satu `-`, dan tidak ada `-` di kedua ujung. Perbaiki `slug`; program mencetak ringkasan tes, lalu slug dari setiap baris input.

```java starter
import java.util.Scanner;

public class Main {
    static String slug(String title) {
        // tulis kodemu di sini
        return title.toLowerCase().replace(" ", "-");
    }

    public static void main(String[] args) {
        String[][] cases = {
            {"Hello World", "hello-world"},
            {"  Java 21: what's new?  ", "java-21-what-s-new"},
            {"!!!", ""},
        };
        int failed = 0;
        for (String[] c : cases) {
            String got = slug(c[0]);
            if (!got.equals(c[1])) {
                failed++;
                System.out.println("FAIL \"" + c[0] + "\": got \"" + got + "\"");
            }
        }
        System.out.println(failed == 0 ? "all tests pass" : failed + " failed");
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(slug(in.nextLine()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String slug(String title) {
        return title.toLowerCase().replaceAll("[^a-z0-9]+", "-").replaceAll("^-+|-+$", "");
    }

    public static void main(String[] args) {
        String[][] cases = {
            {"Hello World", "hello-world"},
            {"  Java 21: what's new?  ", "java-21-what-s-new"},
            {"!!!", ""},
        };
        int failed = 0;
        for (String[] c : cases) {
            String got = slug(c[0]);
            if (!got.equals(c[1])) {
                failed++;
                System.out.println("FAIL \"" + c[0] + "\": got \"" + got + "\"");
            }
        }
        System.out.println(failed == 0 ? "all tests pass" : failed + " failed");
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(slug(in.nextLine()));
    }
}
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
a--b
out:
all tests pass
a-b
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Teori.** Tabel kasus dengan output yang diharapkan adalah yang dijalankan `@ParameterizedTest` di JUnit; di sini sebuah loop mengambil peran itu dan melaporkan setiap kegagalan. Kasus tepian (spasi di ujung, tanda baca, tidak ada yang tersisa) adalah tempat versi naif gagal.

**Praktik.** `replaceAll("[^a-z0-9]+", "-")` mengubah setiap rangkaian karakter yang tidak diinginkan menjadi satu tanda strip, lalu `replaceAll("^-+|-+$", "")` memangkas tanda strip di kedua ujung.
<!-- /task -->

<!-- task -->
## Jam buka yang bisa diuji

Tulis `static boolean isOpen(DayOfWeek day, LocalTime time)` untuk toko yang buka Senin sampai Jumat 08:00–17:00 dan Sabtu 09:00–13:00, tutup hari Minggu; tepat di menit tutup sudah dianggap tutup. Baris input berupa `HARI HH:MM` (misalnya `MONDAY 08:00`); cetak `open` atau `closed`.

```java starter
import java.time.DayOfWeek;
import java.time.LocalTime;
import java.util.Scanner;

public class Main {
    static boolean isOpen(DayOfWeek day, LocalTime time) {
        // tulis kodemu di sini
        return false;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) {
            DayOfWeek day = DayOfWeek.valueOf(in.next());
            LocalTime time = LocalTime.parse(in.next());
            System.out.println(isOpen(day, time) ? "open" : "closed");
        }
    }
}
```

```java solution
import java.time.DayOfWeek;
import java.time.LocalTime;
import java.util.Scanner;

public class Main {
    static boolean isOpen(DayOfWeek day, LocalTime time) {
        return switch (day) {
            case SUNDAY -> false;
            case SATURDAY -> !time.isBefore(LocalTime.of(9, 0)) && time.isBefore(LocalTime.of(13, 0));
            default -> !time.isBefore(LocalTime.of(8, 0)) && time.isBefore(LocalTime.of(17, 0));
        };
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) {
            DayOfWeek day = DayOfWeek.valueOf(in.next());
            LocalTime time = LocalTime.parse(in.next());
            System.out.println(isOpen(day, time) ? "open" : "closed");
        }
    }
}
```

```tests
in:
MONDAY 08:00
out:
open
---
in:
FRIDAY 16:59
FRIDAY 17:00
SATURDAY 12:30
SATURDAY 13:00
out:
open
closed
open
closed
---
in:
SUNDAY 10:00
WEDNESDAY 07:59
SATURDAY 08:30
out:
closed
closed
closed
```

<!-- explain -->
**Teori.** Menerima hari dan waktu sebagai parameter menjadikan `isOpen` fungsi murni yang bisa dipanggil tes dengan momen apa pun, alih-alih bergantung pada jam sungguhan.

**Praktik.** Switch atas enum `DayOfWeek` menangani setiap jenis hari. `!time.isBefore(buka) && time.isBefore(tutup)` adalah rentang setengah terbuka `buka <= time < tutup`.
<!-- /task -->
