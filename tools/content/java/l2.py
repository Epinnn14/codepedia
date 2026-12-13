import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'java'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('printf and String.format, reading input with Scanner and BufferedReader, reading until the input ends, and handling bad numbers.',
   'printf dan String.format, membaca input dengan Scanner dan BufferedReader, membaca sampai input habis, dan menangani angka yang salah.'),
  20, [
  M('''
  ## Output

  `System.out.println` prints a line; `System.out.printf` prints formatted text with the same specifiers as `String.format` (`%-10s`, `%8d`, `%.2f`, `%,d`). `System.err` is the error stream for diagnostics.
  ''', '''
  ## Output

  `System.out.println` mencetak satu baris; `System.out.printf` mencetak teks terformat dengan specifier yang sama seperti `String.format` (`%-10s`, `%8d`, `%.2f`, `%,d`). `System.err` adalah aliran error untuk pesan diagnostik.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String[] names = {"Coffee", "Croissant", "Water"};
          int[] prices = {18000, 22500, 5000};
          int total = 0;
          for (int i = 0; i < names.length; i++) {
              System.out.printf("%-10s%,10d%n", names[i], prices[i]);
              total += prices[i];
          }
          System.out.printf("%-10s%,10d%n", "Total", total);
      }
  }
  '''),
  M('''
  ## Reading with Scanner

  `Scanner` wraps an input source (here `System.in`, the box under the editor) and reads it piece by piece: `nextLine()` reads a whole line, `next()` one word, `nextInt()` and `nextDouble()` a number. `hasNextLine()` and `hasNextInt()` ask whether more input is available, which is how you read until the input ends.
  ''', '''
  ## Membaca dengan Scanner

  `Scanner` membungkus sebuah sumber input (di sini `System.in`, kotak di bawah editor) dan membacanya sepotong demi sepotong: `nextLine()` membaca satu baris utuh, `next()` satu kata, `nextInt()` dan `nextDouble()` sebuah angka. `hasNextLine()` dan `hasNextInt()` bertanya apakah masih ada input, begitulah cara membaca sampai input habis.
  '''),
  R('''
  import java.util.Scanner;

  public class Main {
      public static void main(String[] args) {
          Scanner in = new Scanner(System.in);
          System.out.print("Your name? ");
          String name = in.nextLine();
          System.out.print("Your age? ");
          int age = in.nextInt();
          System.out.println();
          System.out.println("Hi " + name + ", next year you will be " + (age + 1));

          int sum = 0, count = 0;
          while (in.hasNextInt()) {
              sum += in.nextInt();
              count++;
          }
          System.out.println(count + " more numbers, sum " + sum);
      }
  }
  ''', 'Sari Dewi\n24\n4 8 15\n16 23\n'),
  M('''
  A classic trap: after `nextInt()` the rest of that line (its newline) is still waiting, so a following `nextLine()` returns an empty string. Either read everything with `nextLine()` and convert, or call an extra `nextLine()` to skip the rest of the line.

  ## Reading lines with BufferedReader

  For line-by-line processing, `BufferedReader.readLine()` is fast and simple: it returns `null` at the end of the input. It can throw `IOException`, so `main` declares `throws IOException` (lesson 13).
  ''', '''
  Jebakan klasik: setelah `nextInt()`, sisa baris itu (karakter baris barunya) masih menunggu, sehingga `nextLine()` berikutnya mengembalikan string kosong. Baca semuanya dengan `nextLine()` lalu konversi, atau panggil `nextLine()` tambahan untuk melewati sisa barisnya.

  ## Membaca baris dengan BufferedReader

  Untuk pemrosesan baris demi baris, `BufferedReader.readLine()` cepat dan sederhana: ia mengembalikan `null` di akhir input. Ia bisa melempar `IOException`, jadi `main` menyatakan `throws IOException` (pelajaran 13).
  '''),
  R('''
  import java.io.BufferedReader;
  import java.io.IOException;
  import java.io.InputStreamReader;

  public class Main {
      public static void main(String[] args) throws IOException {
          BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
          String line;
          int lineNo = 0;
          while ((line = in.readLine()) != null) {
              lineNo++;
              String[] words = line.isBlank() ? new String[0] : line.strip().split("\\\\s+");
              System.out.printf("%d: %s (%d words)%n", lineNo, line.toUpperCase(), words.length);
          }
      }
  }
  ''', 'hello world\n\nJava is  fun\n'),
  M('''
  ## Handling bad numbers

  `Integer.parseInt` throws a `NumberFormatException` when the text is not a number. Catch it to report the problem and continue with the next line.
  ''', '''
  ## Menangani angka yang salah

  `Integer.parseInt` melempar `NumberFormatException` ketika teksnya bukan angka. Tangkap untuk melaporkan masalahnya lalu lanjut ke baris berikutnya.
  '''),
  R('''
  import java.util.Scanner;

  public class Main {
      public static void main(String[] args) {
          Scanner in = new Scanner(System.in);
          while (in.hasNextLine()) {
              String[] parts = in.nextLine().strip().split("\\\\s+");
              String name = parts[0];
              try {
                  int total = 0;
                  for (int i = 1; i < parts.length; i++) total += Integer.parseInt(parts[i]);
                  System.out.printf("%s: %.1f%n", name, (double) total / (parts.length - 1));
              } catch (NumberFormatException e) {
                  System.err.println("skipping " + name + ": not all scores are numbers");
              }
          }
      }
  }
  ''', 'Sari 85 92 78\nBudi 70 x\nCici 100\n'),
], [
  Q(('Which reads a whole line from a Scanner?', 'Mana yang membaca satu baris utuh dari Scanner?'),
    [('`next()`', '`next()`'), ('`nextLine()`', '`nextLine()`'), ('`nextInt()`', '`nextInt()`')], 1,
    ('`next()` reads one word.', '`next()` membaca satu kata.')),
  Q(('What does `readLine()` return at the end of the input?', 'Apa yang dikembalikan `readLine()` di akhir input?'),
    [('`""`', '`""`'), ('`null`', '`null`'), ('It throws', 'Melempar error')], 1,
    ('Loop with `while ((line = in.readLine()) != null)`.', 'Ulang dengan `while ((line = in.readLine()) != null)`.')),
  Q(('Why can `nextLine()` return "" right after `nextInt()`?', 'Mengapa `nextLine()` bisa mengembalikan "" tepat setelah `nextInt()`?'),
    [('A bug in Java', 'Bug di Java'), ('The rest of the number’s line is still waiting', 'Sisa baris dari angka itu masih menunggu'), ('Input is empty', 'Input kosong')], 1,
    ('Skip it with an extra nextLine().', 'Lewati dengan nextLine() tambahan.')),
  Q(('What does `%,d` do?', 'Apa yang dilakukan `%,d`?'),
    [('Prints a comma', 'Mencetak koma'), ('Groups thousands', 'Mengelompokkan ribuan'), ('Rounds', 'Membulatkan')], 1,
    ('`%,d` of 1250000 prints 1,250,000.', '`%,d` dari 1250000 mencetak 1,250,000.')),
])

