import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from goutil import G
L = 'go'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('Errors as ordinary values, errors.New and fmt.Errorf, wrapping with %w, errors.Is and errors.As, custom error types, and panic and recover for the truly exceptional.',
   'Error sebagai nilai biasa, errors.New dan fmt.Errorf, membungkus dengan %w, errors.Is dan errors.As, tipe error buatan sendiri, serta panic dan recover untuk hal yang benar-benar luar biasa.'),
  25, [
  M('''
  ## Errors are values

  Go has no exceptions for ordinary failures. A function that can fail returns an `error` as its last result; `nil` means success. The caller checks it right away. This makes every failure point visible in the code, at the cost of the familiar `if err != nil` lines.
  ''', '''
  ## Error adalah nilai

  Go tidak punya exception untuk kegagalan biasa. Fungsi yang bisa gagal mengembalikan `error` sebagai hasil terakhirnya; `nil` berarti berhasil. Pemanggil langsung memeriksanya. Ini membuat setiap titik kegagalan terlihat di kode, dengan harga baris-baris `if err != nil` yang sudah akrab.
  '''),
  D('exception-flow'),
  R(G('''
  package main

  import (
      "errors"
      "fmt"
      "strconv"
  )

  func parseAge(text string) (int, error) {
      n, err := strconv.Atoi(text)
      if err != nil {
          return 0, fmt.Errorf("age %q: %w", text, err)
      }
      if n < 0 || n > 150 {
          return 0, errors.New("age out of range")
      }
      return n, nil
  }

  func main() {
      for _, t := range []string{"42", "abc", "200"} {
          age, err := parseAge(t)
          if err != nil {
              fmt.Println("error:", err)
              continue
          }
          fmt.Println("age", age)
      }
  }
  ''')),
  M('''
  ## Wrapping, errors.Is and errors.As

  `fmt.Errorf("context: %w", err)` **wraps** an error: the message gains context while the original stays inside. `errors.Is(err, target)` looks through the wrapping for a specific error value (a **sentinel** such as `fs.ErrNotExist`), and `errors.As(err, &target)` finds an error of a specific type and fills `target` with it.
  ''', '''
  ## Membungkus, errors.Is, dan errors.As

  `fmt.Errorf("konteks: %w", err)` **membungkus** sebuah error: pesannya mendapat konteks sementara error aslinya tetap di dalam. `errors.Is(err, target)` menelusuri pembungkusnya untuk mencari nilai error tertentu (sebuah **sentinel** seperti `fs.ErrNotExist`), dan `errors.As(err, &target)` mencari error bertipe tertentu lalu mengisi `target` dengannya.
  '''),
  R(G('''
  package main

  import (
      "errors"
      "fmt"
      "io/fs"
      "os"
  )

  var ErrEmpty = errors.New("config is empty")

  func loadConfig(path string) ([]byte, error) {
      data, err := os.ReadFile(path)
      if err != nil {
          return nil, fmt.Errorf("load config: %w", err)
      }
      if len(data) == 0 {
          return nil, ErrEmpty
      }
      return data, nil
  }

  func main() {
      _, err := loadConfig("settings.json")
      fmt.Println(err)
      fmt.Println(errors.Is(err, fs.ErrNotExist), errors.Is(err, ErrEmpty))

      var pathErr *fs.PathError
      if errors.As(err, &pathErr) {
          fmt.Println("operation:", pathErr.Op, "path:", pathErr.Path)
      }
  }
  ''')),
  M('''
  Never compare error **messages** as strings; compare with `errors.Is` or inspect with `errors.As`, which keep working when someone adds more context.

  ## Custom error types

  Any type with an `Error() string` method is an `error`. A struct lets the error carry data the caller can use, such as which field failed.
  ''', '''
  Jangan pernah membandingkan **pesan** error sebagai string; bandingkan dengan `errors.Is` atau periksa dengan `errors.As`, yang tetap bekerja ketika seseorang menambah konteks.

  ## Tipe error buatan sendiri

  Tipe apa pun yang punya method `Error() string` adalah `error`. Sebuah struct memungkinkan error membawa data yang bisa dipakai pemanggil, seperti field mana yang gagal.
  '''),
  R(G('''
  package main

  import (
      "errors"
      "fmt"
  )

  type ValidationError struct {
      Field string
      Msg   string
  }

  func (e *ValidationError) Error() string {
      return e.Field + ": " + e.Msg
  }

  type Signup struct {
      Email string
      Age   int
  }

  func validate(s Signup) error {
      if s.Email == "" {
          return &ValidationError{"email", "is required"}
      }
      if s.Age < 13 {
          return &ValidationError{"age", fmt.Sprintf("must be at least 13, got %d", s.Age)}
      }
      return nil
  }

  func main() {
      for _, s := range []Signup{{"ana@example.com", 20}, {"", 30}, {"b@example.com", 9}} {
          err := validate(s)
          var ve *ValidationError
          switch {
          case err == nil:
              fmt.Println("ok", s.Email)
          case errors.As(err, &ve):
              fmt.Printf("invalid %s (%v)\\n", ve.Field, err)
          }
      }
  }
  ''')),
  M('''
  ## panic and recover

  `panic` is for situations that should never happen (a programming bug, a broken invariant), not for expected failures. It unwinds the stack running deferred calls. A deferred function can call `recover()` to stop the panic and turn it into an error, which servers use so one bad request does not crash the whole program.
  ''', '''
  ## panic dan recover

  `panic` ditujukan untuk situasi yang seharusnya tidak pernah terjadi (bug pemrograman, invarian yang rusak), bukan untuk kegagalan yang diperkirakan. Ia membongkar stack sambil menjalankan pemanggilan yang di-defer. Fungsi yang di-defer bisa memanggil `recover()` untuk menghentikan panic dan mengubahnya menjadi error, yang dipakai server agar satu request yang buruk tidak menjatuhkan seluruh program.
  '''),
  R(G('''
  package main

  import "fmt"

  func safeDivide(a, b int) (result int, err error) {
      defer func() {
          if r := recover(); r != nil {
              err = fmt.Errorf("recovered: %v", r)
          }
      }()
      return a / b, nil
  }

  func main() {
      fmt.Println(safeDivide(10, 2))
      fmt.Println(safeDivide(1, 0))
      fmt.Println("still running")
  }
  ''')),
  M('''
  The named result `err` lets the deferred function change what `safeDivide` returns. Reach for this pattern at boundaries (a request handler, a worker); inside ordinary code, return errors.
  ''', '''
  Hasil bernama `err` memungkinkan fungsi yang di-defer mengubah apa yang dikembalikan `safeDivide`. Pakai pola ini di batas-batas (handler request, worker); di dalam kode biasa, kembalikan error.
  '''),
], [
  Q(('How does a Go function usually report failure?', 'Bagaimana fungsi Go biasanya melaporkan kegagalan?'),
    [('By throwing an exception', 'Dengan melempar exception'), ('By returning an `error` as its last result', 'Dengan mengembalikan `error` sebagai hasil terakhir'), ('By printing a message', 'Dengan mencetak pesan')], 1,
    ('`nil` means success.', '`nil` berarti berhasil.')),
  Q(('What does `%w` in `fmt.Errorf` do?', 'Apa yang dilakukan `%w` di `fmt.Errorf`?'),
    [('Prints a warning', 'Mencetak peringatan'), ('Wraps the error so `errors.Is`/`As` can still find it', 'Membungkus error agar `errors.Is`/`As` tetap bisa menemukannya'), ('Formats a width', 'Memformat lebar')], 1,
    ('`%v` would only copy the text.', '`%v` hanya menyalin teksnya.')),
  Q(('How should you check for "file not found"?', 'Bagaimana sebaiknya memeriksa "file tidak ditemukan"?'),
    [('`strings.Contains(err.Error(), "no such file")`', '`strings.Contains(err.Error(), "no such file")`'), ('`errors.Is(err, fs.ErrNotExist)`', '`errors.Is(err, fs.ErrNotExist)`'), ('`err == "not found"`', '`err == "not found"`')], 1,
    ('Messages can change; sentinel values do not.', 'Pesan bisa berubah; nilai sentinel tidak.')),
  Q(('When is `panic` appropriate?', 'Kapan `panic` tepat dipakai?'),
    [('For invalid user input', 'Untuk input pengguna yang salah'), ('For bugs and broken invariants that should never happen', 'Untuk bug dan invarian rusak yang seharusnya tidak pernah terjadi'), ('For every error', 'Untuk setiap error')], 1,
    ('Expected failures are returned as errors.', 'Kegagalan yang diperkirakan dikembalikan sebagai error.')),
])

