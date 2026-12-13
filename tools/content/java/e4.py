import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'java'

exam(L, 'errors', [
  Q(('Which exception type must be caught or declared?', 'Tipe exception mana yang wajib ditangkap atau dinyatakan?'),
    [('IllegalArgumentException', 'IllegalArgumentException'), ('IOException', 'IOException'), ('NullPointerException', 'NullPointerException')], 1,
    ('IOException is checked.', 'IOException termasuk checked.')),
  Q(('Why must `catch (NumberFormatException e)` come before `catch (IllegalArgumentException e)`?', 'Mengapa `catch (NumberFormatException e)` harus sebelum `catch (IllegalArgumentException e)`?'),
    [('Alphabetical order', 'Urutan abjad'), ('It is a subclass; otherwise it would be unreachable', 'Ia subclass; kalau tidak ia tidak terjangkau'), ('No reason', 'Tanpa alasan')], 1,
    ('The first matching catch wins.', 'Catch pertama yang cocok yang menang.')),
  Q(('What does try-with-resources call automatically?', 'Apa yang dipanggil otomatis oleh try-with-resources?'),
    [('`close()`', '`close()`'), ('`flush()`', '`flush()`'), ('`finalize()`', '`finalize()`')], 0,
    ('Even when an exception is thrown.', 'Bahkan ketika exception dilempar.')),
], [
  T(('Parse a date', 'Mengurai tanggal'),
    ('''
    Write `static int[] parseDate(String s)` for `YYYY-MM-DD` text that throws `IllegalArgumentException` with message `bad format`, `bad month` (not 1 to 12) or `bad day` (not valid for that month, February 29 only in leap years). Print `ok y/m/d` or `error: <message>` per line. Do not use java.time.
    ''', '''
    Tulis `static int[] parseDate(String s)` untuk teks `YYYY-MM-DD` yang melempar `IllegalArgumentException` dengan pesan `bad format`, `bad month` (bukan 1 sampai 12), atau `bad day` (tidak sah untuk bulan itu, 29 Februari hanya di tahun kabisat). Cetak `ok y/m/d` atau `error: <pesan>` per baris. Jangan pakai java.time.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static int[] parseDate(String s) {
            @TODO@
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
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        static int[] parseDate(String s) {
            if (!s.matches("\\\\d{4}-\\\\d{2}-\\\\d{2}")) throw new IllegalArgumentException("bad format");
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
    ''',
    [('2026-08-17\n', 'ok 2026/8/17\n'), ('2024-02-29\n2026-02-29\n2026-13-01\n', 'ok 2024/2/29\nerror: bad day\nerror: bad month\n'), ('17/08/2026\n1900-02-29\n2000-02-29\n', 'error: bad format\nerror: bad day\nok 2000/2/29\n')],
    ('''
    **Theory.** Throwing an unchecked exception with a precise message stops the method at the first problem; the caller catches it in one place. `matches` with a regular expression checks the shape before any parsing.

    **Practice.** Validate in order: format, month, day. Leap years are divisible by 4, except centuries that are not divisible by 400.
    ''', '''
    **Teori.** Melempar exception unchecked dengan pesan yang tepat menghentikan method di masalah pertama; pemanggil menangkapnya di satu tempat. `matches` dengan regular expression memeriksa bentuknya sebelum penguraian apa pun.

    **Praktik.** Validasi berurutan: format, bulan, hari. Tahun kabisat habis dibagi 4, kecuali tahun abad yang tidak habis dibagi 400.
    ''')),
  T(('Checked stock errors', 'Error stok yang checked'),
    ('''
    Define a checked `class StockException extends Exception` with a field `item`. `take(Map<String, Integer> stock, String item, int n) throws StockException` throws it with message `only <k> left` when short, and throws `IllegalArgumentException("unknown item")` for a missing item. The first line is `item=qty` pairs, then `item n` lines. Print `took n item`, `stock error (item): message` or `other error: message`.
    ''', '''
    Definisikan exception checked `class StockException extends Exception` dengan field `item`. `take(Map<String, Integer> stock, String item, int n) throws StockException` melemparnya dengan pesan `only <k> left` ketika stoknya kurang, dan melempar `IllegalArgumentException("unknown item")` untuk item yang tidak ada. Baris pertama berisi pasangan `item=jumlah`, lalu baris `item n`. Cetak `took n item`, `stock error (item): pesan`, atau `other error: pesan`.
    '''),
    '''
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
            @TODO@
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
    ''',
    '''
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
    ''',
    [('tea=5 cake=1\ntea 3\ntea 3\n', 'took 3 tea\nstock error (tea): only 2 left\n'), ('rice=2\nmilk 1\nrice 2\n', 'other error: unknown item\ntook 2 rice\n'), ('a=0\na 1\n', 'stock error (a): only 0 left\n')],
    ('''
    **Theory.** A checked exception is part of the method signature (`throws StockException`), so every caller must deal with it; the unchecked `IllegalArgumentException` signals misuse. A custom exception can carry data such as the item name.

    **Practice.** `stock.get` returns `null` for a missing key, so test for `null` before comparing (unboxing `null` would throw). Update the map only after both checks pass.
    ''', '''
    **Teori.** Exception checked adalah bagian dari signature method (`throws StockException`), sehingga setiap pemanggil wajib menanganinya; `IllegalArgumentException` yang unchecked menandai pemakaian yang salah. Exception buatan sendiri bisa membawa data seperti nama item.

    **Praktik.** `stock.get` mengembalikan `null` untuk kunci yang tidak ada, jadi uji `null` sebelum membandingkan (membuka `null` akan melempar error). Perbarui map hanya setelah kedua pemeriksaan lolos.
    ''')),
])

exam(L, 'modules', [
  Q(('What is visible to other packages?', 'Apa yang terlihat oleh package lain?'),
    [('Only `public` members (and `protected` to subclasses)', 'Hanya anggota `public` (dan `protected` untuk subclass)'), ('Everything', 'Semuanya'), ('Only static members', 'Hanya anggota static')], 0,
    ('Package-private and private stay hidden.', 'Package-private dan private tetap tersembunyi.')),
  Q(('Which package is imported automatically?', 'Package mana yang diimpor otomatis?'),
    [('`java.util`', '`java.util`'), ('`java.lang`', '`java.lang`'), ('`java.io`', '`java.io`')], 1,
    ('String, Math and Integer live there.', 'String, Math, dan Integer ada di sana.')),
  Q(('Which type represents a date without time or zone?', 'Tipe mana yang merepresentasikan tanggal tanpa jam atau zona?'),
    [('`LocalDate`', '`LocalDate`'), ('`Date`', '`Date`'), ('`Instant`', '`Instant`')], 0,
    ('java.time types are immutable.', 'Tipe java.time tidak bisa diubah.')),
], [
  T(('Due dates', 'Tanggal jatuh tempo'),
    ('''
    Each line is `YYYY-MM-DD days`. Using `java.time.LocalDate`, add the days and print `<due date> (<DAY_OF_WEEK>)`, for example `2026-09-16 (WEDNESDAY)`. Print `invalid date` if `LocalDate.parse` fails.
    ''', '''
    Setiap baris berisi `YYYY-MM-DD hari`. Dengan `java.time.LocalDate`, tambahkan harinya lalu cetak `<tanggal jatuh tempo> (<HARI>)`, misalnya `2026-09-16 (WEDNESDAY)`. Cetak `invalid date` jika `LocalDate.parse` gagal.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static String due(String date, int days) {
            @TODO@
            return date;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNext()) System.out.println(due(in.next(), in.nextInt()));
        }
    }
    ''',
    '''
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
    ''',
    [('2026-08-17 30\n', '2026-09-16 (WEDNESDAY)\n'), ('2026-12-25 7\n2024-02-28 1\n', '2027-01-01 (FRIDAY)\n2024-02-29 (THURSDAY)\n'), ('2026-02-30 1\n', 'invalid date\n')],
    ('''
    **Theory.** The standard library's `java.time` handles month lengths and leap years; `LocalDate` is immutable, so `plusDays` returns a new date. Parsing an impossible date throws `DateTimeParseException`.

    **Practice.** Import from `java.time` and `java.time.format`. `getDayOfWeek()` returns an enum whose name prints in capitals.
    ''', '''
    **Teori.** `java.time` dari pustaka standar menangani panjang bulan dan tahun kabisat; `LocalDate` tidak bisa diubah, jadi `plusDays` mengembalikan tanggal baru. Mengurai tanggal yang mustahil melempar `DateTimeParseException`.

    **Praktik.** Impor dari `java.time` dan `java.time.format`. `getDayOfWeek()` mengembalikan enum yang namanya tercetak dalam huruf kapital.
    ''')),
  T(('Exact money', 'Uang yang tepat'),
    ('''
    Each line is a price and a quantity, such as `19.99 3`. Using `BigDecimal`, print the line total, the 11% tax (rounded HALF_UP to 2 decimals) and the total with tax, separated by spaces. Finally print `grand <sum of totals with tax>`.
    ''', '''
    Setiap baris berisi harga dan jumlah, seperti `19.99 3`. Dengan `BigDecimal`, cetak total baris, pajak 11% (dibulatkan HALF_UP ke 2 desimal), dan total dengan pajak, dipisah spasi. Terakhir cetak `grand <jumlah total dengan pajak>`.
    '''),
    '''
    import java.math.BigDecimal;
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            BigDecimal grand = BigDecimal.ZERO;
            while (in.hasNext()) {
                BigDecimal price = new BigDecimal(in.next());
                int qty = in.nextInt();
                @TODO@
            }
            System.out.println("grand " + grand);
        }
    }
    ''',
    '''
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
    ''',
    [('19.99 3\n', '59.97 6.60 66.57\ngrand 66.57\n'), ('0.10 3\n2.50 1\n', '0.30 0.03 0.33\n2.50 0.28 2.78\ngrand 3.11\n'), ('100 2\n', '200 22.00 222.00\ngrand 222.00\n')],
    ('''
    **Theory.** `BigDecimal` stores decimal digits exactly, so 0.10 × 3 is exactly 0.30, which `double` cannot promise. It is immutable: every operation returns a new value that must be kept.

    **Practice.** Create values from strings (`new BigDecimal("0.11")`), not doubles. Round only the tax with `setScale(2, RoundingMode.HALF_UP)`; the totals keep their natural scale.
    ''', '''
    **Teori.** `BigDecimal` menyimpan digit desimal secara tepat, sehingga 0,10 × 3 tepat 0,30, yang tidak bisa dijanjikan `double`. Ia tidak bisa diubah: setiap operasi mengembalikan nilai baru yang harus disimpan.

    **Praktik.** Buat nilai dari string (`new BigDecimal("0.11")`), bukan dari double. Bulatkan hanya pajaknya dengan `setScale(2, RoundingMode.HALF_UP)`; totalnya mempertahankan skala alaminya.
    ''')),
])

exam(L, 'files', [
  Q(('Which call reads all lines of a file into a list?', 'Pemanggilan mana yang membaca semua baris file ke dalam list?'),
    [('`Files.readAllLines(path)`', '`Files.readAllLines(path)`'), ('`new File(path).lines()`', '`new File(path).lines()`'), ('`System.in.read()`', '`System.in.read()`')], 0,
    ('It throws IOException.', 'Ia melempar IOException.')),
  Q(('Why write processing code against `BufferedReader` instead of a file name?', 'Mengapa menulis kode pengolahan terhadap `BufferedReader` alih-alih nama file?'),
    [('Speed', 'Kecepatan'), ('The same code then works for files, stdin and StringReader in tests', 'Kode yang sama lalu bekerja untuk file, stdin, dan StringReader di tes'), ('Files are deprecated', 'File sudah usang')], 1,
    ('The source becomes interchangeable.', 'Sumbernya menjadi bisa ditukar.')),
  Q(('Which libraries are usual for JSON in Java?', 'Pustaka mana yang biasa dipakai untuk JSON di Java?'),
    [('Jackson or Gson', 'Jackson atau Gson'), ('java.json', 'java.json'), ('JUnit', 'JUnit')], 0,
    ('The JDK has no JSON parser.', 'JDK tidak punya parser JSON.')),
], [
  T(('CSV report', 'Laporan CSV'),
    ('''
    The input is CSV with the header `item,qty,price`. Parse rows into records, skipping rows with a wrong field count or non-numeric values and printing `skip line <n>` (1-based input line). Then print `item,total` rows sorted by total descending (input order on ties).
    ''', '''
    Input berupa CSV dengan header `item,qty,price`. Urai baris menjadi record, lewati baris dengan jumlah field yang salah atau nilai yang bukan angka sambil mencetak `skip line <n>` (nomor baris input mulai 1). Lalu cetak baris `item,total` diurutkan menurut total menurun (urutan input jika seri).
    '''),
    '''
    import java.io.*;
    import java.util.*;

    public class Main {
        record Row(String item, int total) {}

        public static void main(String[] args) throws IOException {
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
            in.readLine(); // header
            List<Row> rows = new ArrayList<>();
            String line;
            int n = 1;
            while ((line = in.readLine()) != null) {
                n++;
                @TODO@
            }
        }
    }
    ''',
    '''
    import java.io.*;
    import java.util.*;

    public class Main {
        record Row(String item, int total) {}

        public static void main(String[] args) throws IOException {
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
            in.readLine(); // header
            List<Row> rows = new ArrayList<>();
            String line;
            int n = 1;
            while ((line = in.readLine()) != null) {
                n++;
                String[] f = line.split(",");
                try {
                    if (f.length != 3) throw new NumberFormatException();
                    rows.add(new Row(f[0], Integer.parseInt(f[1]) * Integer.parseInt(f[2])));
                } catch (NumberFormatException e) {
                    System.out.println("skip line " + n);
                }
            }
            rows.sort(Comparator.comparingInt(Row::total).reversed());
            for (Row r : rows) System.out.println(r.item() + "," + r.total());
        }
    }
    ''',
    [('item,qty,price\ntea,2,5000\ncake,1,18000\n', 'cake,18000\ntea,10000\n'), ('item,qty,price\nrice,x,12000\nmilk,1\nsalt,3,1000\n', 'skip line 2\nskip line 3\nsalt,3000\n'), ('item,qty,price\n', '')],
    ('''
    **Theory.** `BufferedReader.readLine` returns `null` at the end, which ends the loop. A record gives each row a type, so the sorting code reads `Row::total` instead of array indexes. `List.sort` is stable: equal totals keep input order.

    **Practice.** Count lines including the header so reported numbers match the file. Treat a wrong field count like a bad number by throwing the same exception, so one `catch` handles both.
    ''', '''
    **Teori.** `BufferedReader.readLine` mengembalikan `null` di akhir, yang mengakhiri loop. Record memberi setiap baris sebuah tipe, sehingga kode pengurutan membaca `Row::total` alih-alih indeks array. `List.sort` bersifat stabil: total yang sama tetap sesuai urutan input.

    **Praktik.** Hitung baris termasuk header agar nomor yang dilaporkan sesuai file. Perlakukan jumlah field yang salah seperti angka yang salah dengan melempar exception yang sama, sehingga satu `catch` menangani keduanya.
    ''')),
  T(('Write JSON by hand', 'Menulis JSON dengan tangan'),
    ('''
    Each line is `name|age|tags` where tags are comma-separated (possibly empty). Print one JSON object per line: `{"name":"…","age":…,"tags":["…",…]}`. Escape `"` and `\\` in names and tags with a backslash.
    ''', '''
    Setiap baris berisi `nama|umur|tag` dengan tag dipisah koma (boleh kosong). Cetak satu objek JSON per baris: `{"name":"…","age":…,"tags":["…",…]}`. Escape `"` dan `\\` di nama dan tag dengan backslash.
    '''),
    '''
    import java.util.*;

    public class Main {
        static String quote(String s) {
            @TODO@
            return s;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) {
                String[] p = in.nextLine().split("\\\\|", -1);
                System.out.println(quote(p[0]) + p[1] + p[2]);
            }
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static String quote(String s) {
            return "\\"" + s.replace("\\\\", "\\\\\\\\").replace("\\"", "\\\\\\"") + "\\"";
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) {
                String[] p = in.nextLine().split("\\\\|", -1);
                List<String> tags = new ArrayList<>();
                if (!p[2].isEmpty()) for (String t : p[2].split(",")) tags.add(quote(t));
                System.out.println("{\\"name\\":" + quote(p[0]) + ",\\"age\\":" + Integer.parseInt(p[1]) + ",\\"tags\\":[" + String.join(",", tags) + "]}");
            }
        }
    }
    ''',
    [('Sari|24|admin,editor\n', '{"name":"Sari","age":24,"tags":["admin","editor"]}\n'), ('Budi|31|\n', '{"name":"Budi","age":31,"tags":[]}\n'), ('Ana "A"|5|x\\y\n', '{"name":"Ana \\"A\\"","age":5,"tags":["x\\\\y"]}\n')],
    ('''
    **Theory.** JSON strings are quoted, and a quote or backslash inside must be escaped with a backslash. Escape the backslash first, otherwise the escapes added for quotes would be doubled.

    **Practice.** `split("\\\\|", -1)` splits on a literal `|` (it is special in regular expressions) and keeps a trailing empty field. Numbers are written without quotes. For real programs, let Jackson or Gson do this.
    ''', '''
    **Teori.** String JSON diberi tanda kutip, dan tanda kutip atau backslash di dalamnya harus di-escape dengan backslash. Escape backslash lebih dulu, kalau tidak escape yang ditambahkan untuk tanda kutip akan tergandakan.

    **Praktik.** `split("\\\\|", -1)` memecah di `|` literal (karakter itu khusus di regular expression) dan mempertahankan field kosong di akhir. Angka ditulis tanpa tanda kutip. Untuk program sungguhan, biarkan Jackson atau Gson yang mengerjakannya.
    ''')),
])

exam(L, 'functional', [
  Q(('When does a stream pipeline run?', 'Kapan pipeline stream berjalan?'),
    [('When a terminal operation is called', 'Ketika operasi akhir dipanggil'), ('At each map call', 'Di setiap pemanggilan map'), ('At compile time', 'Saat kompilasi')], 0,
    ('Streams are lazy.', 'Stream bersifat malas.')),
  Q(('What does `Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount))` build?', 'Apa yang dibangun `Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount))`?'),
    [('A list of cities', 'List berisi kota'), ('A map from city to total amount', 'Map dari kota ke total nominal'), ('A sum', 'Sebuah jumlah')], 1,
    ('The downstream collector aggregates each group.', 'Collector hilir mengagregasi setiap kelompok.')),
  Q(('What is `String::length`?', 'Apa itu `String::length`?'),
    [('A field', 'Sebuah field'), ('A method reference, like `s -> s.length()`', 'Method reference, seperti `s -> s.length()`'), ('A constant', 'Konstanta')], 1,
    ('Method references are short lambdas.', 'Method reference adalah lambda pendek.')),
], [
  T(('Sales by city', 'Penjualan per kota'),
    ('''
    Each line is `city item amount`. With streams, keep sales of at least 100, sum them per city, and print `city total` from highest to lowest total (A to Z on ties).
    ''', '''
    Setiap baris berisi `kota item nominal`. Dengan stream, simpan penjualan minimal 100, jumlahkan per kota, lalu cetak `kota total` dari total tertinggi ke terendah (A sampai Z jika seri).
    '''),
    '''
    import java.util.*;
    import java.util.stream.*;

    public class Main {
        record Sale(String city, String item, int amount) {}

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Sale> sales = new ArrayList<>();
            while (in.hasNext()) sales.add(new Sale(in.next(), in.next(), in.nextInt()));
            @TODO@
        }
    }
    ''',
    '''
    import java.util.*;
    import java.util.stream.*;

    public class Main {
        record Sale(String city, String item, int amount) {}

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Sale> sales = new ArrayList<>();
            while (in.hasNext()) sales.add(new Sale(in.next(), in.next(), in.nextInt()));
            Map<String, Integer> totals = sales.stream()
                .filter(s -> s.amount() >= 100)
                .collect(Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount)));
            totals.entrySet().stream()
                .sorted(Map.Entry.<String, Integer>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()))
                .forEach(e -> System.out.println(e.getKey() + " " + e.getValue()));
        }
    }
    ''',
    [('west tea 150\neast cake 90\nwest rice 200\neast tea 300\n', 'west 350\neast 300\n'), ('north a 50\n', ''), ('b x 100\na y 100\n', 'a 100\nb 100\n')],
    ('''
    **Theory.** A stream pipeline says what to compute: filter, group, sum. `groupingBy` with the downstream `summingInt` builds the per-city totals in one step.

    **Practice.** Sort the map's entries with `comparingByValue().reversed()` and break ties with `comparingByKey()`. Filtering first means cities with only small sales never appear.
    ''', '''
    **Teori.** Pipeline stream menyatakan apa yang dihitung: saring, kelompokkan, jumlahkan. `groupingBy` dengan collector hilir `summingInt` membangun total per kota dalam satu langkah.

    **Praktik.** Urutkan entri map dengan `comparingByValue().reversed()` dan putuskan yang seri dengan `comparingByKey()`. Menyaring lebih dulu berarti kota yang hanya punya penjualan kecil tidak pernah muncul.
    ''')),
  T(('Lazy primes', 'Bilangan prima yang malas'),
    ('''
    Build an infinite stream of primes with `IntStream.iterate(2, n -> n + 1).filter(Main::isPrime)`. The input is `skip take`; print the selected primes separated by spaces using `skip`, `limit` and `Collectors.joining`.
    ''', '''
    Bangun stream bilangan prima tanpa akhir dengan `IntStream.iterate(2, n -> n + 1).filter(Main::isPrime)`. Input berisi `skip take`; cetak bilangan prima yang terpilih dipisah spasi memakai `skip`, `limit`, dan `Collectors.joining`.
    '''),
    '''
    import java.util.Scanner;
    import java.util.stream.*;

    public class Main {
        static boolean isPrime(int n) {
            @TODO@
            return false;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int skip = in.nextInt(), take = in.nextInt();
            System.out.println(skip + " " + take);
        }
    }
    ''',
    '''
    import java.util.Scanner;
    import java.util.stream.*;

    public class Main {
        static boolean isPrime(int n) {
            if (n < 2) return false;
            for (int d = 2; (long) d * d <= n; d++) {
                if (n % d == 0) return false;
            }
            return true;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int skip = in.nextInt(), take = in.nextInt();
            String primes = IntStream.iterate(2, n -> n + 1)
                .filter(Main::isPrime)
                .skip(skip)
                .limit(take)
                .mapToObj(String::valueOf)
                .collect(Collectors.joining(" "));
            System.out.println(primes);
        }
    }
    ''',
    [('0 5\n', '2 3 5 7 11\n'), ('10 3\n', '31 37 41\n'), ('99 1\n', '541\n')],
    ('''
    **Theory.** `IntStream.iterate` without a limit is infinite, which is fine because streams are lazy: `skip` and `limit` pull only the values they need, then the pipeline stops.

    **Practice.** Trial division up to the square root is enough for `isPrime`. `mapToObj(String::valueOf)` turns numbers into text so `joining` can put spaces between them.
    ''', '''
    **Teori.** `IntStream.iterate` tanpa batas bersifat tanpa akhir, dan itu tidak masalah karena stream bersifat malas: `skip` dan `limit` hanya menarik nilai yang dibutuhkan, lalu pipeline-nya berhenti.

    **Praktik.** Pembagian percobaan sampai akar kuadrat sudah cukup untuk `isPrime`. `mapToObj(String::valueOf)` mengubah angka menjadi teks agar `joining` bisa menaruh spasi di antaranya.
    ''')),
])
