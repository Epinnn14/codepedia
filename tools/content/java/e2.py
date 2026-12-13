import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'java'

exam(L, 'input-output', [
  Q(('What does `readLine()` return when the input has ended?', 'Apa yang dikembalikan `readLine()` ketika input sudah habis?'),
    [('`""`', '`""`'), ('`null`', '`null`'), ('`"EOF"`', '`"EOF"`')], 1,
    ('Loop until it returns null.', 'Ulang sampai ia mengembalikan null.')),
  Q(('Which Scanner call checks whether another int is available?', 'Pemanggilan Scanner mana yang memeriksa apakah masih ada int berikutnya?'),
    [('`hasNextInt()`', '`hasNextInt()`'), ('`nextInt() != null`', '`nextInt() != null`'), ('`isInt()`', '`isInt()`')], 0,
    ('It also returns false when the next token is not a number.', 'Ia juga mengembalikan false ketika token berikutnya bukan angka.')),
  Q(('Which format prints 4500.5 as `4,500.50`?', 'Format mana yang mencetak 4500.5 sebagai `4,500.50`?'),
    [('`%,.2f`', '`%,.2f`'), ('`%.2d`', '`%.2d`'), ('`%,s`', '`%,s`')], 0,
    ('Comma groups thousands, .2 sets decimals.', 'Koma mengelompokkan ribuan, .2 mengatur desimal.')),
], [
  T(('Receipt', 'Struk'),
    ('''
    Each line is `item price qty`. Print one line per item: name left-aligned in 10, `qty x price` left-aligned in 10, line total right-aligned in 10. Then 30 `-` and `TOTAL` left-aligned in 20 followed by the grand total right-aligned in 10.
    ''', '''
    Setiap baris berisi `item harga jumlah`. Cetak satu baris per item: nama rata kiri dalam 10, `jumlah x harga` rata kiri dalam 10, total baris rata kanan dalam 10. Lalu 30 `-` dan `TOTAL` rata kiri dalam 20 diikuti total keseluruhan rata kanan dalam 10.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int total = 0;
            while (in.hasNext()) {
                String name = in.next();
                int price = in.nextInt(), qty = in.nextInt();
                @TODO@
            }
        }
    }
    ''',
    '''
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
                System.out.printf("%-10s%-10s%10d\\n", name, qty + " x " + price, sum);
            }
            System.out.println("-".repeat(30));
            System.out.printf("%-20s%10d\\n", "TOTAL", total);
        }
    }
    ''',
    [('tea 5000 2\ncake 18000 1\n', 'tea       2 x 5000       10000\ncake      1 x 18000      18000\n------------------------------\nTOTAL                    28000\n'),
     ('rice 12000 3\n', 'rice      3 x 12000      36000\n------------------------------\nTOTAL                    36000\n'),
     ('a 1 1\nb 2 2\nc 3 3\n', 'a         1 x 1              1\nb         2 x 2              4\nc         3 x 3              9\n------------------------------\nTOTAL                       14\n')],
    ('''
    **Theory.** `printf` widths make columns: `%-10s` pads on the right, `%10d` on the left. The middle column is one string, so it is built first and then padded.

    **Practice.** `Scanner` reads a word and two numbers per item regardless of line breaks. Keep the running total outside the loop and print the footer after it.
    ''', '''
    **Teori.** Lebar di `printf` membentuk kolom: `%-10s` mengisi di kanan, `%10d` di kiri. Kolom tengah adalah satu string, jadi dibangun dulu baru diisi.

    **Praktik.** `Scanner` membaca satu kata dan dua angka per item tanpa peduli baris baru. Simpan total berjalan di luar loop dan cetak bagian bawah setelahnya.
    ''')),
  T(('Statistics', 'Statistik'),
    ('''
    Read whole numbers separated by spaces or newlines. Print `count <n>`, `min <a>`, `max <b>` and `mean <m>` (2 decimals). With no numbers print only `no data`.
    ''', '''
    Baca bilangan bulat yang dipisah spasi atau baris baru. Cetak `count <n>`, `min <a>`, `max <b>`, dan `mean <m>` (2 desimal). Jika tidak ada angka, cetak hanya `no data`.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int count = 0;
            @TODO@
            System.out.println(count == 0 ? "no data" : "count " + count);
        }
    }
    ''',
    '''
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
            System.out.printf("mean %.2f\\n", (double) sum / count);
        }
    }
    ''',
    [('4 8 15\n16 23 42\n', 'count 6\nmin 4\nmax 42\nmean 18.00\n'), ('7\n', 'count 1\nmin 7\nmax 7\nmean 7.00\n'), ('', 'no data\n')],
    ('''
    **Theory.** Starting `min` at `Integer.MAX_VALUE` and `max` at `Integer.MIN_VALUE` means the first number always replaces them. Casting the sum to `double` before dividing keeps the fraction.

    **Practice.** Track count, sum, min and max in one pass; return early when nothing was read so no meaningless min or max is printed.
    ''', '''
    **Teori.** Memulai `min` dari `Integer.MAX_VALUE` dan `max` dari `Integer.MIN_VALUE` berarti angka pertama selalu menggantikannya. Meng-cast jumlahnya ke `double` sebelum membagi menjaga pecahannya.

    **Praktik.** Lacak jumlah data, total, min, dan maks dalam satu kali jalan; kembali lebih awal ketika tidak ada yang terbaca agar tidak ada min atau maks yang tak bermakna tercetak.
    ''')),
])

exam(L, 'conditionals', [
  Q(('What does a switch expression case `case A, B -> x` do differently from `case A:`?', 'Apa bedanya case switch expression `case A, B -> x` dengan `case A:`?'),
    [('Nothing', 'Tidak ada'), ('No fall-through and it can produce a value', 'Tanpa fall-through dan bisa menghasilkan nilai'), ('It is slower', 'Lebih lambat')], 1,
    ('Arrow cases end by themselves.', 'Case panah berakhir dengan sendirinya.')),
  Q(('What does `case Integer i when i > 0 ->` match?', 'Apa yang dicocokkan `case Integer i when i > 0 ->`?'),
    [('Positive Integers', 'Integer positif'), ('Any Integer', 'Integer apa pun'), ('Only zero', 'Hanya nol')], 0,
    ('`when` adds a guard.', '`when` menambahkan penjaga.')),
  Q(('In a classic switch, what happens without break?', 'Di switch klasik, apa yang terjadi tanpa break?'),
    [('Fall-through into the next case', 'Jatuh ke case berikutnya'), ('A compile error', 'Error kompilasi'), ('Nothing', 'Tidak ada')], 0,
    ('A common source of bugs.', 'Sumber bug yang umum.')),
], [
  T(('Ticket price', 'Harga tiket'),
    ('''
    Each line is `age day` (day is `weekday` or `weekend`). Under 3 is free (`0`), 3 to 12 costs 20000, 60 and over 25000, otherwise 40000; weekends add 10000 to any non-free ticket. Print the price, or `invalid` for an age below 0 or above 130 or an unknown day. Use a switch expression for the day.
    ''', '''
    Setiap baris berisi `umur hari` (hari `weekday` atau `weekend`). Di bawah 3 gratis (`0`), 3 sampai 12 harganya 20000, 60 ke atas 25000, selain itu 40000; akhir pekan menambah 10000 untuk tiket yang tidak gratis. Cetak harganya, atau `invalid` untuk umur di bawah 0 atau di atas 130 atau hari yang tidak dikenal. Pakai switch expression untuk harinya.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static String price(int age, String day) {
            @TODO@
            return "invalid";
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNext()) System.out.println(price(in.nextInt(), in.next()));
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        static String price(int age, String day) {
            int surcharge = switch (day) {
                case "weekday" -> 0;
                case "weekend" -> 10000;
                default -> -1;
            };
            if (age < 0 || age > 130 || surcharge < 0) return "invalid";
            if (age < 3) return "0";
            int base = age <= 12 ? 20000 : age >= 60 ? 25000 : 40000;
            return String.valueOf(base + surcharge);
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNext()) System.out.println(price(in.nextInt(), in.next()));
        }
    }
    ''',
    [('2 weekend\n', '0\n'), ('12 weekday\n13 weekend\n60 weekday\n', '20000\n50000\n25000\n'), ('30 holiday\n-1 weekday\n131 weekend\n', 'invalid\ninvalid\ninvalid\n')],
    ('''
    **Theory.** A switch expression returns a value from the matching arrow case; `default` covers every other string. Chained ternaries pick the base price in one expression, read from left to right.

    **Practice.** Compute the surcharge first so an unknown day can be rejected together with an invalid age. Free tickets return before the surcharge is added.
    ''', '''
    **Teori.** Switch expression mengembalikan nilai dari case panah yang cocok; `default` mencakup string lainnya. Ternary berantai memilih harga dasar dalam satu ekspresi, dibaca dari kiri ke kanan.

    **Praktik.** Hitung biaya tambahan lebih dulu agar hari yang tidak dikenal bisa ditolak bersama umur yang tidak sah. Tiket gratis kembali sebelum biaya tambahan ditambahkan.
    ''')),
  T(('Shapes', 'Bangun datar'),
    ('''
    Each line is `circle r`, `rect w h` or `triangle b h`. Parse it into records of a sealed interface `Shape` and compute the area with a pattern-matching switch. Print the area with 2 decimals, or `unknown shape` for anything else.
    ''', '''
    Setiap baris berisi `circle r`, `rect w h`, atau `triangle b h`. Urai menjadi record dari sealed interface `Shape` lalu hitung luasnya dengan switch pattern matching. Cetak luasnya dengan 2 desimal, atau `unknown shape` untuk lainnya.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        sealed interface Shape permits Circle, Rect, Triangle {}
        record Circle(double r) implements Shape {}
        record Rect(double w, double h) implements Shape {}
        record Triangle(double b, double h) implements Shape {}

        static Shape parse(String line) {
            String[] p = line.split(" ");
            @TODO@
            return null;
        }

        static double area(Shape s) {
            return 0;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) {
                Shape s = parse(in.nextLine());
                System.out.println(s == null ? "unknown shape" : String.format("%.2f", area(s)));
            }
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        sealed interface Shape permits Circle, Rect, Triangle {}
        record Circle(double r) implements Shape {}
        record Rect(double w, double h) implements Shape {}
        record Triangle(double b, double h) implements Shape {}

        static Shape parse(String line) {
            String[] p = line.split(" ");
            return switch (p[0]) {
                case "circle" -> new Circle(Double.parseDouble(p[1]));
                case "rect" -> new Rect(Double.parseDouble(p[1]), Double.parseDouble(p[2]));
                case "triangle" -> new Triangle(Double.parseDouble(p[1]), Double.parseDouble(p[2]));
                default -> null;
            };
        }

        static double area(Shape s) {
            return switch (s) {
                case Circle c -> Math.PI * c.r() * c.r();
                case Rect r -> r.w() * r.h();
                case Triangle t -> t.b() * t.h() / 2;
            };
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) {
                Shape s = parse(in.nextLine());
                System.out.println(s == null ? "unknown shape" : String.format("%.2f", area(s)));
            }
        }
    }
    ''',
    [('circle 1\n', '3.14\n'), ('rect 2 3\ntriangle 4 5\n', '6.00\n10.00\n'), ('hexagon 2\ncircle 2\n', 'unknown shape\n12.57\n')],
    ('''
    **Theory.** Because `Shape` is sealed, the compiler knows the only implementations, so the `switch` in `area` needs no `default` and would fail to compile if a case were missing. Each case binds a typed variable to read the record's fields.

    **Practice.** Parse with a switch on the first word and return `null` for unknown names; the caller checks for `null` before computing the area.
    ''', '''
    **Teori.** Karena `Shape` bersifat sealed, compiler tahu semua implementasinya, sehingga `switch` di `area` tidak butuh `default` dan akan gagal dikompilasi jika ada case yang terlewat. Setiap case mengikat variabel bertipe untuk membaca field record-nya.

    **Praktik.** Urai dengan switch pada kata pertama dan kembalikan `null` untuk nama yang tidak dikenal; pemanggil memeriksa `null` sebelum menghitung luas.
    ''')),
])

exam(L, 'loops', [
  Q(('Which loop runs its body at least once?', 'Loop mana yang menjalankan isinya minimal sekali?'),
    [('`while`', '`while`'), ('`do-while`', '`do-while`'), ('`for`', '`for`')], 1,
    ('The check comes after the body.', 'Pemeriksaannya setelah isi.')),
  Q(('What happens when you remove from a list inside an enhanced for?', 'Apa yang terjadi ketika menghapus dari list di dalam enhanced for?'),
    [('It works', 'Berhasil'), ('ConcurrentModificationException', 'ConcurrentModificationException'), ('The loop restarts', 'Loop-nya diulang')], 1,
    ('Use removeIf or an Iterator.', 'Pakai removeIf atau Iterator.')),
  Q(('What does `continue` do?', 'Apa yang dilakukan `continue`?'),
    [('Leaves the loop', 'Keluar dari loop'), ('Skips to the next round', 'Melompat ke putaran berikutnya'), ('Pauses', 'Menjeda')], 1,
    ('`break` leaves the loop.', '`break` keluar dari loop.')),
], [
  T(('FizzBuzz range', 'FizzBuzz dalam rentang'),
    ('''
    The input holds `from to`. For each number from `from` up to `to` (inclusive), print `FizzBuzz` if divisible by 15, `Fizz` by 3, `Buzz` by 5, otherwise the number. Print nothing if `from > to`.
    ''', '''
    Input berisi `dari sampai`. Untuk setiap angka dari `dari` naik sampai `sampai` (inklusif), cetak `FizzBuzz` jika habis dibagi 15, `Fizz` jika habis dibagi 3, `Buzz` jika habis dibagi 5, selain itu angkanya. Jangan cetak apa pun jika `dari > sampai`.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int from = in.nextInt(), to = in.nextInt();
            @TODO@
        }
    }
    ''',
    '''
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
    ''',
    [('9 15\n', 'Fizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n'), ('1 2\n', '1\n2\n'), ('5 3\n', '')],
    ('''
    **Theory.** A `for` whose condition is false at the start never runs, which handles `from > to` without an extra check. Chained ternaries read top to bottom like an `if`/`else if` chain.

    **Practice.** Test 15 before 3 and 5, because multiples of 15 are multiples of both.
    ''', '''
    **Teori.** `for` yang kondisinya salah sejak awal tidak pernah berjalan, sehingga `dari > sampai` tertangani tanpa pemeriksaan tambahan. Ternary berantai terbaca dari atas ke bawah seperti rangkaian `if`/`else if`.

    **Praktik.** Uji 15 sebelum 3 dan 5, karena kelipatan 15 adalah kelipatan keduanya.
    ''')),
  T(('First repeated word', 'Kata pertama yang berulang'),
    ('''
    Read words (case-insensitive) across all lines. Print the first word that appears a second time, in lower case, with the 1-based position of that second appearance: `<word> at <pos>`. If no word repeats, print `no repeats`.
    ''', '''
    Baca kata-kata (tanpa membedakan huruf besar kecil) di semua baris. Cetak kata pertama yang muncul untuk kedua kalinya, dalam huruf kecil, beserta posisi (mulai 1) kemunculan kedua itu: `<kata> at <posisi>`. Jika tidak ada yang berulang, cetak `no repeats`.
    '''),
    '''
    import java.util.*;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Set<String> seen = new HashSet<>();
            String answer = "no repeats";
            @TODO@
            System.out.println(answer);
        }
    }
    ''',
    '''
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
    ''',
    [('the cat saw The dog\n', 'the at 4\n'), ('one two\nthree two one\n', 'two at 4\n'), ('all different words\n', 'no repeats\n')],
    ('''
    **Theory.** `Set.add` returns `false` when the value is already there, so one call both checks and records a word. `Scanner.next()` reads words across line breaks.

    **Practice.** Count positions as you read, lower-case before comparing, and `break` at the first repeat so the rest of the input is never read.
    ''', '''
    **Teori.** `Set.add` mengembalikan `false` ketika nilainya sudah ada, jadi satu pemanggilan sekaligus memeriksa dan mencatat sebuah kata. `Scanner.next()` membaca kata lintas baris.

    **Praktik.** Hitung posisi sambil membaca, ubah ke huruf kecil sebelum membandingkan, dan `break` di pengulangan pertama agar sisa input tidak pernah dibaca.
    ''')),
])

exam(L, 'functions', [
  Q(('How does Java offer a shorter call without default parameters?', 'Bagaimana Java menyediakan pemanggilan yang lebih pendek tanpa parameter bawaan?'),
    [('Overloading', 'Overloading'), ('Optional parameters with `?`', 'Parameter opsional dengan `?`'), ('Macros', 'Makro')], 0,
    ('A shorter overload calls the full one.', 'Overload yang lebih pendek memanggil yang lengkap.')),
  Q(('What does `int... nums` receive?', 'Apa yang diterima `int... nums`?'),
    [('One int', 'Satu int'), ('Any number of ints as an array', 'Int berapa pun sebagai array'), ('A list', 'Sebuah list')], 1,
    ('It is a varargs parameter.', 'Itu parameter varargs.')),
  Q(('A method does `n = n * 2` on its int parameter. What does the caller see?', 'Sebuah method melakukan `n = n * 2` pada parameter int-nya. Apa yang dilihat pemanggil?'),
    [('The doubled value', 'Nilai yang digandakan'), ('No change', 'Tidak berubah'), ('A compile error', 'Error kompilasi')], 1,
    ('Primitives are passed as copies.', 'Primitif dioper sebagai salinan.')),
], [
  T(('Stats with varargs', 'Statistik dengan varargs'),
    ('''
    Write `static double[] stats(double... nums)` returning `{min, max, mean}`, or an empty array for no numbers. Each input line holds numbers; print the three values with 2 decimals separated by spaces, or `empty` for a blank line.
    ''', '''
    Tulis `static double[] stats(double... nums)` yang mengembalikan `{min, max, rata-rata}`, atau array kosong ketika tidak ada angka. Setiap baris input berisi angka-angka; cetak ketiga nilainya dengan 2 desimal dipisah spasi, atau `empty` untuk baris kosong.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static double[] stats(double... nums) {
            @TODO@
            return new double[0];
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) {
                String line = in.nextLine().strip();
                String[] parts = line.isEmpty() ? new String[0] : line.split("\\\\s+");
                double[] nums = new double[parts.length];
                for (int i = 0; i < parts.length; i++) nums[i] = Double.parseDouble(parts[i]);
                double[] s = stats(nums);
                System.out.println(s.length == 0 ? "empty" : String.format("%.2f %.2f %.2f", s[0], s[1], s[2]));
            }
        }
    }
    ''',
    '''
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
                String[] parts = line.isEmpty() ? new String[0] : line.split("\\\\s+");
                double[] nums = new double[parts.length];
                for (int i = 0; i < parts.length; i++) nums[i] = Double.parseDouble(parts[i]);
                double[] s = stats(nums);
                System.out.println(s.length == 0 ? "empty" : String.format("%.2f %.2f %.2f", s[0], s[1], s[2]));
            }
        }
    }
    ''',
    [('3 9 6\n', '3.00 9.00 6.00\n'), ('2.5\n\n-1 1\n', '2.50 2.50 2.50\nempty\n-1.00 1.00 0.00\n'), ('10 20 30 40\n', '10.00 40.00 25.00\n')],
    ('''
    **Theory.** A varargs parameter is an array inside the method, so an existing `double[]` can be passed directly. Returning an empty array (never `null`) lets the caller test `length`.

    **Practice.** Seed `min` and `max` with the first element, then loop once to update them and the sum. Check for no numbers before touching `nums[0]`.
    ''', '''
    **Teori.** Parameter varargs adalah array di dalam method, jadi `double[]` yang sudah ada bisa dioper langsung. Mengembalikan array kosong (jangan pernah `null`) membuat pemanggil bisa menguji `length`.

    **Praktik.** Isi awal `min` dan `max` dengan elemen pertama, lalu ulang sekali untuk memperbarui keduanya dan totalnya. Periksa ketiadaan angka sebelum menyentuh `nums[0]`.
    ''')),
  T(('Recursive digits', 'Digit secara rekursif'),
    ('''
    Write recursive methods `digitSum(long n)` (sum of decimal digits) and `digitalRoot(long n)` (repeat the digit sum until one digit remains). For each non-negative number in the input print `n: sum root`.
    ''', '''
    Tulis method rekursif `digitSum(long n)` (jumlah digit desimal) dan `digitalRoot(long n)` (ulangi jumlah digit sampai tersisa satu digit). Untuk setiap angka tidak negatif di input cetak `n: jumlah akar`.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static long digitSum(long n) {
            @TODO@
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
    ''',
    '''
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
    ''',
    [('98765\n', '98765: 35 8\n'), ('0\n7\n', '0: 0 0\n7: 7 7\n'), ('9999999999\n', '9999999999: 90 9\n')],
    ('''
    **Theory.** Each recursive call works on a smaller problem (`n / 10`), and the base case (`n < 10`) stops it. `digitalRoot` calls `digitSum`, then itself, until a single digit remains.

    **Practice.** `n % 10` is the last digit and `n / 10` drops it. Use `long` so ten-digit inputs fit.
    ''', '''
    **Teori.** Setiap pemanggilan rekursif mengerjakan masalah yang lebih kecil (`n / 10`), dan base case (`n < 10`) menghentikannya. `digitalRoot` memanggil `digitSum`, lalu dirinya sendiri, sampai tersisa satu digit.

    **Praktik.** `n % 10` adalah digit terakhir dan `n / 10` membuangnya. Pakai `long` agar input sepuluh digit muat.
    ''')),
])
