import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from goutil import G
L = 'go'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Printf verbs and widths, reading lines with bufio.Scanner, reading words with fmt.Scan, parsing numbers safely, and writing to standard error.',
   'Verb dan lebar Printf, membaca baris dengan bufio.Scanner, membaca kata dengan fmt.Scan, mengurai angka dengan aman, dan menulis ke standard error.'),
  20, [
  M('''
  ## Printing with format verbs

  `fmt.Println` is for quick output. `fmt.Printf` takes a format string with **verbs**: `%d` integers, `%f` floats (`%.2f` two decimals), `%s` strings, `%q` quoted strings, `%v` any value, `%+v` a struct with field names, `%t` booleans, `%%` a percent sign. A width pads the value: `%8s` right-aligns in 8 characters and `%-8s` left-aligns. `Printf` does not add a newline; end the format with `\\n`.
  ''', '''
  ## Mencetak dengan verb format

  `fmt.Println` untuk output cepat. `fmt.Printf` menerima string format berisi **verb**: `%d` bilangan bulat, `%f` float (`%.2f` dua desimal), `%s` string, `%q` string berkutip, `%v` nilai apa pun, `%+v` struct beserta nama field-nya, `%t` boolean, `%%` tanda persen. Lebar mengisi nilai: `%8s` rata kanan dalam 8 karakter dan `%-8s` rata kiri. `Printf` tidak menambah baris baru; akhiri format dengan `\\n`.
  '''),
  R(G('''
  package main

  import "fmt"

  type Item struct {
      Name  string
      Price int
  }

  func main() {
      items := []Item{{"Coffee", 18000}, {"Croissant", 22500}, {"Water", 5000}}
      total := 0
      for _, it := range items {
          fmt.Printf("%-10s%8d\\n", it.Name, it.Price)
          total += it.Price
      }
      fmt.Printf("%-10s%8d\\n", "Total", total)
      fmt.Printf("%.1f%% tax, %v, %+v\\n", 11.0, items[0], items[0])
  }
  ''')),
  M('''
  ## Reading lines: bufio.Scanner

  Programs read standard input (`os.Stdin`); on this page that is the box under the editor. `bufio.Scanner` reads it one line at a time: `Scan()` returns `false` at the end, and `Text()` gives the line without its newline. This loop is the standard way to process input of any length.
  ''', '''
  ## Membaca baris: bufio.Scanner

  Program membaca standard input (`os.Stdin`); di halaman ini itu adalah kotak di bawah editor. `bufio.Scanner` membacanya satu baris setiap kali: `Scan()` mengembalikan `false` di akhir, dan `Text()` memberikan barisnya tanpa karakter baris baru. Loop ini adalah cara standar memproses input sepanjang apa pun.
  '''),
  R(G('''
  package main

  import (
      "bufio"
      "fmt"
      "os"
      "strings"
  )

  func main() {
      scanner := bufio.NewScanner(os.Stdin)
      lineNo := 0
      for scanner.Scan() {
          lineNo++
          line := scanner.Text()
          fmt.Printf("%d: %s (%d words)\\n", lineNo, strings.ToUpper(line), len(strings.Fields(line)))
      }
  }
  '''), 'hello world\n\nGo is  fun\n'),
  M('''
  ## Reading words and numbers: fmt.Scan

  `fmt.Scan(&a, &b)` reads whitespace-separated values straight into variables of the right type. The `&` passes the variable's address so `Scan` can fill it (pointers are lesson 17). It returns how many values it read and an error, for example at the end of input or when the text is not a number.
  ''', '''
  ## Membaca kata dan angka: fmt.Scan

  `fmt.Scan(&a, &b)` membaca nilai yang dipisah spasi langsung ke dalam variabel bertipe tepat. `&` mengoper alamat variabel agar `Scan` bisa mengisinya (pointer dibahas di pelajaran 17). Ia mengembalikan berapa nilai yang dibaca dan sebuah error, misalnya di akhir input atau ketika teksnya bukan angka.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      var name string
      var age int
      fmt.Scan(&name, &age)
      fmt.Printf("Hi %s, next year you will be %d\\n", name, age+1)

      sum, count := 0, 0
      for {
          var n int
          if _, err := fmt.Scan(&n); err != nil {
              break
          }
          sum += n
          count++
      }
      fmt.Println(count, "numbers, sum", sum)
  }
  '''), 'Sari 24\n4 8 15\n16 23\n'),
  M('''
  The `for { … }` loop runs until `break`; `fmt.Scan` stops it with an error at the end of the input. `fmt.Scan` is convenient for numbers; for whole lines, prefer `bufio.Scanner`.

  ## Parsing lines safely

  A common pattern combines both: scan lines, split them with `strings.Fields`, and convert each field with `strconv`, checking every error. Bad input then produces a clear message instead of a wrong result.
  ''', '''
  Loop `for { … }` berjalan sampai `break`; `fmt.Scan` menghentikannya dengan error di akhir input. `fmt.Scan` praktis untuk angka; untuk baris utuh, utamakan `bufio.Scanner`.

  ## Mengurai baris dengan aman

  Pola yang umum menggabungkan keduanya: pindai baris, pecah dengan `strings.Fields`, lalu konversi setiap field dengan `strconv`, sambil memeriksa setiap error. Input yang salah lalu menghasilkan pesan yang jelas, bukan hasil yang keliru.
  '''),
  R(G('''
  package main

  import (
      "bufio"
      "fmt"
      "os"
      "strconv"
      "strings"
  )

  func main() {
      sc := bufio.NewScanner(os.Stdin)
      for sc.Scan() {
          fields := strings.Fields(sc.Text())
          if len(fields) == 0 {
              continue
          }
          name, total := fields[0], 0
          ok := true
          for _, f := range fields[1:] {
              n, err := strconv.Atoi(f)
              if err != nil {
                  fmt.Fprintf(os.Stderr, "skipping %s: %q is not a score\\n", name, f)
                  ok = false
                  break
              }
              total += n
          }
          if ok {
              fmt.Printf("%s: %.1f\\n", name, float64(total)/float64(len(fields)-1))
          }
      }
  }
  '''), 'Sari 85 92 78\nBudi 70 x\nCici 100\n'),
  M('''
  `fmt.Fprintf(os.Stderr, …)` writes to **standard error**, the stream for diagnostics. On a terminal both streams appear together; when output is redirected to a file, errors still reach the screen. Here they are shown after the normal output.
  ''', '''
  `fmt.Fprintf(os.Stderr, …)` menulis ke **standard error**, aliran untuk pesan diagnostik. Di terminal kedua aliran muncul bersama; ketika output dialihkan ke file, error tetap sampai ke layar. Di sini error ditampilkan setelah output normal.
  '''),
], [
  Q(('Which verb prints a float with two decimals?', 'Verb mana yang mencetak float dengan dua desimal?'),
    [('`%2f`', '`%2f`'), ('`%.2f`', '`%.2f`'), ('`%d`', '`%d`')], 1,
    ('The number after the dot is the precision.', 'Angka setelah titik adalah presisinya.')),
  Q(('When does `scanner.Scan()` return `false`?', 'Kapan `scanner.Scan()` mengembalikan `false`?'),
    [('On an empty line', 'Di baris kosong'), ('At the end of the input (or on an error)', 'Di akhir input (atau saat error)'), ('After 100 lines', 'Setelah 100 baris')], 1,
    ('Empty lines are returned as `""`.', 'Baris kosong dikembalikan sebagai `""`.')),
  Q(('Why does `fmt.Scan(&n)` need `&`?', 'Mengapa `fmt.Scan(&n)` butuh `&`?'),
    [('It is a typo', 'Itu salah ketik'), ('Scan needs the variable’s address to store the value', 'Scan butuh alamat variabel untuk menyimpan nilainya'), ('To convert n to a string', 'Untuk mengubah n menjadi string')], 1,
    ('Go passes copies; a pointer lets the function write back.', 'Go mengoper salinan; pointer memungkinkan fungsi menulis balik.')),
  Q(('Where should diagnostic messages go?', 'Ke mana pesan diagnostik sebaiknya dikirim?'),
    [('`os.Stdout`', '`os.Stdout`'), ('`os.Stderr`', '`os.Stderr`'), ('A comment', 'Komentar')], 1,
    ('Standard error stays visible when output is redirected.', 'Standard error tetap terlihat ketika output dialihkan.')),
])

