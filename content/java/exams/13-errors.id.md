---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Tipe exception mana yang wajib ditangkap atau dinyatakan?
   - [ ] IllegalArgumentException
   - [x] IOException
   - [ ] NullPointerException
   > IOException termasuk checked.
2. Mengapa `catch (NumberFormatException e)` harus sebelum `catch (IllegalArgumentException e)`?
   - [ ] Urutan abjad
   - [x] Ia subclass; kalau tidak ia tidak terjangkau
   - [ ] Tanpa alasan
   > Catch pertama yang cocok yang menang.
3. Apa yang dipanggil otomatis oleh try-with-resources?
   - [x] `close()`
   - [ ] `flush()`
   - [ ] `finalize()`
   > Bahkan ketika exception dilempar.
<!-- /quiz -->

<!-- task -->
## Mengurai tanggal

Tulis `static int[] parseDate(String s)` untuk teks `YYYY-MM-DD` yang melempar `IllegalArgumentException` dengan pesan `bad format`, `bad month` (bukan 1 sampai 12), atau `bad day` (tidak sah untuk bulan itu, 29 Februari hanya di tahun kabisat). Cetak `ok y/m/d` atau `error: <pesan>` per baris. Jangan pakai java.time.

```java starter
import java.util.Scanner;

public class Main {
    static int[] parseDate(String s) {
        // tulis kodemu di sini
        return new int[] {0, 0, 0};
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            try {
                int[] d = parseDate(in.nextLine());
                System.out.println("ok " + d[0] + "/" + d[1] + "/" + d[2]);
            } catch (IllegalArgumentException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static int[] parseDate(String s) {
        if (!s.matches("\\d{4}-\\d{2}-\\d{2}")) throw new IllegalArgumentException("bad format");
        int y = Integer.parseInt(s.substring(0, 4));
        int m = Integer.parseInt(s.substring(5, 7));
        int d = Integer.parseInt(s.substring(8, 10));
        if (m < 1 || m > 12) throw new IllegalArgumentException("bad month");
        boolean leap = y % 4 == 0 && (y % 100 != 0 || y % 400 == 0);
        int[] days = {31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (d < 1 || d > days[m - 1]) throw new IllegalArgumentException("bad day");
        return new int[] {y, m, d};
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            try {
                int[] d = parseDate(in.nextLine());
                System.out.println("ok " + d[0] + "/" + d[1] + "/" + d[2]);
            } catch (IllegalArgumentException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```tests
in:
2026-08-17
out:
ok 2026/8/17
---
in:
2024-02-29
2026-02-29
2026-13-01
out:
ok 2024/2/29
error: bad day
error: bad month
---
in:
17/08/2026
1900-02-29
2000-02-29
out:
error: bad format
error: bad day
ok 2000/2/29
```

<!-- explain -->
**Teori.** Melempar exception unchecked dengan pesan yang tepat menghentikan method di masalah pertama; pemanggil menangkapnya di satu tempat. `matches` dengan regular expression memeriksa bentuknya sebelum penguraian apa pun.

**Praktik.** Validasi berurutan: format, bulan, hari. Tahun kabisat habis dibagi 4, kecuali tahun abad yang tidak habis dibagi 400.
<!-- /task -->

<!-- task -->
## Error stok yang checked

Definisikan exception checked `class StockException extends Exception` dengan field `item`. `take(Map<String, Integer> stock, String item, int n) throws StockException` melemparnya dengan pesan `only <k> left` ketika stoknya kurang, dan melempar `IllegalArgumentException("unknown item")` untuk item yang tidak ada. Baris pertama berisi pasangan `item=jumlah`, lalu baris `item n`. Cetak `took n item`, `stock error (item): pesan`, atau `other error: pesan`.

```java starter
import java.util.*;

public class Main {
    static class StockException extends Exception {
        final String item;
        StockException(String item, String message) {
            super(message);
            this.item = item;
        }
    }

    static void take(Map<String, Integer> stock, String item, int n) throws StockException {
        // tulis kodemu di sini
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> stock = new HashMap<>();
        for (String pair : in.nextLine().split(" ")) {
            String[] kv = pair.split("=");
            stock.put(kv[0], Integer.parseInt(kv[1]));
        }
        while (in.hasNext()) {
            String item = in.next();
            int n = in.nextInt();
            try {
                take(stock, item, n);
                System.out.println("took " + n + " " + item);
            } catch (StockException e) {
                System.out.println("stock error (" + e.item + "): " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("other error: " + e.getMessage());
            }
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class StockException extends Exception {
        final String item;
        StockException(String item, String message) {
            super(message);
            this.item = item;
        }
    }

    static void take(Map<String, Integer> stock, String item, int n) throws StockException {
        Integer have = stock.get(item);
        if (have == null) throw new IllegalArgumentException("unknown item");
        if (have < n) throw new StockException(item, "only " + have + " left");
        stock.put(item, have - n);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> stock = new HashMap<>();
        for (String pair : in.nextLine().split(" ")) {
            String[] kv = pair.split("=");
            stock.put(kv[0], Integer.parseInt(kv[1]));
        }
        while (in.hasNext()) {
            String item = in.next();
            int n = in.nextInt();
            try {
                take(stock, item, n);
                System.out.println("took " + n + " " + item);
            } catch (StockException e) {
                System.out.println("stock error (" + e.item + "): " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("other error: " + e.getMessage());
            }
        }
    }
}
```

```tests
in:
tea=5 cake=1
tea 3
tea 3
out:
took 3 tea
stock error (tea): only 2 left
---
in:
rice=2
milk 1
rice 2
out:
other error: unknown item
took 2 rice
---
in:
a=0
a 1
out:
stock error (a): only 0 left
```

<!-- explain -->
**Teori.** Exception checked adalah bagian dari signature method (`throws StockException`), sehingga setiap pemanggil wajib menanganinya; `IllegalArgumentException` yang unchecked menandai pemakaian yang salah. Exception buatan sendiri bisa membawa data seperti nama item.

**Praktik.** `stock.get` mengembalikan `null` untuk kunci yang tidak ada, jadi uji `null` sebelum membandingkan (membuka `null` akan melempar error). Perbarui map hanya setelah kedua pemeriksaan lolos.
<!-- /task -->