lesson(L, 'conditionals', ('Making decisions', 'Percabangan'),
  ('if, else if and else, the classic switch statement, switch expressions with arrows and yield, and pattern matching with instanceof and switch.',
   'if, else if, dan else, pernyataan switch klasik, switch expression dengan panah dan yield, serta pattern matching dengan instanceof dan switch.'),
  25, [
  M('''
  ## if and else

  The condition must be a `boolean` in parentheses. Braces are optional for a single statement, but writing them always avoids a classic bug when a second line is added later.
  ''', '''
  ## if dan else

  Kondisinya harus `boolean` di dalam tanda kurung. Kurung kurawal boleh dihilangkan untuk satu pernyataan, tetapi selalu menuliskannya menghindari bug klasik ketika baris kedua ditambahkan kemudian.
  '''),
  R('''
  public class Main {
      static String grade(int score) {
          if (score >= 85) {
              return "A";
          } else if (score >= 70) {
              return "B";
          } else if (score >= 55) {
              return "C";
          }
          return "D";
      }

      public static void main(String[] args) {
          for (int s : new int[] {92, 70, 54}) {
              System.out.println(s + " " + grade(s));
          }
      }
  }
  '''),
  M('''
  ## switch statements

  The classic `switch` jumps to the matching `case` and runs **until `break`**; forgetting `break` makes execution "fall through" into the next case. It works with integers, `char`, strings and enums.
  ''', '''
  ## Pernyataan switch

  `switch` klasik melompat ke `case` yang cocok dan berjalan **sampai `break`**; lupa menulis `break` membuat eksekusi "jatuh" ke case berikutnya. Ia bekerja dengan bilangan bulat, `char`, string, dan enum.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String day = "Saturday";
          switch (day) {
              case "Saturday":
              case "Sunday":
                  System.out.println("weekend");
                  break;
              case "Friday":
                  System.out.println("almost weekend");
                  // no break: falls through!
              default:
                  System.out.println("weekday");
          }
          day = "Friday";
          switch (day) {
              case "Friday":
                  System.out.println("almost weekend");
              default:
                  System.out.println("weekday");
          }
      }
  }
  '''),
  M('''
  ## switch expressions

  Modern Java (14+) adds the **arrow** form: `case A, B -> value`. There is no fall-through, and a `switch` can **produce a value**. When a case needs several statements, use a block that ends with `yield value`. For enums and sealed types, the compiler checks that every case is covered.
  ''', '''
  ## Switch expression

  Java modern (14+) menambahkan bentuk **panah**: `case A, B -> nilai`. Tidak ada fall-through, dan `switch` bisa **menghasilkan nilai**. Ketika sebuah case butuh beberapa pernyataan, pakai blok yang diakhiri `yield nilai`. Untuk enum dan tipe sealed, compiler memeriksa bahwa setiap case tercakup.
  '''),
  R('''
  public class Main {
      enum Day { MON, TUE, WED, THU, FRI, SAT, SUN }

      static String kind(Day d) {
          return switch (d) {
              case SAT, SUN -> "weekend";
              case FRI -> "almost weekend";
              default -> "weekday";
          };
      }

      static int shippingCost(String zone, double kg) {
          return switch (zone) {
              case "local" -> 10_000;
              case "island" -> {
                  int base = 25_000;
                  yield kg > 5 ? base + 15_000 : base;
              }
              default -> 50_000;
          };
      }

      public static void main(String[] args) {
          System.out.println(kind(Day.SUN) + ", " + kind(Day.FRI) + ", " + kind(Day.TUE));
          System.out.println(shippingCost("local", 2) + " " + shippingCost("island", 8) + " " + shippingCost("abroad", 1));
      }
  }
  '''),
  M('''
  ## Pattern matching

  `obj instanceof String s` tests the type **and** binds a variable of that type in one step. A `switch` can match on types too (Java 21): each `case Type name ->` handles one kind of value, and `when` adds an extra condition.
  ''', '''
  ## Pattern matching

  `obj instanceof String s` menguji tipe **sekaligus** mengikat variabel bertipe itu dalam satu langkah. `switch` juga bisa mencocokkan tipe (Java 21): setiap `case Tipe nama ->` menangani satu jenis nilai, dan `when` menambahkan syarat tambahan.
  '''),
  R('''
  public class Main {
      static String describe(Object value) {
          return switch (value) {
              case null -> "nothing";
              case Integer i when i < 0 -> "negative number " + i;
              case Integer i -> "number " + i;
              case String s -> "text \\"" + s + "\\" of length " + s.length();
              case int[] arr -> "array of " + arr.length;
              default -> "something else";
          };
      }

      public static void main(String[] args) {
          Object[] values = {42, -3, "hai", new int[] {1, 2}, 3.5, null};
          for (Object v : values) System.out.println(describe(v));

          Object o = "Java";
          if (o instanceof String s && s.length() > 3) {
              System.out.println(s.toUpperCase());
          }
      }
  }
  '''),
], [
  Q(('What happens in a classic `switch` without `break`?', 'Apa yang terjadi di `switch` klasik tanpa `break`?'),
    [('A compile error', 'Error kompilasi'), ('Execution falls through into the next case', 'Eksekusi jatuh ke case berikutnya'), ('The switch restarts', 'Switch-nya diulang')], 1,
    ('Arrow cases never fall through.', 'Case panah tidak pernah jatuh ke case berikutnya.')),
  Q(('How does a block in a switch expression return its value?', 'Bagaimana blok di dalam switch expression mengembalikan nilainya?'),
    [('`return value`', '`return value`'), ('`yield value`', '`yield value`'), ('`break value`', '`break value`')], 1,
    ('`return` would leave the whole method.', '`return` akan keluar dari seluruh method.')),
  Q(('What does `if (o instanceof String s)` give you?', 'Apa yang kamu dapat dari `if (o instanceof String s)`?'),
    [('A copy of o', 'Salinan o'), ('A variable `s` of type String when the test is true', 'Variabel `s` bertipe String ketika ujiannya benar'), ('A new string', 'String baru')], 1,
    ('No separate cast needed.', 'Tidak perlu cast terpisah.')),
  Q(('What does `case Integer i when i < 0 ->` do?', 'Apa yang dilakukan `case Integer i when i < 0 ->`?'),
    [('Matches negative integers only', 'Hanya mencocokkan bilangan bulat negatif'), ('Matches any integer', 'Mencocokkan bilangan bulat apa pun'), ('Is not valid Java', 'Bukan Java yang sah')], 0,
    ('`when` adds a guard condition.', '`when` menambahkan syarat penjaga.')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('for, enhanced for, while and do-while, break, continue and labels, iterating collections and maps, and modifying a list safely while looping.',
   'for, enhanced for, while dan do-while, break, continue, dan label, mengiterasi koleksi dan map, serta mengubah list dengan aman sambil mengulang.'),
  20, [
  M('''
  ## for and enhanced for

  The counting `for (init; condition; update)` loop gives you an index. The **enhanced for** (`for (String s : list)`) visits every element of an array or collection without an index, and is the usual choice.
  ''', '''
  ## for dan enhanced for

  Loop `for (awal; kondisi; pembaruan)` yang menghitung memberimu indeks. **Enhanced for** (`for (String s : list)`) mengunjungi setiap elemen array atau koleksi tanpa indeks, dan biasanya itulah pilihannya.
  '''),
  R('''
  import java.util.List;

  public class Main {
      public static void main(String[] args) {
          for (int i = 1; i <= 3; i++) {
              System.out.println(i + " x 7 = " + i * 7);
          }
          List<String> fruits = List.of("mango", "salak", "durian");
          for (String f : fruits) {
              System.out.print(f.toUpperCase() + " ");
          }
          System.out.println();
          for (int i = 0; i < fruits.size(); i++) {
              System.out.println((i + 1) + ". " + fruits.get(i));
          }
      }
  }
  '''),
  M('''
  ## while and do-while

  `while` repeats while its condition is true and may run zero times. `do { … } while (cond);` checks after the body, so it always runs at least once, useful for "ask until valid".
  ''', '''
  ## while dan do-while

  `while` mengulang selama kondisinya benar dan bisa berjalan nol kali. `do { … } while (kondisi);` memeriksa setelah isinya, sehingga selalu berjalan minimal sekali, berguna untuk "tanya sampai jawabannya sah".
  '''),
  R('''
  import java.util.Scanner;

  public class Main {
      public static void main(String[] args) {
          int n = 27, steps = 0;
          while (n != 1) {
              n = n % 2 == 0 ? n / 2 : 3 * n + 1;
              steps++;
          }
          System.out.println("Collatz steps for 27: " + steps);

          Scanner in = new Scanner(System.in);
          int age;
          do {
              age = in.nextInt();
              if (age < 0) System.out.println(age + " is not valid, reading again");
          } while (age < 0);
          System.out.println("age " + age);
      }
  }
  ''', '-5\n-1\n30\n'),
  M('''
  ## break, continue and labels

  `break` leaves the innermost loop, `continue` jumps to its next round. A **label** on an outer loop (`search:`) lets `break search` leave both loops at once.
  ''', '''
  ## break, continue, dan label

  `break` keluar dari loop terdalam, `continue` melompat ke putaran berikutnya. **Label** pada loop luar (`search:`) memungkinkan `break search` keluar dari kedua loop sekaligus.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          int[][] grid = {{3, 8, 1}, {9, -2, 7}, {4, 6, 5}};
          int foundRow = -1, foundCol = -1;
          search:
          for (int r = 0; r < grid.length; r++) {
              for (int c = 0; c < grid[r].length; c++) {
                  if (grid[r][c] < 0) {
                      foundRow = r;
                      foundCol = c;
                      break search;
                  }
              }
          }
          System.out.println("first negative at " + foundRow + "," + foundCol);

          for (int i = 1; i <= 10; i++) {
              if (i % 3 != 0) continue;
              System.out.print(i + " ");
          }
          System.out.println();
      }
  }
  '''),
  M('''
  ## Maps and safe removal

  Loop over a map's `entrySet()` to get each key and value. Removing elements from a collection inside an enhanced `for` throws `ConcurrentModificationException`; use `removeIf`, or an explicit `Iterator` and its `remove()` method.
  ''', '''
  ## Map dan menghapus dengan aman

  Ulang atas `entrySet()` dari sebuah map untuk mendapat setiap kunci dan nilai. Menghapus elemen dari koleksi di dalam enhanced `for` melempar `ConcurrentModificationException`; pakai `removeIf`, atau `Iterator` eksplisit dengan method `remove()`-nya.
  '''),
  R('''
  import java.util.*;

  public class Main {
      public static void main(String[] args) {
          Map<String, Integer> stock = new TreeMap<>(Map.of("rice", 25, "salt", 4, "coffee", 7));
          for (Map.Entry<String, Integer> e : stock.entrySet()) {
              System.out.printf("%-7s %d%n", e.getKey(), e.getValue());
          }

          List<Integer> nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
          nums.removeIf(n -> n % 2 == 0);
          System.out.println(nums);

          Iterator<Integer> it = nums.iterator();
          while (it.hasNext()) {
              if (it.next() > 3) it.remove();
          }
          System.out.println(nums);
      }
  }
  '''),
  M('''
  `TreeMap` keeps keys sorted, so the output order is predictable; a `HashMap` gives no order guarantee (lesson 10).
  ''', '''
  `TreeMap` menjaga kuncinya terurut, sehingga urutan outputnya bisa ditebak; `HashMap` tidak menjamin urutan apa pun (pelajaran 10).
  '''),
], [
  Q(('Which loop always runs its body at least once?', 'Loop mana yang selalu menjalankan isinya minimal sekali?'),
    [('`while`', '`while`'), ('`do-while`', '`do-while`'), ('`for`', '`for`')], 1,
    ('Its condition is checked after the body.', 'Kondisinya diperiksa setelah isinya.')),
  Q(('What does `break search` do?', 'Apa yang dilakukan `break search`?'),
    [('Leaves the loop labelled `search`', 'Keluar dari loop berlabel `search`'), ('Searches the array', 'Mencari di array'), ('Restarts the loop', 'Mengulang loop')], 0,
    ('Labels name loops for break and continue.', 'Label menamai loop untuk break dan continue.')),
  Q(('How do you remove even numbers from an ArrayList safely?', 'Bagaimana menghapus bilangan genap dari ArrayList dengan aman?'),
    [('`for (int n : list) list.remove(n)`', '`for (int n : list) list.remove(n)`'), ('`list.removeIf(n -> n % 2 == 0)`', '`list.removeIf(n -> n % 2 == 0)`'), ('It is impossible', 'Tidak mungkin')], 1,
    ('Removing inside an enhanced for throws.', 'Menghapus di dalam enhanced for melempar error.')),
  Q(('Which loops over keys and values of a map?', 'Mana yang mengulang kunci dan nilai sebuah map?'),
    [('`for (var e : map.entrySet())`', '`for (var e : map.entrySet())`'), ('`for (var e : map)`', '`for (var e : map)`'), ('`map.forEachIndex`', '`map.forEachIndex`')], 0,
    ('Each entry has getKey() and getValue().', 'Setiap entri punya getKey() dan getValue().')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Static methods, parameters and return types, overloading, varargs, pass-by-value of primitives and references, recursion, and lambdas as values.',
   'Method static, parameter dan tipe kembali, overloading, varargs, pass-by-value untuk primitif dan referensi, rekursi, dan lambda sebagai nilai.'),
  25, [
  M('''
  ## Methods

  Java has no free-standing functions: every function is a **method** inside a class. A `static` method belongs to the class and is called directly (`area(2, 3)` inside `Main`, `Math.max(…)` from elsewhere). Each parameter has a type, and the return type comes before the name; `void` returns nothing.
  ''', '''
  ## Method

  Java tidak punya fungsi yang berdiri sendiri: setiap fungsi adalah **method** di dalam sebuah class. Method `static` milik class dan dipanggil langsung (`area(2, 3)` di dalam `Main`, `Math.max(…)` dari tempat lain). Setiap parameter punya tipe, dan tipe kembali ditulis sebelum nama; `void` tidak mengembalikan apa pun.
  '''),
  D('call-stack'),
  R('''
  public class Main {
      static double bmi(double weightKg, double heightM) {
          return weightKg / (heightM * heightM);
      }

      static void printLine(String label, double value) {
          System.out.printf("%-6s %.1f%n", label, value);
      }

      public static void main(String[] args) {
          printLine("BMI", bmi(60, 1.65));
          printLine("BMI", bmi(80, 1.80));
      }
  }
  '''),
  M('''
  ## Overloading and varargs

  Several methods can share a name if their parameter lists differ (**overloading**); Java picks the one that matches the arguments. Java has no default parameter values, so overloading is how you offer shorter calls. A **varargs** parameter `int... nums` accepts any number of arguments as an array.
  ''', '''
  ## Overloading dan varargs

  Beberapa method boleh berbagi nama jika daftar parameternya berbeda (**overloading**); Java memilih yang cocok dengan argumennya. Java tidak punya nilai bawaan untuk parameter, jadi overloading adalah cara menyediakan pemanggilan yang lebih pendek. Parameter **varargs** `int... nums` menerima argumen berapa pun sebagai array.
  '''),
  R('''
  public class Main {
      static String greet(String name) {
          return greet(name, "Hello");
      }

      static String greet(String name, String greeting) {
          return greeting + ", " + name + "!";
      }

      static int sum(int... nums) {
          int total = 0;
          for (int n : nums) total += n;
          return total;
      }

      public static void main(String[] args) {
          System.out.println(greet("Sari") + " " + greet("Budi", "Hi"));
          System.out.println(sum() + " " + sum(1, 2) + " " + sum(new int[] {5000, 12500, 2500}));
      }
  }
  '''),
  M('''
  ## Java passes copies

  Arguments are always passed **by value**. For a primitive that means the method gets a copy of the number. For an object it gets a copy of the **reference**: it can change the object the reference points to, but reassigning the parameter does not affect the caller.
  ''', '''
  ## Java mengoper salinan

  Argumen selalu dioper **berdasarkan nilai**. Untuk primitif, artinya method menerima salinan angkanya. Untuk objek, ia menerima salinan **referensi**-nya: ia bisa mengubah objek yang ditunjuk referensi itu, tetapi memberi nilai baru ke parameter tidak memengaruhi pemanggil.
  '''),
  R('''
  import java.util.ArrayList;
  import java.util.List;

  public class Main {
      static void doubleIt(int n) {
          n *= 2;
      }

      static void addItem(List<String> list) {
          list.add("rice");          // changes the shared list
          list = new ArrayList<>();   // only changes the local copy of the reference
          list.add("ignored");
      }

      public static void main(String[] args) {
          int x = 5;
          doubleIt(x);
          List<String> cart = new ArrayList<>(List.of("tea"));
          addItem(cart);
          System.out.println(x + " " + cart);
      }
  }
  '''),
  M('''
  ## Recursion

  A method may call itself. Each call gets its own parameters on the call stack; a **base case** stops the recursion. Very deep recursion overflows the stack (`StackOverflowError`), so loops are preferred for long sequences.
  ''', '''
  ## Rekursi

  Sebuah method boleh memanggil dirinya sendiri. Setiap pemanggilan punya parameternya sendiri di call stack; **base case** menghentikan rekursinya. Rekursi yang sangat dalam membuat stack meluap (`StackOverflowError`), jadi loop lebih disukai untuk barisan yang panjang.
  '''),
  R('''
  public class Main {
      static long factorial(int n) {
          return n <= 1 ? 1 : n * factorial(n - 1);
      }

      static int digitSum(int n) {
          if (n < 10) return n;
          return n % 10 + digitSum(n / 10);
      }

      public static void main(String[] args) {
          System.out.println(factorial(5) + " " + factorial(20) + " " + digitSum(98765));
      }
  }
  '''),
  M('''
  ## Lambdas: functions as values

  A **lambda** `(a, b) -> a + b` is a short function you can store and pass around. Its type is a **functional interface**, an interface with one method, such as `Function<T, R>`, `BiFunction`, `Predicate<T>`, `Supplier<T>` or `Runnable`. A **method reference** such as `String::toUpperCase` is a lambda written as a name.
  ''', '''
  ## Lambda: fungsi sebagai nilai

  **Lambda** `(a, b) -> a + b` adalah fungsi pendek yang bisa disimpan dan dioper ke mana-mana. Tipenya adalah **functional interface**, interface dengan satu method, seperti `Function<T, R>`, `BiFunction`, `Predicate<T>`, `Supplier<T>`, atau `Runnable`. **Method reference** seperti `String::toUpperCase` adalah lambda yang ditulis sebagai nama.
  '''),
  R('''
  import java.util.function.*;

  public class Main {
      static int applyTwice(IntUnaryOperator f, int x) {
          return f.applyAsInt(f.applyAsInt(x));
      }

      public static void main(String[] args) {
          Function<String, String> shout = s -> s.toUpperCase() + "!";
          BiFunction<Integer, Integer, Integer> add = Integer::sum;
          Predicate<String> isLong = s -> s.length() > 5;
          System.out.println(shout.apply("hai") + " " + add.apply(2, 3) + " " + isLong.test("banana"));
          System.out.println(applyTwice(n -> n * 3, 2));

          int[] counter = {0};
          Runnable tick = () -> counter[0]++;
          tick.run();
          tick.run();
          System.out.println(counter[0]);
      }
  }
  '''),
  M('''
  A lambda can read local variables only if they are **effectively final** (never reassigned). The one-element array is a common trick to keep a counter a lambda can change; a small class field is the cleaner alternative.
  ''', '''
  Lambda hanya bisa membaca variabel lokal yang **effectively final** (tidak pernah diberi nilai baru). Array satu elemen adalah trik umum untuk menyimpan penghitung yang bisa diubah lambda; field kecil di sebuah class adalah alternatif yang lebih rapi.
  '''),
], [
  Q(('How do you give a Java method an "optional" parameter?', 'Bagaimana memberi method Java parameter "opsional"?'),
    [('`int x = 5` in the parameter list', '`int x = 5` di daftar parameter'), ('Overload the method with fewer parameters', 'Overload method-nya dengan parameter yang lebih sedikit'), ('Use `?`', 'Pakai `?`')], 1,
    ('Java has no default parameter values.', 'Java tidak punya nilai bawaan untuk parameter.')),
  Q(('A method sets its `List` parameter to a new list. Does the caller see it?', 'Sebuah method memberi parameter `List`-nya list baru. Apakah pemanggil melihatnya?'),
    [('Yes', 'Ya'), ('No, only the local copy of the reference changes', 'Tidak, hanya salinan lokal referensinya yang berubah'), ('Only for ArrayList', 'Hanya untuk ArrayList')], 1,
    ('Changing the list’s contents would be visible.', 'Mengubah isi list-nya akan terlihat.')),
  Q(('What stops a recursive method?', 'Apa yang menghentikan method rekursif?'),
    [('A base case', 'Base case'), ('The garbage collector', 'Garbage collector'), ('A timeout', 'Timeout')], 0,
    ('Without one it overflows the stack.', 'Tanpanya stack akan meluap.')),
  Q(('What is `Predicate<String>`?', 'Apa itu `Predicate<String>`?'),
    [('A function from String to boolean', 'Fungsi dari String ke boolean'), ('A list of strings', 'List berisi string'), ('A string pattern', 'Pola string')], 0,
    ('Call it with `test(value)`.', 'Panggil dengan `test(nilai)`.')),
])