lesson(L, 'conditionals', ('Making decisions', 'Percabangan'),
  ('if with a short statement, else if, switch without fallthrough, switch true for ranges, and checking errors with if.',
   'if dengan pernyataan pendek, else if, switch tanpa fallthrough, switch true untuk rentang, dan memeriksa error dengan if.'),
  20, [
  M('''
  ## if and else

  The condition needs no parentheses but the braces are required, and `else` must sit on the same line as the closing brace. The condition must be a `bool`.
  ''', '''
  ## if dan else

  Kondisinya tidak butuh tanda kurung tetapi kurung kurawal wajib, dan `else` harus berada di baris yang sama dengan kurung kurawal penutup. Kondisinya harus berupa `bool`.
  '''),
  R(G('''
  package main

  import "fmt"

  func grade(score int) string {
      if score >= 85 {
          return "A"
      } else if score >= 70 {
          return "B"
      } else if score >= 55 {
          return "C"
      }
      return "D"
  }

  func main() {
      for _, s := range []int{92, 70, 54} {
          fmt.Println(s, grade(s))
      }
  }
  ''')),
  M('''
  ## if with a short statement

  `if v := compute(); v > 10 { … }` runs a statement first; `v` exists only inside the `if` and its `else` branches. This is how Go code checks errors: call, then test the error, in one line, without the variable leaking into the rest of the function.
  ''', '''
  ## if dengan pernyataan pendek

  `if v := hitung(); v > 10 { … }` menjalankan sebuah pernyataan lebih dulu; `v` hanya ada di dalam `if` dan cabang `else`-nya. Begitulah kode Go memeriksa error: panggil, lalu uji error-nya, dalam satu baris, tanpa variabelnya bocor ke bagian fungsi lainnya.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strconv"
  )

  func main() {
      for _, text := range []string{"17", "4x", "250"} {
          if n, err := strconv.Atoi(text); err != nil {
              fmt.Println(text, "is not a number")
          } else if n > 100 {
              fmt.Println(n, "is too big")
          } else {
              fmt.Println(n, "is fine")
          }
      }
  }
  ''')),
  M('''
  ## switch

  `switch` compares a value against cases from top to bottom. Unlike C or Java, each case **stops by itself**: there is no `break` to forget. A case can list several values, and `fallthrough` continues into the next case on purpose (rarely needed).
  ''', '''
  ## switch

  `switch` membandingkan sebuah nilai dengan case dari atas ke bawah. Tidak seperti C atau Java, setiap case **berhenti dengan sendirinya**: tidak ada `break` yang bisa terlupa. Sebuah case bisa mendaftar beberapa nilai, dan `fallthrough` sengaja melanjutkan ke case berikutnya (jarang dibutuhkan).
  '''),
  R(G('''
  package main

  import "fmt"

  func kind(day string) string {
      switch day {
      case "Saturday", "Sunday":
          return "weekend"
      case "Friday":
          return "almost weekend"
      default:
          return "weekday"
      }
  }

  func main() {
      for _, d := range []string{"Monday", "Friday", "Sunday"} {
          fmt.Println(d, kind(d))
      }
  }
  ''')),
  M('''
  ## switch without a value

  `switch { case cond: … }` checks each condition in turn; it reads better than a long `if`/`else if` chain for ranges. Like `if`, a `switch` can start with a short statement.
  ''', '''
  ## switch tanpa nilai

  `switch { case kondisi: … }` memeriksa setiap kondisi bergiliran; ia lebih mudah dibaca daripada rangkaian `if`/`else if` yang panjang untuk rentang. Seperti `if`, sebuah `switch` bisa diawali pernyataan pendek.
  '''),
  R(G('''
  package main

  import "fmt"

  func bmiClass(weight, height float64) string {
      switch bmi := weight / (height * height); {
      case bmi < 18.5:
          return fmt.Sprintf("%.1f underweight", bmi)
      case bmi < 25:
          return fmt.Sprintf("%.1f normal", bmi)
      case bmi < 30:
          return fmt.Sprintf("%.1f overweight", bmi)
      default:
          return fmt.Sprintf("%.1f obese", bmi)
      }
  }

  func main() {
      fmt.Println(bmiClass(50, 1.70))
      fmt.Println(bmiClass(65, 1.70))
      fmt.Println(bmiClass(95, 1.70))
  }
  ''')),
  M('''
  ## Guard clauses

  Go style prefers handling the special case first and returning early, so the normal path stays unindented at the left. You will see `if err != nil { return … }` everywhere.
  ''', '''
  ## Guard clause

  Gaya Go lebih suka menangani kasus khusus lebih dulu dan kembali lebih awal, agar jalur normal tetap tanpa indentasi di sebelah kiri. Kamu akan melihat `if err != nil { return … }` di mana-mana.
  '''),
  R(G('''
  package main

  import (
      "errors"
      "fmt"
  )

  func withdraw(balance, amount int) (int, error) {
      if amount <= 0 {
          return balance, errors.New("amount must be positive")
      }
      if amount > balance {
          return balance, fmt.Errorf("only %d available", balance)
      }
      return balance - amount, nil
  }

  func main() {
      for _, amt := range []int{30, -5, 500} {
          left, err := withdraw(100, amt)
          if err != nil {
              fmt.Println("error:", err)
              continue
          }
          fmt.Println("left:", left)
      }
  }
  ''')),
], [
  Q(('Where does `v` exist in `if v := f(); v > 0 { … } else { … }`?', 'Di mana `v` ada pada `if v := f(); v > 0 { … } else { … }`?'),
    [('In the whole function', 'Di seluruh fungsi'), ('Only in the if and else blocks', 'Hanya di blok if dan else'), ('Only in the if block', 'Hanya di blok if')], 1,
    ('The short statement’s variables are scoped to the if/else chain.', 'Variabel pernyataan pendek bercakupan di rangkaian if/else.')),
  Q(('Do Go `switch` cases fall through to the next case?', 'Apakah case `switch` di Go jatuh ke case berikutnya?'),
    [('Yes, unless you write break', 'Ya, kecuali kamu menulis break'), ('No, only with `fallthrough`', 'Tidak, hanya dengan `fallthrough`'), ('Only for strings', 'Hanya untuk string')], 1,
    ('Each case ends by itself.', 'Setiap case berakhir dengan sendirinya.')),
  Q(('How do you match two values in one case?', 'Bagaimana mencocokkan dua nilai dalam satu case?'),
    [('`case "a" || "b":`', '`case "a" || "b":`'), ('`case "a", "b":`', '`case "a", "b":`'), ('Two cases with no body', 'Dua case tanpa isi')], 1,
    ('List the values separated by commas.', 'Daftar nilainya dipisah koma.')),
  Q(('What is idiomatic after a call that returns an error?', 'Apa yang idiomatik setelah pemanggilan yang mengembalikan error?'),
    [('`if err != nil { return … }`', '`if err != nil { return … }`'), ('Ignore it', 'Abaikan'), ('`try { … }`', '`try { … }`')], 0,
    ('Handle the failure first, then continue on the normal path.', 'Tangani kegagalannya lebih dulu, lalu lanjutkan jalur normal.')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('Go’s single for statement in its three forms, range over slices, strings, maps and integers, break, continue and labels.',
   'Pernyataan for tunggal milik Go dalam tiga bentuknya, range atas slice, string, map, dan bilangan bulat, break, continue, dan label.'),
  20, [
  M('''
  ## One loop keyword

  Go has only `for`, in three shapes:

  - `for i := 0; i < n; i++ { … }` counts,
  - `for condition { … }` is a while loop,
  - `for { … }` loops until `break` or `return`.
  ''', '''
  ## Satu kata kunci loop

  Go hanya punya `for`, dalam tiga bentuk:

  - `for i := 0; i < n; i++ { … }` menghitung,
  - `for kondisi { … }` adalah loop while,
  - `for { … }` mengulang sampai `break` atau `return`.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      for i := 1; i <= 3; i++ {
          fmt.Printf("%d x 7 = %d\\n", i, i*7)
      }

      n, steps := 27, 0
      for n != 1 {
          if n%2 == 0 {
              n /= 2
          } else {
              n = 3*n + 1
          }
          steps++
      }
      fmt.Println("Collatz steps for 27:", steps)

      tries := 0
      for {
          tries++
          if tries*tries > 50 {
              break
          }
      }
      fmt.Println("first square over 50:", tries*tries)
  }
  ''')),
  M('''
  ## range

  `for i, v := range collection` visits each element with its index (or key). Use `_` for the part you do not need. Ranging over an integer counts from 0: `for i := range 5` gives 0 to 4.
  ''', '''
  ## range

  `for i, v := range koleksi` mengunjungi setiap elemen beserta indeksnya (atau kuncinya). Pakai `_` untuk bagian yang tidak kamu butuhkan. Range atas bilangan bulat menghitung dari 0: `for i := range 5` menghasilkan 0 sampai 4.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      fruits := []string{"mango", "salak", "durian"}
      for i, f := range fruits {
          fmt.Println(i+1, f)
      }
      total := 0
      for _, n := range []int{4, 8, 15} {
          total += n
      }
      fmt.Println("total", total)
      for i := range 3 {
          fmt.Print(i, " ")
      }
      fmt.Println()
      for _, r := range "Hai!" {
          fmt.Printf("%c.", r)
      }
      fmt.Println()
  }
  ''')),
  M('''
  The value in `for _, v := range s` is a **copy** of the element; assigning to `v` does not change the slice. Write `s[i] = …` with the index to modify it.

  ## Maps have no order

  Ranging over a map visits the keys in an **unspecified, deliberately varying** order, so that no program depends on it. When the order matters, collect the keys, sort them, and loop over the sorted keys.
  ''', '''
  Nilai pada `for _, v := range s` adalah **salinan** elemennya; memberi nilai ke `v` tidak mengubah slice. Tulis `s[i] = …` dengan indeks untuk mengubahnya.

  ## Map tidak berurutan

  Range atas map mengunjungi kuncinya dalam urutan yang **tidak ditentukan dan sengaja berubah-ubah**, agar tidak ada program yang bergantung padanya. Ketika urutan penting, kumpulkan kuncinya, urutkan, lalu ulang atas kunci yang sudah terurut.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "maps"
      "slices"
  )

  func main() {
      stock := map[string]int{"rice": 25, "salt": 4, "coffee": 7}
      for _, item := range slices.Sorted(maps.Keys(stock)) {
          fmt.Printf("%-7s %d\\n", item, stock[item])
      }

      scores := []int{70, 80}
      for _, s := range scores {
          s += 10 // changes the copy only
      }
      for i := range scores {
          scores[i] += 10
      }
      fmt.Println(scores)
  }
  ''')),
  M('''
  The first loop over `scores` changes nothing, and the compiler accepts it because `s` is used; tools such as `go vet` and editors warn about this kind of mistake.

  ## break, continue and labels

  `break` leaves the innermost loop, `continue` skips to the next round. A label before an outer loop lets `break label` or `continue label` act on it from inside a nested loop.
  ''', '''
  Loop pertama atas `scores` tidak mengubah apa pun, dan compiler menerimanya karena `s` dipakai; alat seperti `go vet` dan editor memperingatkan kesalahan semacam ini.

  ## break, continue, dan label

  `break` keluar dari loop terdalam, `continue` melompat ke putaran berikutnya. Label sebelum loop luar memungkinkan `break label` atau `continue label` bekerja padanya dari dalam loop bersarang.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      grid := [][]int{{3, 8, 1}, {9, -2, 7}, {4, 6, 5}}
      row, col := -1, -1
  search:
      for r, cells := range grid {
          for c, v := range cells {
              if v < 0 {
                  row, col = r, c
                  break search
              }
          }
      }
      fmt.Println("first negative at", row, col)

      for i := 1; i <= 10; i++ {
          if i%3 != 0 {
              continue
          }
          fmt.Print(i, " ")
      }
      fmt.Println()
  }
  ''')),
], [
  Q(('How do you write a while loop in Go?', 'Bagaimana menulis loop while di Go?'),
    [('`while cond { }`', '`while cond { }`'), ('`for cond { }`', '`for cond { }`'), ('`loop cond { }`', '`loop cond { }`')], 1,
    ('`for` with only a condition.', '`for` dengan kondisi saja.')),
  Q(('What does `for i := range 4` produce?', 'Apa yang dihasilkan `for i := range 4`?'),
    [('1, 2, 3, 4', '1, 2, 3, 4'), ('0, 1, 2, 3', '0, 1, 2, 3'), ('A compile error', 'Error kompilasi')], 1,
    ('Ranging over an int counts from 0.', 'Range atas int menghitung dari 0.')),
  Q(('In what order does `range` visit a map?', 'Dalam urutan apa `range` mengunjungi map?'),
    [('Insertion order', 'Urutan penambahan'), ('Sorted by key', 'Terurut menurut kunci'), ('Unspecified and varying', 'Tidak ditentukan dan berubah-ubah')], 2,
    ('Sort the keys when order matters.', 'Urutkan kuncinya ketika urutan penting.')),
  Q(('Does `for _, v := range s { v *= 2 }` change `s`?', 'Apakah `for _, v := range s { v *= 2 }` mengubah `s`?'),
    [('Yes', 'Ya'), ('No, `v` is a copy', 'Tidak, `v` adalah salinan'), ('Only for ints', 'Hanya untuk int')], 1,
    ('Use the index: `s[i] *= 2`.', 'Pakai indeks: `s[i] *= 2`.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Parameters and results, multiple return values and named results, variadic functions, functions as values, closures, and defer.',
   'Parameter dan hasil, banyak nilai kembali dan hasil bernama, fungsi variadic, fungsi sebagai nilai, closure, dan defer.'),
  25, [
  M('''
  ## Declaring functions

  `func name(params) result { … }`. Each parameter has a type after its name; consecutive parameters of the same type can share it (`a, b int`). Arguments are passed **by value**: the function gets copies.
  ''', '''
  ## Mendeklarasikan fungsi

  `func nama(parameter) hasil { … }`. Setiap parameter punya tipe setelah namanya; parameter berurutan dengan tipe sama bisa berbagi tipe (`a, b int`). Argumen dioper **berdasarkan nilai**: fungsi menerima salinannya.
  '''),
  D('call-stack'),
  R(G('''
  package main

  import "fmt"

  func bmi(weightKg, heightM float64) float64 {
      return weightKg / (heightM * heightM)
  }

  func double(n int) {
      n *= 2 // changes the copy only
  }

  func main() {
      fmt.Printf("%.1f\\n", bmi(60, 1.65))
      x := 5
      double(x)
      fmt.Println(x)
  }
  ''')),
  M('''
  ## Multiple results

  A function can return several values, most often a result and an `error`. **Named results** act as variables declared at the top of the function; a bare `return` returns their current values. Use named results for documentation in short functions, not to save typing in long ones.
  ''', '''
  ## Banyak hasil

  Sebuah fungsi bisa mengembalikan beberapa nilai, paling sering sebuah hasil dan sebuah `error`. **Hasil bernama** berperan sebagai variabel yang dideklarasikan di awal fungsi; `return` tanpa nilai mengembalikan nilai terkininya. Pakai hasil bernama sebagai dokumentasi di fungsi pendek, bukan untuk menghemat ketikan di fungsi panjang.
  '''),
  R(G('''
  package main

  import "fmt"

  func divmod(a, b int) (int, int) {
      return a / b, a % b
  }

  func minMax(values []int) (lo, hi int) {
      lo, hi = values[0], values[0]
      for _, v := range values[1:] {
          lo = min(lo, v)
          hi = max(hi, v)
      }
      return
  }

  func main() {
      q, r := divmod(17, 5)
      fmt.Println(q, r)
      lo, hi := minMax([]int{7, 3, 9, 4})
      fmt.Println(lo, hi)
  }
  ''')),
  M('''
  `min` and `max` are built in since Go 1.21.

  ## Variadic functions

  `func sum(nums ...int)` accepts any number of arguments, which arrive as a slice. To pass an existing slice, spread it with `nums...`.
  ''', '''
  `min` dan `max` sudah bawaan sejak Go 1.21.

  ## Fungsi variadic

  `func sum(nums ...int)` menerima argumen berapa pun, yang tiba sebagai slice. Untuk mengoper slice yang sudah ada, sebar dengan `nums...`.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strings"
  )

  func sum(nums ...int) int {
      total := 0
      for _, n := range nums {
          total += n
      }
      return total
  }

  func joinWith(sep string, parts ...string) string {
      return strings.Join(parts, sep)
  }

  func main() {
      prices := []int{5000, 12500, 2500}
      fmt.Println(sum(), sum(1, 2), sum(prices...))
      fmt.Println(joinWith("-", "a", "b", "c"))
  }
  ''')),
  M('''
  ## Functions are values

  Functions can be stored in variables, passed as arguments and returned. A function type is written `func(int) string`. A **closure** is a function literal that uses variables from around it; those variables live as long as the closure does.
  ''', '''
  ## Fungsi adalah nilai

  Fungsi bisa disimpan di variabel, dioper sebagai argumen, dan dikembalikan. Tipe fungsi ditulis `func(int) string`. **Closure** adalah function literal yang memakai variabel di sekitarnya; variabel-variabel itu hidup selama closure-nya hidup.
  '''),
  R(G('''
  package main

  import "fmt"

  func apply(values []int, f func(int) int) []int {
      out := make([]int, len(values))
      for i, v := range values {
          out[i] = f(v)
      }
      return out
  }

  func counter() func() int {
      count := 0
      return func() int {
          count++
          return count
      }
  }

  func main() {
      square := func(n int) int { return n * n }
      fmt.Println(apply([]int{1, 2, 3}, square))
      fmt.Println(apply([]int{1, 2, 3}, func(n int) int { return n + 10 }))

      next := counter()
      other := counter()
      fmt.Println(next(), next(), other(), next())
  }
  ''')),
  M('''
  ## defer

  `defer f()` schedules a call to run when the surrounding function returns, however it returns (normally, early, or by panicking). Deferred calls run last-in, first-out. It keeps clean-up next to setup: open a file, then immediately `defer file.Close()`.
  ''', '''
  ## defer

  `defer f()` menjadwalkan pemanggilan yang berjalan ketika fungsi di sekitarnya kembali, apa pun caranya (normal, lebih awal, atau karena panic). Pemanggilan yang di-defer berjalan dari yang terakhir ke yang pertama. Ini menjaga beres-beres tetap di dekat persiapannya: buka file, lalu langsung `defer file.Close()`.
  '''),
  R(G('''
  package main

  import "fmt"

  func process(name string) {
      fmt.Println("open", name)
      defer fmt.Println("close", name)
      for i := range 3 {
          defer fmt.Println("deferred", i)
      }
      if name == "" {
          return
      }
      fmt.Println("working on", name)
  }

  func main() {
      process("report.txt")
  }
  ''')),
  M('''
  Arguments of a deferred call are evaluated immediately, which is why each `deferred` line prints its own `i`.
  ''', '''
  Argumen pemanggilan yang di-defer dihitung saat itu juga, itulah sebabnya setiap baris `deferred` mencetak `i` miliknya sendiri.
  '''),
], [
  Q(('How are arguments passed to Go functions?', 'Bagaimana argumen dioper ke fungsi Go?'),
    [('By reference', 'Berdasarkan referensi'), ('By value (copies)', 'Berdasarkan nilai (salinan)'), ('It depends on the name', 'Tergantung namanya')], 1,
    ('Pass a pointer to let the function change a variable.', 'Oper pointer agar fungsi bisa mengubah variabel.')),
  Q(('How do you pass a slice `xs` to `func sum(nums ...int)`?', 'Bagaimana mengoper slice `xs` ke `func sum(nums ...int)`?'),
    [('`sum(xs)`', '`sum(xs)`'), ('`sum(xs...)`', '`sum(xs...)`'), ('`sum(*xs)`', '`sum(*xs)`')], 1,
    ('`...` spreads the slice into the variadic parameter.', '`...` menyebarkan slice ke parameter variadic.')),
  Q(('When does a deferred call run?', 'Kapan pemanggilan yang di-defer berjalan?'),
    [('Immediately', 'Seketika'), ('When the surrounding function returns', 'Ketika fungsi di sekitarnya kembali'), ('When the program exits', 'Ketika program selesai')], 1,
    ('Several defers run in reverse order.', 'Beberapa defer berjalan dalam urutan terbalik.')),
  Q(('What does `counter()` return in the lesson?', 'Apa yang dikembalikan `counter()` di pelajaran?'),
    [('An int', 'Sebuah int'), ('A closure with its own `count`', 'Closure dengan `count` miliknya sendiri'), ('A pointer', 'Sebuah pointer')], 1,
    ('Each call creates a new `count`.', 'Setiap pemanggilan membuat `count` baru.')),
])