lesson(L, 'modules', ('Modules and the standard library', 'Modul dan pustaka standar'),
  ('Packages and modules, go.mod, imports and exported names, adding dependencies with go get, internal packages, and a tour of the standard library.',
   'Paket dan modul, go.mod, import dan nama yang diekspor, menambah dependensi dengan go get, paket internal, dan tur pustaka standar.'),
  25, [
  M('''
  ## Packages

  A **package** is a folder of `.go` files that start with the same `package name` line. Names starting with a capital letter are exported; everything else is private to the package. A **module** is a tree of packages with a `go.mod` file at its root that names the module and lists its dependencies.
  ''', '''
  ## Paket

  **Paket** adalah folder berisi file `.go` yang diawali baris `package nama` yang sama. Nama yang diawali huruf kapital diekspor; yang lain privat bagi paket itu. **Modul** adalah pohon paket dengan file `go.mod` di akarnya yang menamai modul dan mendaftar dependensinya.
  '''),
  S('''
  shop/
  ├── go.mod              module example.com/shop
  ├── main.go             package main
  ├── cart/
  │   └── cart.go         package cart
  └── internal/
      └── tax/tax.go      package tax (only importable inside shop)
  ''', 'text'),
  S(G('''
  // cart/cart.go
  package cart

  import "example.com/shop/internal/tax"

  type Item struct {
      Name  string
      Price int
      Qty   int
  }

  // Total returns the price of all items including tax.
  func Total(items []Item) int {
      sub := 0
      for _, it := range items {
          sub += it.Price * it.Qty
      }
      return tax.Add(sub)
  }
  ''')),
  S(G('''
  // main.go
  package main

  import (
      "fmt"

      "example.com/shop/cart"
  )

  func main() {
      items := []cart.Item{{Name: "tea", Price: 5000, Qty: 2}}
      fmt.Println(cart.Total(items))
  }
  ''')),
  M('''
  - Import paths start with the module path (`example.com/shop/cart`); you then refer to the package by its name (`cart.Total`).
  - A package named `internal` can only be imported by code inside the parent folder, a compiler-enforced way to keep helpers private.
  - Import cycles (a imports b imports a) are not allowed; they usually mean a third package is missing.

  ## Dependencies

  `go get github.com/google/uuid@latest` adds a dependency: `go.mod` records the version and `go.sum` records checksums so every build uses exactly the same code. `go mod tidy` removes what is no longer imported. Versions follow semantic versioning, and a major version 2 or higher becomes part of the path (`/v2`).
  ''', '''
  - Path import diawali path modul (`example.com/shop/cart`); kamu lalu merujuk paketnya dengan namanya (`cart.Total`).
  - Paket bernama `internal` hanya bisa diimpor oleh kode di dalam folder induknya, cara yang ditegakkan compiler untuk menjaga helper tetap privat.
  - Siklus import (a mengimpor b yang mengimpor a) tidak diizinkan; biasanya itu berarti ada paket ketiga yang kurang.

  ## Dependensi

  `go get github.com/google/uuid@latest` menambah dependensi: `go.mod` mencatat versinya dan `go.sum` mencatat checksum agar setiap build memakai kode yang persis sama. `go mod tidy` membuang yang tidak lagi diimpor. Versi mengikuti semantic versioning, dan versi mayor 2 ke atas menjadi bagian dari path (`/v2`).
  '''),
  S('''
  module example.com/shop

  go 1.26

  require github.com/google/uuid v1.6.0
  ''', 'text'),
  M('''
  ## The standard library

  Go's standard library is large and well documented (pkg.go.dev/std); many programs need nothing else. Some packages you will meet constantly:

  | Package | For |
  | --- | --- |
  | `fmt`, `strings`, `strconv`, `unicode` | text |
  | `slices`, `maps`, `sort`, `cmp` | collections |
  | `os`, `io`, `bufio`, `path/filepath` | files and streams |
  | `encoding/json`, `encoding/csv` | data formats |
  | `time`, `math`, `math/rand/v2` | time, maths, random numbers |
  | `net/http` | HTTP clients and servers |
  | `sync`, `context` | concurrency |
  | `testing` | tests |
  ''', '''
  ## Pustaka standar

  Pustaka standar Go besar dan terdokumentasi dengan baik (pkg.go.dev/std); banyak program tidak butuh yang lain. Beberapa paket yang akan sering kamu temui:

  | Paket | Untuk |
  | --- | --- |
  | `fmt`, `strings`, `strconv`, `unicode` | teks |
  | `slices`, `maps`, `sort`, `cmp` | koleksi |
  | `os`, `io`, `bufio`, `path/filepath` | file dan aliran data |
  | `encoding/json`, `encoding/csv` | format data |
  | `time`, `math`, `math/rand/v2` | waktu, matematika, angka acak |
  | `net/http` | klien dan server HTTP |
  | `sync`, `context` | konkurensi |
  | `testing` | tes |
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "math"
      "math/rand/v2"
      "path/filepath"
      "strings"
      "time"
      "unicode"
  )

  func main() {
      day := time.Date(2026, time.August, 17, 9, 30, 0, 0, time.UTC)
      fmt.Println(day.Format("2006-01-02 15:04"), day.Weekday(), day.AddDate(0, 0, 30).Format("02 Jan"))
      fmt.Println(math.Round(2.567*100)/100, math.Floor(-2.5), math.Inf(1))

      r := rand.New(rand.NewPCG(1, 2)) // seeded, so the result repeats
      fmt.Println(r.IntN(100), r.IntN(100))

      fmt.Println(filepath.Join("data", "2026", "report.csv"), filepath.Ext("photo.jpg"))
      fmt.Println(strings.Map(unicode.ToUpper, "go"), unicode.IsDigit('7'))
  }
  ''')),
  M('''
  Go's time layout uses a reference date instead of codes like `%Y`: `2006-01-02 15:04:05` is "year-month-day hour:minute:second", because the reference time is 01/02 03:04:05PM 2006. A seeded random generator gives the same numbers every run, which keeps tests and examples repeatable.
  ''', '''
  Tata letak waktu di Go memakai tanggal acuan alih-alih kode seperti `%Y`: `2006-01-02 15:04:05` berarti "tahun-bulan-hari jam:menit:detik", karena waktu acuannya adalah 01/02 03:04:05PM 2006. Generator acak yang diberi seed menghasilkan angka yang sama setiap kali dijalankan, sehingga tes dan contoh tetap bisa diulang.
  '''),
], [
  Q(('What makes a name usable from another package?', 'Apa yang membuat sebuah nama bisa dipakai dari paket lain?'),
    [('The `export` keyword', 'Kata kunci `export`'), ('Starting with a capital letter', 'Diawali huruf kapital'), ('Being in main.go', 'Berada di main.go')], 1,
    ('Lower-case names are private to the package.', 'Nama berhuruf kecil privat bagi paketnya.')),
  Q(('What does `go.sum` contain?', 'Apa isi `go.sum`?'),
    [('Test results', 'Hasil tes'), ('Checksums of dependency versions', 'Checksum dari versi dependensi'), ('The module name', 'Nama modul')], 1,
    ('They make builds reproducible and tamper-evident.', 'Ia membuat build bisa diulang dan perubahan terdeteksi.')),
  Q(('Who can import `shop/internal/tax`?', 'Siapa yang bisa mengimpor `shop/internal/tax`?'),
    [('Anyone', 'Siapa saja'), ('Only code inside the `shop` tree', 'Hanya kode di dalam pohon `shop`'), ('Only `main`', 'Hanya `main`')], 1,
    ('The compiler enforces `internal`.', 'Compiler menegakkan aturan `internal`.')),
  Q(('In Go’s time layout, what does `2006` stand for?', 'Dalam tata letak waktu Go, `2006` mewakili apa?'),
    [('The year', 'Tahun'), ('Milliseconds', 'Milidetik'), ('A time zone', 'Zona waktu')], 0,
    ('Layouts are written with the reference date.', 'Tata letak ditulis dengan tanggal acuan.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Reading and writing files with os and bufio, handling missing files, io.Reader as the universal input, JSON with struct tags, and CSV.',
   'Membaca dan menulis file dengan os dan bufio, menangani file yang tidak ada, io.Reader sebagai input universal, JSON dengan struct tag, dan CSV.'),
  25, [
  M('''
  ## Files with os

  `os.ReadFile` and `os.WriteFile` handle a whole file at once. For large files, `os.Open` returns a `*os.File` (an `io.Reader`) to read line by line with `bufio.Scanner`; always `defer f.Close()`. The browser sandbox on this page has no writable disk, so the first snippet is for reading; the rest of the lesson runs here because it works on any `io.Reader`.
  ''', '''
  ## File dengan os

  `os.ReadFile` dan `os.WriteFile` menangani seluruh file sekaligus. Untuk file besar, `os.Open` mengembalikan `*os.File` (sebuah `io.Reader`) untuk dibaca baris demi baris dengan `bufio.Scanner`; selalu `defer f.Close()`. Sandbox browser di halaman ini tidak punya disk yang bisa ditulisi, jadi potongan kode pertama untuk dibaca; sisa pelajaran berjalan di sini karena bekerja pada `io.Reader` apa pun.
  '''),
  S(G('''
  package main

  import (
      "bufio"
      "fmt"
      "log"
      "os"
  )

  func main() {
      err := os.WriteFile("notes.txt", []byte("first line\\nsecond line\\n"), 0o644)
      if err != nil {
          log.Fatal(err)
      }

      f, err := os.Open("notes.txt")
      if err != nil {
          log.Fatal(err)
      }
      defer f.Close()

      sc := bufio.NewScanner(f)
      for sc.Scan() {
          fmt.Println(sc.Text())
      }
      if err := sc.Err(); err != nil {
          log.Fatal(err)
      }

      out, _ := os.OpenFile("log.txt", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
      defer out.Close()
      fmt.Fprintln(out, "appended line")
  }
  ''')),
  M('''
  `0o644` is the Unix permission (owner can write, everyone can read). `log.Fatal` prints the error and exits. A missing file is an ordinary error you can detect:
  ''', '''
  `0o644` adalah izin Unix (pemilik bisa menulis, semua bisa membaca). `log.Fatal` mencetak error lalu keluar. File yang tidak ada adalah error biasa yang bisa kamu deteksi:
  '''),
  R(G('''
  package main

  import (
      "errors"
      "fmt"
      "io/fs"
      "os"
  )

  func main() {
      data, err := os.ReadFile("settings.json")
      switch {
      case errors.Is(err, fs.ErrNotExist):
          fmt.Println("no settings yet, using defaults")
      case err != nil:
          fmt.Println("cannot read settings:", err)
      default:
          fmt.Println(len(data), "bytes")
      }
  }
  ''')),
  M('''
  ## io.Reader: one interface for every source

  Write processing code against `io.Reader`, not a file name. Then the same function reads a file, standard input, an HTTP response body or, in tests, a `strings.NewReader`.
  ''', '''
  ## io.Reader: satu interface untuk setiap sumber

  Tulis kode pengolahan terhadap `io.Reader`, bukan nama file. Dengan begitu fungsi yang sama bisa membaca file, standard input, body respons HTTP, atau, di tes, `strings.NewReader`.
  '''),
  R(G('''
  package main

  import (
      "bufio"
      "fmt"
      "io"
      "strings"
  )

  func wordCount(r io.Reader) (lines, words int, err error) {
      sc := bufio.NewScanner(r)
      for sc.Scan() {
          lines++
          words += len(strings.Fields(sc.Text()))
      }
      return lines, words, sc.Err()
  }

  func main() {
      text := "Go is simple\\nand Go is fast\\n"
      fmt.Println(wordCount(strings.NewReader(text)))
  }
  ''')),
  M('''
  ## JSON

  `encoding/json` converts between Go values and JSON. **Struct tags** such as `` `json:"name"` `` choose the JSON key; `omitempty` leaves out zero values. Only exported (capitalised) fields are encoded. `json.Unmarshal` fills a struct and ignores unknown keys; errors report bad syntax or types.
  ''', '''
  ## JSON

  `encoding/json` mengonversi antara nilai Go dan JSON. **Struct tag** seperti `` `json:"name"` `` memilih kunci JSON-nya; `omitempty` menghilangkan nilai nol. Hanya field yang diekspor (berhuruf kapital) yang dikodekan. `json.Unmarshal` mengisi struct dan mengabaikan kunci yang tidak dikenal; error-nya melaporkan sintaks atau tipe yang salah.
  '''),
  R(G('''
  package main

  import (
      "encoding/json"
      "fmt"
  )

  type Book struct {
      Title string   `json:"title"`
      Year  int      `json:"year"`
      Tags  []string `json:"tags,omitempty"`
      notes string   // unexported: never encoded
  }

  func main() {
      b := Book{Title: "Laskar Pelangi", Year: 2005, notes: "private"}
      out, _ := json.Marshal(b)
      fmt.Println(string(out))
      pretty, _ := json.MarshalIndent([]Book{b}, "", "  ")
      fmt.Println(string(pretty))

      var books []Book
      err := json.Unmarshal([]byte(`[{"title":"Bumi","year":2014,"tags":["novel"],"extra":1}]`), &books)
      fmt.Printf("%+v %v\\n", books, err)

      var bad Book
      fmt.Println(json.Unmarshal([]byte(`{"title":"X","year":"2014"}`), &bad))
  }
  ''')),
  M('''
  ## CSV

  `encoding/csv` reads records as `[]string` and handles quoted fields with commas inside, which a plain `strings.Split` gets wrong. Convert each field yourself and report the line of bad rows.
  ''', '''
  ## CSV

  `encoding/csv` membaca record sebagai `[]string` dan menangani field berkutip yang berisi koma, yang salah ditangani `strings.Split` biasa. Konversi setiap field sendiri dan laporkan baris yang salah.
  '''),
  R(G('''
  package main

  import (
      "encoding/csv"
      "fmt"
      "strconv"
      "strings"
  )

  func main() {
      data := `item,qty,price
  tea,3,5000
  "cake, chocolate",1,18000
  rice,two,12000
  `
      r := csv.NewReader(strings.NewReader(data))
      records, err := r.ReadAll()
      if err != nil {
          fmt.Println(err)
          return
      }
      revenue := 0
      for i, rec := range records[1:] {
          qty, err1 := strconv.Atoi(rec[1])
          price, err2 := strconv.Atoi(rec[2])
          if err1 != nil || err2 != nil {
              fmt.Printf("line %d: bad number in %q\\n", i+2, rec)
              continue
          }
          fmt.Printf("%-18s %6d\\n", rec[0], qty*price)
          revenue += qty * price
      }
      fmt.Println("revenue", revenue)
  }
  ''')),
], [
  Q(('Why is `defer f.Close()` written right after `os.Open` succeeds?', 'Mengapa `defer f.Close()` ditulis tepat setelah `os.Open` berhasil?'),
    [('Close must be first', 'Close harus pertama'), ('So the file is closed however the function returns', 'Agar file ditutup apa pun cara fungsi itu kembali'), ('It opens the file', 'Ia membuka file')], 1,
    ('Deferred calls run on every return path.', 'Pemanggilan yang di-defer berjalan di setiap jalur kembali.')),
  Q(('What does `json:"tags,omitempty"` do?', 'Apa yang dilakukan `json:"tags,omitempty"`?'),
    [('Names the key `tags` and leaves it out when empty', 'Menamai kuncinya `tags` dan menghilangkannya ketika kosong'), ('Makes the field required', 'Membuat field wajib'), ('Encrypts the field', 'Mengenkripsi field')], 0,
    ('Tags control the JSON form.', 'Tag mengatur bentuk JSON-nya.')),
  Q(('Which fields does `json.Marshal` encode?', 'Field mana yang dikodekan `json.Marshal`?'),
    [('All fields', 'Semua field'), ('Only exported (capitalised) fields', 'Hanya field yang diekspor (berhuruf kapital)'), ('Only tagged fields', 'Hanya field bertag')], 1,
    ('Unexported fields are invisible to other packages, including encoding/json.', 'Field yang tidak diekspor tidak terlihat oleh paket lain, termasuk encoding/json.')),
  Q(('Why accept an `io.Reader` instead of a file name?', 'Mengapa menerima `io.Reader` alih-alih nama file?'),
    [('Files are slow', 'File itu lambat'), ('The same code then works for files, stdin, network data and test strings', 'Kode yang sama lalu bekerja untuk file, stdin, data jaringan, dan string tes'), ('Readers are required by Go', 'Reader diwajibkan Go')], 1,
    ('It also makes testing easy.', 'Ini juga membuat pengujian mudah.')),
])

lesson(L, 'functional', ('Functional style and iterators', 'Gaya fungsional dan iterator'),
  ('Functions as arguments, generic Map, Filter and Reduce, sorting with comparison functions, and iterators with iter.Seq and range-over-func.',
   'Fungsi sebagai argumen, Map, Filter, dan Reduce yang generic, mengurutkan dengan fungsi pembanding, serta iterator dengan iter.Seq dan range-over-func.'),
  25, [
  M('''
  ## Functions as building blocks

  Go is not a functional language, but functions are values and generics make small reusable helpers easy. Go style still favours a plain `for` loop when it is clearer; reach for helpers when the same shape repeats.
  ''', '''
  ## Fungsi sebagai balok penyusun

  Go bukan bahasa fungsional, tetapi fungsi adalah nilai dan generic membuat helper kecil yang bisa dipakai ulang menjadi mudah. Gaya Go tetap lebih menyukai loop `for` biasa ketika itu lebih jelas; pakai helper ketika bentuk yang sama berulang.
  '''),
  D('pipeline'),
  R(G('''
  package main

  import "fmt"

  func Map[T, U any](xs []T, f func(T) U) []U {
      out := make([]U, 0, len(xs))
      for _, x := range xs {
          out = append(out, f(x))
      }
      return out
  }

  func Filter[T any](xs []T, keep func(T) bool) []T {
      var out []T
      for _, x := range xs {
          if keep(x) {
              out = append(out, x)
          }
      }
      return out
  }

  func Reduce[T, A any](xs []T, start A, f func(A, T) A) A {
      acc := start
      for _, x := range xs {
          acc = f(acc, x)
      }
      return acc
  }

  type Order struct {
      Customer string
      Total    int
      Paid     bool
  }

  func main() {
      orders := []Order{{"Ana", 120000, true}, {"Budi", 45000, false}, {"Cici", 200000, true}}
      paid := Filter(orders, func(o Order) bool { return o.Paid })
      totals := Map(paid, func(o Order) int { return o.Total })
      revenue := Reduce(totals, 0, func(sum, t int) int { return sum + t })
      fmt.Println(totals, revenue)
      fmt.Println(Map([]int{1, 2, 3}, func(n int) string { return fmt.Sprint(n * n) }))
  }
  ''')),
  M('''
  ## Sorting with comparison functions

  `slices.SortFunc` and `slices.SortStableFunc` take a function returning negative, zero or positive. `cmp.Compare` and `cmp.Or` build multi-key orderings; `strings.Compare` does the same for strings.
  ''', '''
  ## Mengurutkan dengan fungsi pembanding

  `slices.SortFunc` dan `slices.SortStableFunc` menerima fungsi yang mengembalikan negatif, nol, atau positif. `cmp.Compare` dan `cmp.Or` membangun urutan dengan beberapa kunci; `strings.Compare` melakukan hal yang sama untuk string.
  '''),
  R(G('''
  package main

  import (
      "cmp"
      "fmt"
      "slices"
  )

  type Student struct {
      Name  string
      Score int
  }

  func main() {
      students := []Student{{"Budi", 80}, {"Ana", 92}, {"Cici", 80}, {"Dedi", 70}}
      slices.SortFunc(students, func(a, b Student) int {
          return cmp.Or(cmp.Compare(b.Score, a.Score), cmp.Compare(a.Name, b.Name))
      })
      fmt.Println(students)
      i := slices.IndexFunc(students, func(s Student) bool { return s.Score < 75 })
      fmt.Println("first below 75:", students[i].Name)
  }
  ''')),
  M('''
  ## Iterators

  Since Go 1.23 a function of type `iter.Seq[V]` (`func(yield func(V) bool)`) can be used directly in `for … range`. The iterator calls `yield` for each value and stops when `yield` returns `false` (the loop hit `break`). Values are produced one at a time, so sequences can be endless. The standard library returns iterators from `maps.Keys`, `slices.Values`, `strings.SplitSeq` and more.
  ''', '''
  ## Iterator

  Sejak Go 1.23, fungsi bertipe `iter.Seq[V]` (`func(yield func(V) bool)`) bisa dipakai langsung di `for … range`. Iterator memanggil `yield` untuk setiap nilai dan berhenti ketika `yield` mengembalikan `false` (loop-nya bertemu `break`). Nilai diproduksi satu per satu, sehingga barisannya bisa tanpa akhir. Pustaka standar mengembalikan iterator dari `maps.Keys`, `slices.Values`, `strings.SplitSeq`, dan lainnya.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "iter"
      "slices"
  )

  func Fibonacci() iter.Seq[int] {
      return func(yield func(int) bool) {
          a, b := 0, 1
          for {
              if !yield(a) {
                  return
              }
              a, b = b, a+b
          }
      }
  }

  func Take[V any](seq iter.Seq[V], n int) iter.Seq[V] {
      return func(yield func(V) bool) {
          if n <= 0 {
              return
          }
          i := 0
          for v := range seq {
              if !yield(v) {
                  return
              }
              i++
              if i == n {
                  return
              }
          }
      }
  }

  func main() {
      for f := range Fibonacci() {
          if f > 50 {
              break
          }
          fmt.Print(f, " ")
      }
      fmt.Println()
      fmt.Println(slices.Collect(Take(Fibonacci(), 10)))
  }
  ''')),
  M('''
  `slices.Collect` turns any `iter.Seq` into a slice. `iter.Seq2[K, V]` yields pairs, like `for k, v := range`.
  ''', '''
  `slices.Collect` mengubah `iter.Seq` apa pun menjadi slice. `iter.Seq2[K, V]` menghasilkan pasangan, seperti `for k, v := range`.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "iter"
      "strings"
  )

  func Enumerate[V any](xs []V) iter.Seq2[int, V] {
      return func(yield func(int, V) bool) {
          for i, x := range xs {
              if !yield(i+1, x) {
                  return
              }
          }
      }
  }

  func main() {
      for n, word := range Enumerate([]string{"go", "is", "fun"}) {
          fmt.Println(n, word)
      }
      for part := range strings.SplitSeq("a,b,c", ",") {
          fmt.Print("[", part, "]")
      }
      fmt.Println()
  }
  ''')),
], [
  Q(('What does a generic `Map[T, U any]` let you do?', 'Apa yang dimungkinkan `Map[T, U any]` yang generic?'),
    [('Transform a slice of any type into a slice of another type', 'Mengubah slice bertipe apa pun menjadi slice bertipe lain'), ('Create maps', 'Membuat map'), ('Sort values', 'Mengurutkan nilai')], 0,
    ('T is the input element type, U the output.', 'T adalah tipe elemen input, U outputnya.')),
  Q(('What does `cmp.Or(a, b)` return?', 'Apa yang dikembalikan `cmp.Or(a, b)`?'),
    [('`a || b`', '`a || b`'), ('The first argument that is not zero', 'Argumen pertama yang bukan nol'), ('The larger value', 'Nilai yang lebih besar')], 1,
    ('Ideal for "sort by this, then by that".', 'Ideal untuk "urutkan menurut ini, lalu itu".')),
  Q(('When does an `iter.Seq` stop producing values?', 'Kapan `iter.Seq` berhenti menghasilkan nilai?'),
    [('Never', 'Tidak pernah'), ('When `yield` returns false or the iterator returns', 'Ketika `yield` mengembalikan false atau iterator-nya kembali'), ('After 100 values', 'Setelah 100 nilai')], 1,
    ('`break` in the loop makes `yield` return false.', '`break` di loop membuat `yield` mengembalikan false.')),
  Q(('Which turns an iterator into a slice?', 'Mana yang mengubah iterator menjadi slice?'),
    [('`slices.Collect`', '`slices.Collect`'), ('`append`', '`append`'), ('`make`', '`make`')], 0,
    ('`slices.Sorted` collects and sorts.', '`slices.Sorted` mengumpulkan dan mengurutkan.')),
])
