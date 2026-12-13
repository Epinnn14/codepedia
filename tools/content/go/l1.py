import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from goutil import G
L = 'go'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What Go is for, the shape of every Go program, fmt.Println, how the compiler treats unused names, and reading compile errors and panics.',
   'Untuk apa Go dibuat, bentuk setiap program Go, fmt.Println, cara compiler memperlakukan nama yang tidak dipakai, serta membaca error kompilasi dan panic.'),
  15, [
  M('''
  ## What Go is

  Go is a compiled, statically typed language created at Google for building servers, command-line tools and infrastructure (Docker, Kubernetes and Terraform are written in it). It is deliberately small: few keywords, one loop statement, one official formatting style, fast compilation, garbage collection, and lightweight concurrency built into the language.

  On this page your program is compiled by the real Go toolchain built for WebAssembly and then run in your browser. Time inside the program runs on a virtual clock, so `time.Sleep` finishes instantly but programs still see the right durations.
  ''', '''
  ## Apa itu Go

  Go adalah bahasa terkompilasi dengan tipe statis yang dibuat di Google untuk membangun server, alat command-line, dan infrastruktur (Docker, Kubernetes, dan Terraform ditulis dengannya). Bahasa ini sengaja dibuat kecil: sedikit kata kunci, satu jenis perulangan, satu gaya format resmi, kompilasi cepat, garbage collection, dan konkurensi ringan yang menjadi bagian dari bahasanya.

  Di halaman ini programmu dikompilasi oleh toolchain Go sungguhan yang dibangun untuk WebAssembly lalu dijalankan di browsermu. Waktu di dalam program berjalan di jam virtual, sehingga `time.Sleep` selesai seketika tetapi program tetap melihat durasi yang benar.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  Every Go program starts in `package main`, in a function called `main`. Other packages are brought in with `import`; `fmt` (pronounced "fumpt") formats and prints text. `fmt.Println` prints its arguments separated by spaces and ends the line.
  ''', '''
  ## Program pertamamu

  Setiap program Go dimulai di `package main`, di fungsi bernama `main`. Paket lain dibawa masuk dengan `import`; `fmt` memformat dan mencetak teks. `fmt.Println` mencetak argumennya dipisah spasi lalu mengakhiri baris.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      fmt.Println("hello what can we build now?")
      fmt.Println("two", "values", 42, true)
  }
  ''')),
  M('''
  Names that start with a capital letter (`Println`) are **exported** from their package; lower-case names are private to it. There are no semicolons at the ends of lines: the compiler inserts them, which is also why an opening `{` must stay on the same line as `func main()`.

  ## Strict about unused names

  Go refuses to compile a program that imports a package it does not use or declares a local variable it never reads. It feels strict at first, but it keeps code free of leftovers.
  ''', '''
  Nama yang diawali huruf kapital (`Println`) **diekspor** dari paketnya; nama berhuruf kecil bersifat privat bagi paket itu. Tidak ada titik koma di akhir baris: compiler menyisipkannya, itulah juga sebabnya `{` pembuka harus tetap di baris yang sama dengan `func main()`.

  ## Ketat terhadap nama yang tidak dipakai

  Go menolak mengompilasi program yang mengimpor paket yang tidak dipakai atau mendeklarasikan variabel lokal yang tidak pernah dibaca. Awalnya terasa ketat, tetapi ini menjaga kode bebas dari sisa-sisa.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strings"
  )

  func main() {
      total := 10
      fmt.Println("hello")
  }
  ''')),
  M('''
  The messages read `main.go:5:2: "strings" imported and not used`: file, line, column, problem. Remove the import and use or remove `total`, and it compiles.

  ## Comments

  `//` comments run to the end of the line; `/* … */` can span lines. A comment directly above a declaration documents it, and `go doc` shows it.

  ## Errors at run time: panics

  Some mistakes can only be found while the program runs, such as reading past the end of a list. Go then **panics**: it stops and prints the message and the line (`main.go:9`) where it happened. Output printed before the panic stays.
  ''', '''
  Pesannya berbunyi `main.go:5:2: "strings" imported and not used`: file, baris, kolom, masalahnya. Hapus import itu dan pakai atau hapus `total`, maka kodenya terkompilasi.

  ## Komentar

  Komentar `//` berlaku sampai akhir baris; `/* … */` bisa mencakup beberapa baris. Komentar tepat di atas sebuah deklarasi mendokumentasikannya, dan `go doc` menampilkannya.

  ## Error saat berjalan: panic

  Beberapa kesalahan hanya bisa ditemukan ketika program berjalan, seperti membaca melewati ujung sebuah daftar. Go lalu **panic**: ia berhenti dan mencetak pesan serta baris (`main.go:9`) tempat kejadiannya. Output yang tercetak sebelum panic tetap ada.
  '''),
  R(G('''
  package main

  import "fmt"

  // main prints the first three scores.
  func main() {
      scores := []int{90, 85}
      fmt.Println("start")
      fmt.Println(scores[0], scores[1], scores[2]) /* only two exist */
  }
  ''')),
  M('''
  ## Running Go on your computer

  Install Go from go.dev, then in an empty folder:

  - `go mod init example.com/hello` creates a module (a project),
  - save the program as `main.go` and run `go run .`,
  - `go build` produces a single executable file you can copy to another machine,
  - `gofmt -w .` (or your editor on save) formats the code the one standard way.
  ''', '''
  ## Menjalankan Go di komputermu

  Pasang Go dari go.dev, lalu di sebuah folder kosong:

  - `go mod init example.com/hello` membuat modul (sebuah proyek),
  - simpan program sebagai `main.go` lalu jalankan `go run .`,
  - `go build` menghasilkan satu file executable yang bisa kamu salin ke mesin lain,
  - `gofmt -w .` (atau editormu saat menyimpan) memformat kode dengan satu cara standar.
  '''),
], [
  Q(('Where does every Go program start running?', 'Di mana setiap program Go mulai berjalan?'),
    [('At the first line of the file', 'Di baris pertama file'), ('In `func main()` of `package main`', 'Di `func main()` dari `package main`'), ('In `init.go`', 'Di `init.go`')], 1,
    ('`main` in package `main` is the entry point.', '`main` di paket `main` adalah titik masuk.')),
  Q(('What happens if you import a package and never use it?', 'Apa yang terjadi jika kamu mengimpor paket dan tidak pernah memakainya?'),
    [('A warning', 'Peringatan'), ('A compile error', 'Error kompilasi'), ('Nothing', 'Tidak ada')], 1,
    ('Unused imports and local variables are errors in Go.', 'Import dan variabel lokal yang tidak dipakai adalah error di Go.')),
  Q(('Why is `fmt.Println` written with a capital P?', 'Mengapa `fmt.Println` ditulis dengan P kapital?'),
    [('Style only', 'Hanya gaya'), ('Capitalised names are exported from their package', 'Nama berhuruf kapital diekspor dari paketnya'), ('It is a constant', 'Itu konstanta')], 1,
    ('Lower-case names stay private to the package.', 'Nama berhuruf kecil tetap privat bagi paketnya.')),
  Q(('What is a panic?', 'Apa itu panic?'),
    [('A compile error', 'Error kompilasi'), ('A run-time failure that stops the program', 'Kegagalan saat berjalan yang menghentikan program'), ('A warning from gofmt', 'Peringatan dari gofmt')], 1,
    ('Output printed before it stays visible.', 'Output yang tercetak sebelumnya tetap terlihat.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('var and :=, zero values, the basic types, constants and iota, explicit conversions, and strconv for turning text into numbers.',
   'var dan :=, nilai nol, tipe-tipe dasar, konstanta dan iota, konversi eksplisit, serta strconv untuk mengubah teks menjadi angka.'),
  20, [
  M('''
  ## Declaring variables

  `var name type = value` declares a variable. Inside functions the short form `name := value` is more common: the type is inferred from the value. A variable declared without a value gets its type's **zero value**: `0`, `""`, `false`, or `nil` for pointers, slices, maps and similar. There is no "uninitialised" state.
  ''', '''
  ## Mendeklarasikan variabel

  `var nama tipe = nilai` mendeklarasikan variabel. Di dalam fungsi, bentuk pendek `nama := nilai` lebih umum: tipenya disimpulkan dari nilainya. Variabel yang dideklarasikan tanpa nilai mendapat **nilai nol** dari tipenya: `0`, `""`, `false`, atau `nil` untuk pointer, slice, map, dan sejenisnya. Tidak ada keadaan "belum diinisialisasi".
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      var city string = "Bandung"
      count := 3 // inferred int
      var price float64
      var ok bool
      var name string
      count = count + 1
      fmt.Println(city, count, price, ok, len(name))
      a, b := 1, 2
      a, b = b, a // swap
      fmt.Println(a, b)
  }
  ''')),
  M('''
  ## The basic types

  | Type | Holds |
  | --- | --- |
  | `int`, `int8` … `int64` | signed whole numbers (`int` is 64 bits on modern machines) |
  | `uint`, `uint8` (`byte`) … `uint64` | unsigned whole numbers |
  | `float64`, `float32` | numbers with a fraction |
  | `string` | text, as UTF-8 bytes |
  | `rune` | one Unicode code point (an `int32`) |
  | `bool` | `true` or `false` |

  `%T` in `fmt.Printf` prints a value's type, and `%v` its value.
  ''', '''
  ## Tipe-tipe dasar

  | Tipe | Isi |
  | --- | --- |
  | `int`, `int8` … `int64` | bilangan bulat bertanda (`int` 64 bit di mesin modern) |
  | `uint`, `uint8` (`byte`) … `uint64` | bilangan bulat tanpa tanda |
  | `float64`, `float32` | bilangan dengan pecahan |
  | `string` | teks, sebagai byte UTF-8 |
  | `rune` | satu code point Unicode (sebuah `int32`) |
  | `bool` | `true` atau `false` |

  `%T` di `fmt.Printf` mencetak tipe sebuah nilai, dan `%v` nilainya.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      age := 25
      price := 4.5
      initial := 'S'
      var small int8 = 127
      fmt.Printf("%v %T\\n", age, age)
      fmt.Printf("%v %T\\n", price, price)
      fmt.Printf("%v %c %T\\n", initial, initial, initial)
      small++
      fmt.Println(small) // wraps around
  }
  ''')),
  M('''
  `int8` holds -128 to 127; adding one to 127 silently wraps around to -128. Choose `int` unless you have a reason for a fixed size.

  ## Constants and iota

  `const` values are fixed at compile time. Untyped constants such as `const Pi = 3.14159` fit wherever they are used. Inside a `const` block, `iota` counts 0, 1, 2 …, the usual way to make enumerations.
  ''', '''
  `int8` menampung -128 sampai 127; menambah satu pada 127 diam-diam berputar menjadi -128. Pilih `int` kecuali ada alasan untuk ukuran tetap.

  ## Konstanta dan iota

  Nilai `const` ditetapkan saat kompilasi. Konstanta tanpa tipe seperti `const Pi = 3.14159` cocok di mana pun ia dipakai. Di dalam blok `const`, `iota` menghitung 0, 1, 2 …, cara yang biasa untuk membuat enumerasi.
  '''),
  R(G('''
  package main

  import "fmt"

  type Weekday int

  const (
      Sunday Weekday = iota
      Monday
      Tuesday
  )

  const (
      KB = 1 << (10 * (iota + 1))
      MB
      GB
  )

  func main() {
      const taxRate = 0.11
      fmt.Println(Sunday, Monday, Tuesday)
      fmt.Println(KB, MB, GB)
      fmt.Println(150000 * taxRate)
  }
  ''')),
  M('''
  ## Conversions

  Go never converts between types silently, not even from `int` to `float64`. Write the conversion as `T(value)`. Converting a float to an integer cuts off the fraction.
  ''', '''
  ## Konversi

  Go tidak pernah mengonversi antartipe secara diam-diam, bahkan dari `int` ke `float64`. Tulis konversinya sebagai `T(nilai)`. Mengonversi float menjadi bilangan bulat memotong pecahannya.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      items := 3
      price := 12500.0
      total := price * float64(items)
      f := 7.9
      fmt.Println(total, int(f), float64(7)/2)
  }
  ''')),
  M('''
  Forgetting the conversion is a compile error that names both types:
  ''', '''
  Lupa menulis konversi adalah error kompilasi yang menyebut kedua tipenya:
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      items := 3
      price := 12500.0
      fmt.Println(price * items)
  }
  ''')),
  M('''
  ## Text to numbers: strconv

  Converting a `string` to a number can fail, so `strconv.Atoi` and `strconv.ParseFloat` return **two** values: the number and an `error`. Check the error before using the number; lesson 13 covers errors in depth.
  ''', '''
  ## Teks menjadi angka: strconv

  Mengonversi `string` menjadi angka bisa gagal, jadi `strconv.Atoi` dan `strconv.ParseFloat` mengembalikan **dua** nilai: angkanya dan sebuah `error`. Periksa error-nya sebelum memakai angkanya; pelajaran 13 membahas error secara mendalam.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strconv"
  )

  func main() {
      n, err := strconv.Atoi("42")
      fmt.Println(n+1, err)

      _, err = strconv.Atoi("4x2")
      fmt.Println(err)

      x, _ := strconv.ParseFloat("3.5", 64)
      s := strconv.Itoa(99) + "!"
      fmt.Println(x*2, s, fmt.Sprint(12.5))
  }
  ''')),
  M('''
  The blank identifier `_` discards a value you do not need, which keeps the "unused variable" rule happy.
  ''', '''
  Identifier kosong `_` membuang nilai yang tidak kamu butuhkan, sehingga aturan "variabel tidak dipakai" tetap terpenuhi.
  '''),
], [
  Q(('What value does `var n int` hold before any assignment?', 'Nilai apa yang disimpan `var n int` sebelum ada penugasan?'),
    [('Nothing, it is uninitialised', 'Tidak ada, belum diinisialisasi'), ('`0`, the zero value', '`0`, nilai nol'), ('`nil`', '`nil`')], 1,
    ('Every type has a zero value.', 'Setiap tipe punya nilai nol.')),
  Q(('Which compiles: `price * items` with `price float64` and `items int`?', 'Mana yang terkompilasi: `price * items` dengan `price float64` dan `items int`?'),
    [('As written', 'Apa adanya'), ('`price * float64(items)`', '`price * float64(items)`'), ('Neither', 'Keduanya tidak')], 1,
    ('Go has no implicit numeric conversion.', 'Go tidak punya konversi angka implisit.')),
  Q(('What does `strconv.Atoi` return?', 'Apa yang dikembalikan `strconv.Atoi`?'),
    [('An int', 'Sebuah int'), ('An int and an error', 'Sebuah int dan sebuah error'), ('A string', 'Sebuah string')], 1,
    ('Check the error before trusting the number.', 'Periksa error-nya sebelum memercayai angkanya.')),
  Q(('What does `iota` do in a `const` block?', 'Apa yang dilakukan `iota` di blok `const`?'),
    [('Counts 0, 1, 2 … for each constant', 'Menghitung 0, 1, 2 … untuk setiap konstanta'), ('Generates random numbers', 'Menghasilkan angka acak'), ('Marks a constant as private', 'Menandai konstanta sebagai privat')], 0,
    ('Each line of the block repeats the last expression with the next iota.', 'Setiap baris blok mengulang ekspresi terakhir dengan iota berikutnya.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic and integer division, overflow, comparison, &&, || and !, why Go has no ternary operator, bit operators, and ++ as a statement.',
   'Aritmetika dan pembagian bilangan bulat, overflow, perbandingan, &&, ||, dan !, mengapa Go tidak punya operator ternary, operator bit, dan ++ sebagai pernyataan.'),
  15, [
  M('''
  ## Arithmetic

  `+ - * / %` work as expected, with one rule to remember: dividing two integers gives an integer (the fraction is dropped toward zero). Make one side a float to get a fraction. `%` is the remainder and keeps the sign of the left side. Integer division by a constant zero does not compile; by a variable that is zero, it panics.
  ''', '''
  ## Aritmetika

  `+ - * / %` bekerja seperti yang diharapkan, dengan satu aturan yang perlu diingat: membagi dua bilangan bulat menghasilkan bilangan bulat (pecahannya dibuang ke arah nol). Jadikan salah satu sisi float untuk mendapat pecahan. `%` adalah sisa bagi dan mengikuti tanda sisi kiri. Pembagian bilangan bulat dengan konstanta nol tidak terkompilasi; dengan variabel bernilai nol, ia panic.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "math"
  )

  func main() {
      a, b := 17, 5
      fmt.Println(a+b, a-b, a*b, a/b, a%b)
      fmt.Println(float64(a)/float64(b), -17/5, -17%5)
      fmt.Println(math.Pow(2, 10), math.Sqrt(2), math.MaxInt64)
      fmt.Println(0.1 + 0.2)
  }
  ''')),
  M('''
  The last line prints `0.3` because Go evaluates constant expressions exactly at compile time. With variables the usual floating-point rounding appears, as the next example shows.

  ## Comparison and logic

  `== != < <= > >=` compare values of the **same** type. `&&` and `||` only evaluate the right side when needed, and work only on `bool`: there is no "truthy" `0` or `""` in Go, so `if count {}` does not compile; write `if count > 0 {}`.
  ''', '''
  Baris terakhir mencetak `0.3` karena Go menghitung ekspresi konstan secara tepat saat kompilasi. Dengan variabel, pembulatan floating-point yang biasa muncul, seperti yang ditunjukkan contoh berikutnya.

  ## Perbandingan dan logika

  `== != < <= > >=` membandingkan nilai dengan tipe yang **sama**. `&&` dan `||` hanya menghitung sisi kanan jika perlu, dan hanya bekerja pada `bool`: tidak ada `0` atau `""` yang dianggap "truthy" di Go, sehingga `if count {}` tidak terkompilasi; tulis `if count > 0 {}`.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      x, y := 0.1, 0.2
      fmt.Println(x+y, x+y == 0.3)

      score := 72
      passed := score >= 70
      fmt.Println(passed, score == 72, score != 70, !passed)
      fmt.Println(score > 0 && score <= 100, score < 0 || score > 100)
      fmt.Println("apple" < "banana", "Zebra" < "apple")
  }
  ''')),
  M('''
  ## No ternary operator

  Go has no `cond ? a : b`. Use an `if` that assigns, which is longer but impossible to nest into something unreadable.
  ''', '''
  ## Tidak ada operator ternary

  Go tidak punya `kondisi ? a : b`. Pakai `if` yang memberi nilai, yang lebih panjang tetapi tidak mungkin disusun bertingkat menjadi sesuatu yang sulit dibaca.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      items := 1
      label := "items"
      if items == 1 {
          label = "item"
      }
      fmt.Println(items, label)
  }
  ''')),
  M('''
  ## Increment and compound assignment

  `x += 5`, `x *= 2`, `x %= 3` and friends update a variable. `x++` and `x--` exist, but they are **statements**, not expressions: `y := x++` does not compile, and there is no `++x`.

  ## Bit operators

  `&` (and), `|` (or), `^` (xor), `&^` (and not), `<<` and `>>` (shifts) work on integers. They are common for flags and permissions.
  ''', '''
  ## Increment dan penugasan gabungan

  `x += 5`, `x *= 2`, `x %= 3`, dan sejenisnya memperbarui variabel. `x++` dan `x--` ada, tetapi keduanya **pernyataan**, bukan ekspresi: `y := x++` tidak terkompilasi, dan tidak ada `++x`.

  ## Operator bit

  `&` (and), `|` (or), `^` (xor), `&^` (and not), `<<` dan `>>` (geser) bekerja pada bilangan bulat. Operator ini umum untuk flag dan izin.
  '''),
  R(G('''
  package main

  import "fmt"

  const (
      Read = 1 << iota // 1
      Write            // 2
      Exec             // 4
  )

  func main() {
      total := 10
      total += 5
      total *= 2
      total++
      fmt.Println(total)

      perm := Read | Write
      fmt.Println(perm, perm&Write != 0, perm&Exec != 0)
      perm &^= Write
      fmt.Printf("%03b\\n", perm)
  }
  ''')),
], [
  Q(('What is `7 / 2` when both are `int`?', 'Berapa `7 / 2` jika keduanya `int`?'),
    [('3.5', '3,5'), ('3', '3'), ('4', '4')], 1,
    ('Integer division drops the fraction.', 'Pembagian bilangan bulat membuang pecahannya.')),
  Q(('Does `if count { … }` compile when `count` is an `int`?', 'Apakah `if count { … }` terkompilasi ketika `count` bertipe `int`?'),
    [('Yes, 0 is false', 'Ya, 0 bernilai false'), ('No, conditions must be `bool`', 'Tidak, kondisi harus `bool`'), ('Only in Go 1.22+', 'Hanya di Go 1.22+')], 1,
    ('Write `count > 0`.', 'Tulis `count > 0`.')),
  Q(('How do you choose between two values in Go?', 'Bagaimana memilih di antara dua nilai di Go?'),
    [('`cond ? a : b`', '`cond ? a : b`'), ('An `if` statement that assigns', 'Pernyataan `if` yang memberi nilai'), ('`a or b`', '`a or b`')], 1,
    ('There is no ternary operator.', 'Tidak ada operator ternary.')),
  Q(('Which is valid Go?', 'Mana yang merupakan Go yang sah?'),
    [('`y := x++`', '`y := x++`'), ('`x++`', '`x++`'), ('`++x`', '`++x`')], 1,
    ('`++` is a statement on its own line.', '`++` adalah pernyataan di barisnya sendiri.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Strings as UTF-8 bytes, runes, len versus counting characters, the strings package, building text with strings.Builder, and raw string literals.',
   'String sebagai byte UTF-8, rune, len versus menghitung karakter, paket strings, membangun teks dengan strings.Builder, dan raw string literal.'),
  20, [
  M('''
  ## Strings are bytes

  A Go `string` is an immutable sequence of **bytes**, almost always UTF-8 text. `len(s)` counts bytes, not characters: an `é` takes two bytes and an emoji four. Indexing `s[i]` gives a byte. To work with characters, use **runes** (Unicode code points): `range` over a string yields them, and `utf8.RuneCountInString` counts them.
  ''', '''
  ## String adalah byte

  `string` di Go adalah rangkaian **byte** yang tidak bisa diubah, hampir selalu berupa teks UTF-8. `len(s)` menghitung byte, bukan karakter: `é` memakai dua byte dan emoji empat. Mengindeks `s[i]` menghasilkan sebuah byte. Untuk bekerja dengan karakter, pakai **rune** (code point Unicode): `range` atas string menghasilkan rune, dan `utf8.RuneCountInString` menghitungnya.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "unicode/utf8"
  )

  func main() {
      word := "kopi☕"
      fmt.Println(len(word), utf8.RuneCountInString(word))
      fmt.Println(word[0], string(word[0]))
      for i, r := range "héllo" {
          fmt.Printf("%d:%c ", i, r)
      }
      fmt.Println()
      runes := []rune(word)
      fmt.Println(string(runes[len(runes)-1]))
  }
  ''')),
  M('''
  The indexes jump from 1 to 3 because `é` occupies bytes 1 and 2. Converting to `[]rune` gives one element per character, which is what you want for reversing or slicing by character.

  ## The strings package

  | Function | What it does |
  | --- | --- |
  | `strings.ToUpper`, `ToLower` | changes case |
  | `strings.TrimSpace`, `Trim(s, cut)` | removes surrounding characters |
  | `strings.Contains`, `HasPrefix`, `HasSuffix` | tests for text |
  | `strings.Index(s, sub)` | position, or -1 |
  | `strings.Split`, `Fields`, `Join` | text to slice and back (`Fields` splits on any whitespace) |
  | `strings.ReplaceAll`, `Repeat` | substitutes or repeats |
  | `strings.EqualFold` | case-insensitive comparison |
  ''', '''
  Indeksnya melompat dari 1 ke 3 karena `é` menempati byte 1 dan 2. Mengonversi ke `[]rune` memberi satu elemen per karakter, yang kamu butuhkan untuk membalik atau memotong berdasarkan karakter.

  ## Paket strings

  | Fungsi | Fungsinya |
  | --- | --- |
  | `strings.ToUpper`, `ToLower` | mengubah huruf besar kecil |
  | `strings.TrimSpace`, `Trim(s, cut)` | membuang karakter di sekelilingnya |
  | `strings.Contains`, `HasPrefix`, `HasSuffix` | menguji keberadaan teks |
  | `strings.Index(s, sub)` | posisi, atau -1 |
  | `strings.Split`, `Fields`, `Join` | teks menjadi slice dan sebaliknya (`Fields` memecah di spasi apa pun) |
  | `strings.ReplaceAll`, `Repeat` | mengganti atau mengulang |
  | `strings.EqualFold` | perbandingan tanpa membedakan huruf besar kecil |
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strings"
  )

  func main() {
      raw := "  Nasi Goreng, Mie Ayam, Sate  "
      menu := strings.Split(strings.TrimSpace(raw), ", ")
      fmt.Println(menu, len(menu))
      fmt.Println(strings.Join(menu, " | "))
      fmt.Println(strings.Contains(raw, "Sate"), strings.Index(raw, "Mie"), strings.HasPrefix(menu[0], "Nasi"))
      fmt.Println(strings.Fields("  a   b c "), strings.ToUpper("go"), strings.Repeat("ab", 3))
      fmt.Println(strings.ReplaceAll("a-b-c", "-", "/"), strings.EqualFold("Go", "GO"))
  }
  ''')),
  M('''
  `fmt.Println` shows a slice of strings as `[Nasi Goreng Mie Ayam Sate]`, without quotes; use `%q` to see each element quoted.

  ## Building strings

  Strings are immutable, so `s += piece` in a loop copies the whole string each time. `strings.Builder` appends efficiently. `fmt.Sprintf` formats into a string instead of printing.
  ''', '''
  `fmt.Println` menampilkan slice berisi string sebagai `[Nasi Goreng Mie Ayam Sate]`, tanpa tanda kutip; pakai `%q` untuk melihat setiap elemen dalam tanda kutip.

  ## Membangun string

  String tidak bisa diubah, jadi `s += potongan` di dalam loop menyalin seluruh string setiap kali. `strings.Builder` menambahkan dengan efisien. `fmt.Sprintf` memformat menjadi string alih-alih mencetaknya.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strings"
  )

  func main() {
      var b strings.Builder
      for i := 1; i <= 3; i++ {
          fmt.Fprintf(&b, "row %d;", i)
      }
      b.WriteString(" done")
      fmt.Println(b.String())

      line := fmt.Sprintf("%-8s|%6.2f|%q", "tea", 4500.5, "hi")
      fmt.Println(line, len(line))
      fmt.Printf("%q\\n", []string{"a b", "c"})
  }
  ''')),
  M('''
  ## Raw strings and comparing

  Backquoted strings (`` `C:\\path\\n` ``) are **raw**: no escapes, and they can span lines; handy for regular expressions, JSON and file paths. Strings compare with `==` and `<` byte by byte.
  ''', '''
  ## Raw string dan membandingkan

  String dengan backquote (`` `C:\\path\\n` ``) bersifat **raw**: tanpa escape, dan bisa terdiri dari beberapa baris; berguna untuk regular expression, JSON, dan path file. String dibandingkan dengan `==` dan `<` byte demi byte.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      path := `C:\\new\\table`
      json := `{
    "name": "Sari"
  }`
      fmt.Println(path)
      fmt.Println(json)
      fmt.Println("go" == "go", "Go" < "go")
  }
  ''')),
], [
  Q(('What does `len("é")` return?', 'Berapa `len("é")`?'),
    [('1', '1'), ('2', '2'), ('It does not compile', 'Tidak terkompilasi')], 1,
    ('`len` counts UTF-8 bytes.', '`len` menghitung byte UTF-8.')),
  Q(('What does `for i, r := range s` give you?', 'Apa yang diberikan `for i, r := range s`?'),
    [('Byte position and rune', 'Posisi byte dan rune'), ('Character number and byte', 'Nomor karakter dan byte'), ('Line and column', 'Baris dan kolom')], 0,
    ('`i` jumps over multi-byte characters.', '`i` melompati karakter multi-byte.')),
  Q(('Why use `strings.Builder` in a loop?', 'Mengapa memakai `strings.Builder` di dalam loop?'),
    [('`+=` does not work on strings', '`+=` tidak bekerja pada string'), ('It avoids copying the whole string on every append', 'Ia menghindari penyalinan seluruh string setiap kali menambah'), ('It sorts the text', 'Ia mengurutkan teksnya')], 1,
    ('Strings are immutable.', 'String tidak bisa diubah.')),
  Q(('Which splits `"  a   b "` into `[a b]`?', 'Mana yang memecah `"  a   b "` menjadi `[a b]`?'),
    [('`strings.Split(s, " ")`', '`strings.Split(s, " ")`'), ('`strings.Fields(s)`', '`strings.Fields(s)`'), ('`strings.Trim(s)`', '`strings.Trim(s)`')], 1,
    ('`Split` would keep empty strings between spaces.', '`Split` akan mempertahankan string kosong di antara spasi.')),
])
