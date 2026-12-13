import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'java'

exam(L, 'intro', [
  Q(('What must the public class in `Main.java` be called?', 'Harus bernama apa class publik di `Main.java`?'),
    [('Anything', 'Apa saja'), ('`Main`', '`Main`'), ('`main`', '`main`')], 1,
    ('The file name matches the public class.', 'Nama file sama dengan class publiknya.')),
  Q(('What is the difference between `print` and `println`?', 'Apa perbedaan `print` dan `println`?'),
    [('None', 'Tidak ada'), ('`println` ends the line', '`println` mengakhiri baris'), ('`print` adds a space', '`print` menambah spasi')], 1,
    ('Use `print` to keep writing on the same line.', 'Pakai `print` untuk terus menulis di baris yang sama.')),
  Q(('What does `"2 + 3 = " + 2 + 3` produce?', 'Apa hasil `"2 + 3 = " + 2 + 3`?'),
    [('`2 + 3 = 5`', '`2 + 3 = 5`'), ('`2 + 3 = 23`', '`2 + 3 = 23`'), ('A compile error', 'Error kompilasi')], 1,
    ('Wrap the sum in parentheses.', 'Bungkus penjumlahannya dengan tanda kurung.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to Java.` and `<name> has <n> letters.` where `n` is the length of the name.
    ''', '''
    Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Java.`, dan `<nama> has <n> letters.` dengan `n` panjang nama itu.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            String name = in.nextLine();
            @TODO@
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            String name = in.nextLine();
            System.out.println("Hello, " + name + "!");
            System.out.println("Welcome to Java.");
            System.out.println(name + " has " + name.length() + " letters.");
        }
    }
    ''',
    [('Sari\n', 'Hello, Sari!\nWelcome to Java.\nSari has 4 letters.\n'), ('Budi Santoso\n', 'Hello, Budi Santoso!\nWelcome to Java.\nBudi Santoso has 12 letters.\n'), ('X\n', 'Hello, X!\nWelcome to Java.\nX has 1 letters.\n')],
    ('''
    **Theory.** `Scanner.nextLine()` reads the whole first line, spaces included. `length()` is a method on `String` (with parentheses), unlike an array's `length` field.

    **Practice.** Each `println` prints one line. `+` joins the name and the number into one string; the output is compared line by line, so spelling and punctuation must match.
    ''', '''
    **Teori.** `Scanner.nextLine()` membaca seluruh baris pertama, termasuk spasi. `length()` adalah method pada `String` (dengan tanda kurung), berbeda dengan field `length` milik array.

    **Praktik.** Setiap `println` mencetak satu baris. `+` menggabungkan nama dan angka menjadi satu string; output dibandingkan baris demi baris, jadi ejaan dan tanda baca harus sama persis.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            String name = new Scanner(System.in).nextLine();
            @TODO@
            System.out.println(name);
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            String name = new Scanner(System.in).nextLine();
            String border = "+" + "-".repeat(name.length() + 2) + "+";
            System.out.println(border);
            System.out.println("| " + name + " |");
            System.out.println(border);
        }
    }
    ''',
    [('Sari\n', '+------+\n| Sari |\n+------+\n'), ('Go\n', '+----+\n| Go |\n+----+\n'), ('Java 21\n', '+---------+\n| Java 21 |\n+---------+\n')],
    ('''
    **Theory.** `String.repeat(n)` builds a string of `n` copies; strings are joined with `+`. Storing the border in a variable avoids writing the same expression twice.

    **Practice.** The border is two characters longer than the name because of the spaces inside the box. Count the dashes in the expected output to check your formula.
    ''', '''
    **Teori.** `String.repeat(n)` membangun string berisi `n` salinan; string digabung dengan `+`. Menyimpan garis tepi di variabel menghindari menulis ekspresi yang sama dua kali.

    **Praktik.** Garis tepinya dua karakter lebih panjang dari nama karena spasi di dalam kotak. Hitung tanda strip di output yang diharapkan untuk memeriksa rumusmu.
    ''')),
])

exam(L, 'variables', [
  Q(('Which type holds `10_000_000_000`?', 'Tipe mana yang menampung `10_000_000_000`?'),
    [('`int`', '`int`'), ('`long` (written with L)', '`long` (ditulis dengan L)'), ('`short`', '`short`')], 1,
    ('int stops at about 2.1 billion.', 'int berhenti di sekitar 2,1 miliar.')),
  Q(('What does `Integer.parseInt("x")` do?', 'Apa yang dilakukan `Integer.parseInt("x")`?'),
    [('Returns 0', 'Mengembalikan 0'), ('Throws NumberFormatException', 'Melempar NumberFormatException'), ('Returns null', 'Mengembalikan null')], 1,
    ('Catch it to handle bad input.', 'Tangkap untuk menangani input yang salah.')),
  Q(('What does `final int x = 5;` prevent?', 'Apa yang dicegah `final int x = 5;`?'),
    [('Reading x', 'Membaca x'), ('Assigning x again', 'Memberi nilai baru ke x'), ('Printing x', 'Mencetak x')], 1,
    ('final variables are assigned once.', 'Variabel final diisi sekali.')),
], [
  T(('Safe numbers', 'Angka yang aman'),
    ('''
    For each input line print `<n> doubled is <2n>` when the line is a whole number (use `Integer.parseInt` on the stripped line), otherwise `"<text>" is not a number` with the original line in quotes.
    ''', '''
    Untuk setiap baris input cetak `<n> doubled is <2n>` jika barisnya bilangan bulat (pakai `Integer.parseInt` pada baris yang sudah di-strip), selain itu `"<teks>" is not a number` dengan baris aslinya dalam tanda kutip.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static String describe(String line) {
            @TODO@
            return line;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) System.out.println(describe(in.nextLine()));
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        static String describe(String line) {
            try {
                int n = Integer.parseInt(line.strip());
                return n + " doubled is " + (n * 2);
            } catch (NumberFormatException e) {
                return "\\"" + line + "\\" is not a number";
            }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) System.out.println(describe(in.nextLine()));
        }
    }
    ''',
    [('21\n', '21 doubled is 42\n'), ('abc\n-4\n', '"abc" is not a number\n-4 doubled is -8\n'), ('3.5\n 7 \n', '"3.5" is not a number\n7 doubled is 14\n')],
    ('''
    **Theory.** Parsing text can fail, and Java signals that with an exception rather than a special value. `NumberFormatException` is unchecked, so catching it is your choice.

    **Practice.** Strip first so ` 7 ` is accepted, and put the parse inside `try`. Escape quotes inside a Java string with `\\"`.
    ''', '''
    **Teori.** Mengurai teks bisa gagal, dan Java menandainya dengan exception, bukan nilai khusus. `NumberFormatException` termasuk unchecked, jadi menangkapnya adalah pilihanmu.

    **Praktik.** Strip lebih dulu agar ` 7 ` diterima, dan taruh penguraiannya di dalam `try`. Escape tanda kutip di dalam string Java dengan `\\"`.
    ''')),
  T(('Big totals', 'Total besar'),
    ('''
    Read whole numbers (any amount, separated by spaces or newlines) that may be close to the `int` limit. Print their sum and their product modulo 1,000,000,007, one per line. Use `long` so nothing overflows.
    ''', '''
    Baca bilangan bulat (berapa pun banyaknya, dipisah spasi atau baris baru) yang mungkin mendekati batas `int`. Cetak jumlahnya dan hasil kalinya modulo 1.000.000.007, masing-masing satu baris. Pakai `long` agar tidak ada yang meluap.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            final long MOD = 1_000_000_007L;
            long sum = 0, product = 1;
            while (in.hasNextLong()) {
                long n = in.nextLong();
                @TODO@
            }
            System.out.println(sum);
            System.out.println(product);
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            final long MOD = 1_000_000_007L;
            long sum = 0, product = 1;
            while (in.hasNextLong()) {
                long n = in.nextLong();
                sum += n;
                product = product * (n % MOD) % MOD;
            }
            System.out.println(sum);
            System.out.println(product);
        }
    }
    ''',
    [('2147483647 2147483647\n', '4294967294\n850618742\n'), ('3 4 5\n', '12\n60\n'), ('1000000007\n2\n', '1000000009\n0\n')],
    ('''
    **Theory.** `int` overflows silently at about 2.1 billion; `long` reaches about 9.2 × 10¹⁸. Even a `long` would overflow when multiplying many large numbers, so the product is kept small with `% MOD` after every step.

    **Practice.** Reduce `n` first (`n % MOD`), multiply, then reduce again. `final` marks `MOD` as a constant that cannot be reassigned by mistake.
    ''', '''
    **Teori.** `int` meluap diam-diam di sekitar 2,1 miliar; `long` mencapai sekitar 9,2 × 10¹⁸. Bahkan `long` akan meluap ketika mengalikan banyak angka besar, jadi hasil kalinya dijaga tetap kecil dengan `% MOD` setelah setiap langkah.

    **Praktik.** Kecilkan `n` dulu (`n % MOD`), kalikan, lalu kecilkan lagi. `final` menandai `MOD` sebagai konstanta yang tidak bisa diberi nilai baru secara tidak sengaja.
    ''')),
])

exam(L, 'operators', [
  Q(('What does `"a" == new String("a")` give?', 'Apa hasil `"a" == new String("a")`?'),
    [('`true`', '`true`'), ('`false`', '`false`'), ('A compile error', 'Error kompilasi')], 1,
    ('Different objects; use equals for content.', 'Objek berbeda; pakai equals untuk isinya.')),
  Q(('What is `-7 % 3` in Java?', 'Berapa `-7 % 3` di Java?'),
    [('`2`', '`2`'), ('`-1`', '`-1`'), ('`1`', '`1`')], 1,
    ('The sign follows the left side; Math.floorMod gives 2.', 'Tandanya mengikuti sisi kiri; Math.floorMod memberi 2.')),
  Q(('What does `x > 0 ? "pos" : "non-pos"` evaluate to when x is 0?', 'Apa hasil `x > 0 ? "pos" : "non-pos"` ketika x bernilai 0?'),
    [('`"pos"`', '`"pos"`'), ('`"non-pos"`', '`"non-pos"`'), ('An error', 'Error')], 1,
    ('The ternary picks the second value when the condition is false.', 'Ternary memilih nilai kedua ketika kondisinya false.')),
], [
  T(('Change in coins', 'Uang kembalian dalam koin'),
    ('''
    Read an amount of rupiah. Using as many 1000 coins as possible, then 500, then 100, print one line per coin type used as `<coin> x <count>`, largest first, then `rest <r>` (always printed).
    ''', '''
    Baca jumlah rupiah. Dengan memakai koin 1000 sebanyak mungkin, lalu 500, lalu 100, cetak satu baris per jenis koin yang dipakai sebagai `<koin> x <jumlah>`, dari yang terbesar, lalu `rest <r>` (selalu dicetak).
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            int amount = new Scanner(System.in).nextInt();
            int[] coins = {1000, 500, 100};
            @TODO@
            System.out.println("rest " + amount);
        }
    }
    ''',
    '''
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
    ''',
    [('2750\n', '1000 x 2\n500 x 1\n100 x 2\nrest 50\n'), ('99\n', 'rest 99\n'), ('600\n', '500 x 1\n100 x 1\nrest 0\n')],
    ('''
    **Theory.** With two `int`s, `/` is whole-number division and `%` the remainder, exactly what a change machine computes. `%=` updates the amount in place.

    **Practice.** Go from the largest coin down and skip coins with a count of 0. The remainder is printed last, after the loop.
    ''', '''
    **Teori.** Dengan dua `int`, `/` adalah pembagian bulat dan `%` sisanya, persis yang dihitung mesin kembalian. `%=` memperbarui jumlahnya di tempat.

    **Praktik.** Mulai dari koin terbesar ke bawah dan lewati koin dengan jumlah 0. Sisanya dicetak terakhir, setelah loop.
    ''')),
  T(('Compare strings', 'Membandingkan string'),
    ('''
    Each line holds two words. Print `same` if they are equal, `same ignoring case` if they differ only in case, otherwise `<first> before <second>` or `<second> before <first>` by dictionary order (`compareTo`).
    ''', '''
    Setiap baris berisi dua kata. Cetak `same` jika keduanya sama, `same ignoring case` jika hanya berbeda huruf besar kecil, selain itu `<pertama> before <kedua>` atau `<kedua> before <pertama>` menurut urutan kamus (`compareTo`).
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static String compare(String a, String b) {
            @TODO@
            return "same";
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNext()) System.out.println(compare(in.next(), in.next()));
        }
    }
    ''',
    '''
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
    ''',
    [('java java\n', 'same\n'), ('Java JAVA\napple banana\n', 'same ignoring case\napple before banana\n'), ('pear apple\nZebra apple\n', 'apple before pear\nZebra before apple\n')],
    ('''
    **Theory.** `equals` compares content, `==` only identity, so `equals` is the right test. `compareTo` returns negative, zero or positive, and upper-case letters sort before lower case.

    **Practice.** Check the most specific case first (exactly equal), then case-insensitive equality, then order with the ternary operator.
    ''', '''
    **Teori.** `equals` membandingkan isi, `==` hanya identitas, jadi `equals` adalah uji yang tepat. `compareTo` mengembalikan negatif, nol, atau positif, dan huruf kapital diurutkan sebelum huruf kecil.

    **Praktik.** Periksa kasus paling spesifik lebih dulu (persis sama), lalu kesamaan tanpa membedakan huruf besar kecil, lalu urutan dengan operator ternary.
    ''')),
])

exam(L, 'strings', [
  Q(('What does `"  a b  ".strip().split(" ")` return?', 'Apa hasil `"  a b  ".strip().split(" ")`?'),
    [('`[a, b]`', '`[a, b]`'), ('`["", "", a, b]`', '`["", "", a, b]`'), ('`[a b]`', '`[a b]`')], 0,
    ('strip removes the outer spaces first.', 'strip membuang spasi luar lebih dulu.')),
  Q(('Why use StringBuilder in a loop?', 'Mengapa memakai StringBuilder di dalam loop?'),
    [('It avoids creating a new string every time', 'Ia menghindari pembuatan string baru setiap kali'), ('Strings cannot be joined', 'String tidak bisa digabung'), ('It sorts', 'Ia mengurutkan')], 0,
    ('Strings are immutable.', 'String tidak bisa diubah.')),
  Q(('What does `"%-5s|".formatted("ab")` give?', 'Apa hasil `"%-5s|".formatted("ab")`?'),
    [('`ab   |`', '`ab   |`'), ('`   ab|`', '`   ab|`'), ('`ab|`', '`ab|`')], 0,
    ('A minus sign left-aligns.', 'Tanda minus membuat rata kiri.')),
], [
  T(('Title case', 'Huruf awal kapital'),
    ('''
    For each line print it in title case: words are separated by runs of spaces; each word gets an upper-case first letter and lower-case rest; words are joined by single spaces.
    ''', '''
    Untuk setiap baris cetak dalam bentuk huruf awal kapital: kata-kata dipisah rangkaian spasi; setiap kata mendapat huruf pertama kapital dan sisanya huruf kecil; kata digabung dengan satu spasi.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static String titleCase(String line) {
            @TODO@
            return line;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) System.out.println(titleCase(in.nextLine()));
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        static String titleCase(String line) {
            StringBuilder sb = new StringBuilder();
            for (String w : line.strip().split("\\\\s+")) {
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
    ''',
    [('nasi goreng spesial\n', 'Nasi Goreng Spesial\n'), ('  hELLO   wORLD  \n', 'Hello World\n'), ('a\nJAVA is FUN\n', 'A\nJava Is Fun\n')],
    ('''
    **Theory.** Strings are immutable, so each step (`strip`, `split`, `substring`, `toLowerCase`) returns a new string; `StringBuilder` collects the result efficiently.

    **Practice.** Split on `\\\\s+` to treat runs of spaces as one separator, add a space only between words, and build each word from its upper-cased first character plus the lower-cased rest.
    ''', '''
    **Teori.** String tidak bisa diubah, jadi setiap langkah (`strip`, `split`, `substring`, `toLowerCase`) mengembalikan string baru; `StringBuilder` mengumpulkan hasilnya dengan efisien.

    **Praktik.** Pecah dengan `\\\\s+` agar rangkaian spasi dianggap satu pemisah, tambahkan spasi hanya di antara kata, dan bangun setiap kata dari karakter pertamanya yang dikapitalkan ditambah sisanya dalam huruf kecil.
    ''')),
  T(('Palindromes', 'Palindrom'),
    ('''
    For each line, ignore everything that is not a letter or digit and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`. A line with no letters or digits counts as `yes`.
    ''', '''
    Untuk setiap baris, abaikan semua yang bukan huruf atau angka dan abaikan huruf besar kecil. Cetak `yes` jika yang tersisa terbaca sama dari belakang, selain itu `no`. Baris tanpa huruf atau angka dihitung `yes`.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static boolean isPalindrome(String s) {
            @TODO@
            return false;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) System.out.println(isPalindrome(in.nextLine()) ? "yes" : "no");
        }
    }
    ''',
    '''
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
    ''',
    [('Kasur ini rusak\n', 'yes\n'), ('A man, a plan, a canal: Panama!\nhello\n', 'yes\nno\n'), ('?!\nRacecar 2\n', 'yes\nno\n')],
    ('''
    **Theory.** `Character.isLetterOrDigit` and `toLowerCase` work per character; `StringBuilder.reverse()` reverses in place, so take the forward string before reversing.

    **Practice.** Normalise first (keep letters and digits, lower case), then compare the text with its reverse using `equals`, never `==`.
    ''', '''
    **Teori.** `Character.isLetterOrDigit` dan `toLowerCase` bekerja per karakter; `StringBuilder.reverse()` membalik di tempat, jadi ambil string maju sebelum membalik.

    **Praktik.** Normalkan dulu (simpan huruf dan angka, huruf kecil), lalu bandingkan teks dengan kebalikannya memakai `equals`, jangan pernah `==`.
    ''')),
])
