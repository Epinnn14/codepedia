import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from goutil import G
L = 'go'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Fixed-size arrays, slices with len, cap and append, slicing and shared backing arrays, copy, the slices package, and two-dimensional slices.',
   'Array berukuran tetap, slice dengan len, cap, dan append, memotong slice dan array dasar yang dipakai bersama, copy, paket slices, dan slice dua dimensi.'),
  25, [
  M('''
  ## Arrays and slices

  An **array** has a fixed length that is part of its type: `[3]int` and `[4]int` are different types, and assigning an array copies all of it. Arrays are rarely used directly. A **slice** (`[]int`) is a flexible view of an underlying array: it has a length (`len`), a capacity (`cap`, room before it must grow) and grows with `append`.
  ''', '''
  ## Array dan slice

  **Array** punya panjang tetap yang menjadi bagian dari tipenya: `[3]int` dan `[4]int` adalah tipe yang berbeda, dan memberikan array menyalin seluruh isinya. Array jarang dipakai secara langsung. **Slice** (`[]int`) adalah tampilan fleksibel atas sebuah array dasar: ia punya panjang (`len`), kapasitas (`cap`, ruang sebelum harus membesar), dan bertambah dengan `append`.
  '''),
  D('list-index'),
  R(G('''
  package main

  import "fmt"

  func main() {
      week := [7]string{"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"}
      copyOfWeek := week // arrays are copied
      copyOfWeek[0] = "Monday"
      fmt.Println(week[0], copyOfWeek[0], len(week))

      var scores []int // nil slice, ready to append
      scores = append(scores, 78, 92)
      scores = append(scores, 85)
      fmt.Println(scores, len(scores), cap(scores), scores[len(scores)-1])

      names := make([]string, 0, 10) // length 0, room for 10
      names = append(names, "Ana")
      fmt.Println(names, len(names), cap(names))
  }
  ''')),
  M('''
  Always assign the result of `append` back (`s = append(s, x)`): when the capacity runs out, `append` allocates a bigger array and returns a slice of it.

  ## Slicing shares memory

  `s[a:b]` makes a new slice of elements `a` up to (not including) `b`, **sharing** the same underlying array. Changing an element through one slice is visible through the other. Use `copy` or `slices.Clone` when you need independent data.
  ''', '''
  Selalu berikan kembali hasil `append` (`s = append(s, x)`): ketika kapasitasnya habis, `append` mengalokasikan array yang lebih besar dan mengembalikan slice darinya.

  ## Memotong slice berbagi memori

  `s[a:b]` membuat slice baru berisi elemen `a` sampai (tidak termasuk) `b`, yang **berbagi** array dasar yang sama. Mengubah sebuah elemen lewat satu slice terlihat lewat slice lainnya. Pakai `copy` atau `slices.Clone` ketika kamu butuh data yang mandiri.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "slices"
  )

  func main() {
      nums := []int{10, 20, 30, 40, 50}
      middle := nums[1:4]
      middle[0] = 99
      fmt.Println(nums, middle, len(middle), cap(middle))

      independent := slices.Clone(nums[:2])
      independent[0] = -1
      fmt.Println(nums[:2], independent)

      dst := make([]int, 3)
      n := copy(dst, nums)
      fmt.Println(dst, n)
  }
  ''')),
  M('''
  ## The slices package

  `slices` provides the everyday operations: `Contains`, `Index`, `Sort`, `SortFunc`, `Reverse`, `Max`, `Min`, `Insert`, `Delete`, `Equal` and more. They work on slices of any element type (they are generic, lesson 12). Removing an element is `slices.Delete(s, i, i+1)`.
  ''', '''
  ## Paket slices

  `slices` menyediakan operasi sehari-hari: `Contains`, `Index`, `Sort`, `SortFunc`, `Reverse`, `Max`, `Min`, `Insert`, `Delete`, `Equal`, dan lainnya. Semuanya bekerja pada slice dengan tipe elemen apa pun (generic, pelajaran 12). Menghapus satu elemen ditulis `slices.Delete(s, i, i+1)`.
  '''),
  R(G('''
  package main

  import (
      "cmp"
      "fmt"
      "slices"
  )

  type Product struct {
      Name  string
      Price int
  }

  func main() {
      nums := []int{10, 9, 1, 25}
      slices.Sort(nums)
      fmt.Println(nums, slices.Contains(nums, 9), slices.Index(nums, 25), slices.Max(nums))

      queue := []string{"Ana", "Budi", "Cici", "Dedi"}
      queue = slices.Delete(queue, 1, 2)
      queue = slices.Insert(queue, 0, "Eka")
      fmt.Println(queue)

      products := []Product{{"tea", 5000}, {"cake", 18000}, {"rice", 12000}}
      slices.SortFunc(products, func(a, b Product) int { return cmp.Compare(a.Price, b.Price) })
      fmt.Println(products)
  }
  ''')),
  M('''
  `cmp.Compare(a, b)` returns -1, 0 or 1, exactly what `SortFunc` expects. To sort descending, swap the arguments.

  ## Tuples?

  Go has no tuple type. Functions return several values directly, and for grouping values you define a small `struct` (lesson 11). Arrays of fixed length, such as `[2]int`, work as simple pairs.

  ## Two dimensions

  A grid is a slice of slices, `[][]int`. Each row is created separately.
  ''', '''
  `cmp.Compare(a, b)` mengembalikan -1, 0, atau 1, persis yang diharapkan `SortFunc`. Untuk mengurutkan menurun, tukar argumennya.

  ## Tuple?

  Go tidak punya tipe tuple. Fungsi mengembalikan beberapa nilai secara langsung, dan untuk mengelompokkan nilai kamu mendefinisikan `struct` kecil (pelajaran 11). Array dengan panjang tetap, seperti `[2]int`, bisa dipakai sebagai pasangan sederhana.

  ## Dua dimensi

  Grid adalah slice berisi slice, `[][]int`. Setiap baris dibuat secara terpisah.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      rows, cols := 3, 4
      grid := make([][]int, rows)
      for r := range grid {
          grid[r] = make([]int, cols)
          for c := range grid[r] {
              grid[r][c] = r*cols + c
          }
      }
      for _, row := range grid {
          for _, v := range row {
              fmt.Printf("%3d", v)
          }
          fmt.Println()
      }
      point := [2]int{3, 4}
      fmt.Println(point[0]*point[0] + point[1]*point[1])
  }
  ''')),
], [
  Q(('What is the difference between `[3]int` and `[]int`?', 'Apa perbedaan `[3]int` dan `[]int`?'),
    [('None', 'Tidak ada'), ('The first is an array of fixed length, the second a slice that can grow', 'Yang pertama array dengan panjang tetap, yang kedua slice yang bisa bertambah'), ('The first is a pointer', 'Yang pertama pointer')], 1,
    ('Slices are views of arrays.', 'Slice adalah tampilan atas array.')),
  Q(('Why write `s = append(s, x)`?', 'Mengapa menulis `s = append(s, x)`?'),
    [('Style only', 'Hanya gaya'), ('append may return a slice of a new, bigger array', 'append bisa mengembalikan slice dari array baru yang lebih besar'), ('append returns an error', 'append mengembalikan error')], 1,
    ('Ignoring the result can lose the new element.', 'Mengabaikan hasilnya bisa kehilangan elemen baru.')),
  Q(('After `m := nums[1:3]; m[0] = 99`, what happened to `nums`?', 'Setelah `m := nums[1:3]; m[0] = 99`, apa yang terjadi pada `nums`?'),
    [('Nothing', 'Tidak ada'), ('`nums[1]` is now 99', '`nums[1]` sekarang 99'), ('`nums[0]` is now 99', '`nums[0]` sekarang 99')], 1,
    ('Slices share their underlying array.', 'Slice berbagi array dasarnya.')),
  Q(('How do you sort a slice of structs by a field?', 'Bagaimana mengurutkan slice berisi struct menurut sebuah field?'),
    [('`slices.Sort(s)`', '`slices.Sort(s)`'), ('`slices.SortFunc(s, func(a, b T) int { … })`', '`slices.SortFunc(s, func(a, b T) int { … })`'), ('`sort(s.Field)`', '`sort(s.Field)`')], 1,
    ('The function returns negative, zero or positive.', 'Fungsinya mengembalikan negatif, nol, atau positif.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('map[K]V, the comma-ok idiom, delete, counting and grouping, iterating in a stable order, and sets as maps.',
   'map[K]V, idiom comma-ok, delete, menghitung dan mengelompokkan, iterasi dengan urutan stabil, dan set sebagai map.'),
  20, [
  M('''
  ## Maps

  `map[string]int` maps string keys to int values. Create one with a literal or `make`. Reading a missing key returns the value type's **zero value**, which is often exactly what you want for counters. To tell "missing" from "zero", use the **comma-ok** form: `v, ok := m[key]`.
  ''', '''
  ## Map

  `map[string]int` memetakan kunci string ke nilai int. Buat dengan literal atau `make`. Membaca kunci yang tidak ada mengembalikan **nilai nol** dari tipe nilainya, yang sering kali memang kamu inginkan untuk penghitung. Untuk membedakan "tidak ada" dari "nol", pakai bentuk **comma-ok**: `v, ok := m[kunci]`.
  '''),
  D('hash-buckets'),
  R(G('''
  package main

  import "fmt"

  func main() {
      stock := map[string]int{"rice": 25, "salt": 4}
      stock["coffee"] = 7
      stock["salt"]--
      fmt.Println(stock, len(stock))

      fmt.Println(stock["tea"])
      if qty, ok := stock["tea"]; !ok {
          fmt.Println("no tea in stock", qty)
      }
      delete(stock, "rice")
      fmt.Println(stock)

      prices := make(map[string]float64)
      prices["tea"] = 4.5
      fmt.Println(prices)
  }
  ''')),
  M('''
  `fmt` prints maps with their keys sorted, so the output is stable. A `nil` map (declared with `var m map[string]int` and never made) can be read but panics when written to; always create maps with a literal or `make`.

  ## Counting and grouping

  The zero value makes counting a one-liner: `counts[word]++`. Grouping appends to a slice stored in the map; `append` on a missing key starts from a `nil` slice, which works.
  ''', '''
  `fmt` mencetak map dengan kunci terurut, sehingga outputnya stabil. Map `nil` (dideklarasikan dengan `var m map[string]int` dan tidak pernah dibuat) bisa dibaca tetapi panic ketika ditulisi; selalu buat map dengan literal atau `make`.

  ## Menghitung dan mengelompokkan

  Nilai nol membuat penghitungan cukup satu baris: `counts[word]++`. Pengelompokan menambahkan ke slice yang disimpan di map; `append` pada kunci yang tidak ada dimulai dari slice `nil`, dan itu berhasil.
  '''),
  R(G('''
  package main

  import (
      "cmp"
      "fmt"
      "maps"
      "slices"
      "strings"
  )

  func main() {
      words := strings.Fields("the cat and the hat and the bat")
      counts := map[string]int{}
      for _, w := range words {
          counts[w]++
      }
      keys := slices.Collect(maps.Keys(counts))
      slices.SortFunc(keys, func(a, b string) int {
          return cmp.Or(cmp.Compare(counts[b], counts[a]), cmp.Compare(a, b))
      })
      for _, k := range keys[:3] {
          fmt.Println(k, counts[k])
      }

      byLetter := map[byte][]string{}
      for _, w := range words {
          byLetter[w[0]] = append(byLetter[w[0]], w)
      }
      fmt.Println(len(byLetter), byLetter['t'])
  }
  ''')),
  M('''
  `cmp.Or` returns the first non-zero comparison: by count (descending), then alphabetically. `slices.Collect(maps.Keys(m))` gathers the keys into a slice; `slices.Sorted(maps.Keys(m))` does that and sorts in one step.

  ## Sets

  Go has no set type. A `map[T]bool` or, to use no memory for values, `map[T]struct{}` works as a set: add with `s[x] = struct{}{}`, test with `_, ok := s[x]`.
  ''', '''
  `cmp.Or` mengembalikan perbandingan pertama yang bukan nol: menurut jumlah (menurun), lalu menurut abjad. `slices.Collect(maps.Keys(m))` mengumpulkan kunci ke dalam slice; `slices.Sorted(maps.Keys(m))` melakukannya sekaligus mengurutkan dalam satu langkah.

  ## Set

  Go tidak punya tipe set. `map[T]bool` atau, agar nilai tidak memakai memori, `map[T]struct{}` berfungsi sebagai set: tambah dengan `s[x] = struct{}{}`, uji dengan `_, ok := s[x]`.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "maps"
      "slices"
  )

  type Set map[string]struct{}

  func (s Set) Add(v string)           { s[v] = struct{}{} }
  func (s Set) Has(v string) bool      { _, ok := s[v]; return ok }
  func (s Set) Sorted() []string       { return slices.Sorted(maps.Keys(s)) }

  func main() {
      morning, evening := Set{}, Set{}
      for _, n := range []string{"Ana", "Budi", "Cici", "Ana"} {
          morning.Add(n)
      }
      evening.Add("Cici")
      evening.Add("Dedi")

      both := Set{}
      for n := range morning {
          if evening.Has(n) {
              both.Add(n)
          }
      }
      fmt.Println(len(morning), morning.Has("Budi"), both.Sorted(), morning.Sorted())
  }
  ''')),
  M('''
  Methods on a named map type (`Set`) are covered in lesson 11; here they just make the set read naturally.

  ## Keys

  Any **comparable** type can be a key: numbers, strings, booleans, arrays, and structs made of comparable fields. Slices, maps and functions cannot. A struct key is a neat way to index by two values at once.
  ''', '''
  Method pada tipe map bernama (`Set`) dibahas di pelajaran 11; di sini method itu hanya membuat set-nya enak dibaca.

  ## Kunci

  Tipe apa pun yang **comparable** bisa menjadi kunci: angka, string, boolean, array, dan struct yang field-nya comparable. Slice, map, dan fungsi tidak bisa. Kunci berupa struct adalah cara rapi untuk mengindeks dengan dua nilai sekaligus.
  '''),
  R(G('''
  package main

  import "fmt"

  type Cell struct{ Row, Col int }

  func main() {
      board := map[Cell]string{}
      board[Cell{0, 0}] = "X"
      board[Cell{1, 1}] = "O"
      fmt.Println(board[Cell{1, 1}], board[Cell{2, 2}] == "", len(board))
  }
  ''')),
], [
  Q(('What does reading `m["missing"]` from a `map[string]int` give?', 'Apa hasil membaca `m["missing"]` dari `map[string]int`?'),
    [('A panic', 'Panic'), ('`0`', '`0`'), ('`nil`', '`nil`')], 1,
    ('Missing keys give the zero value.', 'Kunci yang tidak ada menghasilkan nilai nol.')),
  Q(('How do you know whether a key exists?', 'Bagaimana mengetahui apakah sebuah kunci ada?'),
    [('`v, ok := m[k]`', '`v, ok := m[k]`'), ('`m.has(k)`', '`m.has(k)`'), ('`k in m`', '`k in m`')], 0,
    ('`ok` is false when the key is missing.', '`ok` bernilai false ketika kuncinya tidak ada.')),
  Q(('What happens when you write to a nil map?', 'Apa yang terjadi ketika menulis ke map nil?'),
    [('It is created automatically', 'Dibuat otomatis'), ('A panic', 'Panic'), ('Nothing', 'Tidak ada')], 1,
    ('Create maps with `make` or a literal.', 'Buat map dengan `make` atau literal.')),
  Q(('Which type is commonly used as a set of strings?', 'Tipe mana yang umum dipakai sebagai set string?'),
    [('`[]string`', '`[]string`'), ('`map[string]struct{}`', '`map[string]struct{}`'), ('`set[string]`', '`set[string]`')], 1,
    ('Empty struct values take no memory.', 'Nilai struct kosong tidak memakai memori.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Structs and struct literals, methods with value and pointer receivers, constructor functions, unexported fields, embedding instead of inheritance, and the Stringer interface.',
   'Struct dan struct literal, method dengan receiver nilai dan pointer, fungsi konstruktor, field yang tidak diekspor, embedding alih-alih pewarisan, dan interface Stringer.'),
  30, [
  M('''
  ## Structs

  Go has no classes. A `struct` groups named fields; methods are attached to types separately. Struct literals can name fields (`User{Name: "Ana"}`), and fields left out get their zero values. Structs are values: assigning one copies all its fields.
  ''', '''
  ## Struct

  Go tidak punya class. `struct` mengelompokkan field bernama; method dilekatkan pada tipe secara terpisah. Struct literal bisa menyebut nama field (`User{Name: "Ana"}`), dan field yang tidak disebut mendapat nilai nolnya. Struct adalah nilai: memberikannya menyalin semua field-nya.
  '''),
  D('class-instances'),
  R(G('''
  package main

  import "fmt"

  type Point struct {
      X, Y float64
  }

  type User struct {
      Name  string
      Email string
      Age   int
  }

  func main() {
      p := Point{3, 4}
      q := p // a copy
      q.X = 10
      fmt.Println(p, q)

      u := User{Name: "Ana", Age: 31}
      fmt.Printf("%+v\\n", u)
      u.Email = "ana@example.com"
      fmt.Println(u.Name, u.Email != "")
  }
  ''')),
  M('''
  ## Methods and receivers

  A method is a function with a **receiver**: `func (p Point) Dist() float64`. With a value receiver the method gets a copy; with a **pointer receiver** (`func (a *Account) Deposit(n int)`) it can change the original. Go takes the address for you when you call a pointer method on a variable. Rule of thumb: if any method needs a pointer receiver, give all methods of that type pointer receivers.
  ''', '''
  ## Method dan receiver

  Method adalah fungsi dengan **receiver**: `func (p Point) Dist() float64`. Dengan receiver nilai, method menerima salinan; dengan **receiver pointer** (`func (a *Account) Deposit(n int)`), ia bisa mengubah aslinya. Go mengambil alamatnya untukmu ketika kamu memanggil method pointer pada sebuah variabel. Pegangan umum: jika ada method yang butuh receiver pointer, beri semua method tipe itu receiver pointer.
  '''),
  R(G('''
  package main

  import (
      "errors"
      "fmt"
      "math"
  )

  type Point struct{ X, Y float64 }

  func (p Point) Dist() float64 { return math.Hypot(p.X, p.Y) }

  type Account struct {
      owner   string
      balance int
  }

  func NewAccount(owner string, balance int) (*Account, error) {
      if balance < 0 {
          return nil, errors.New("balance cannot be negative")
      }
      return &Account{owner: owner, balance: balance}, nil
  }

  func (a *Account) Deposit(amount int) { a.balance += amount }
  func (a *Account) Balance() int       { return a.balance }

  func main() {
      fmt.Println(Point{3, 4}.Dist())
      acc, err := NewAccount("Nina", 50000)
      if err != nil {
          fmt.Println(err)
          return
      }
      acc.Deposit(25000)
      fmt.Println(acc.owner, acc.Balance())
      _, err = NewAccount("Budi", -1)
      fmt.Println(err)
  }
  ''')),
  M('''
  - **Constructor functions** named `NewThing` are the convention when creating a value needs validation or setup; they often return a pointer.
  - Lower-case fields (`balance`) are **unexported**: other packages cannot touch them, so the methods guard the rules. Within the same package (as here) they are still visible.

  ## Embedding instead of inheritance

  There is no `extends`. A struct can **embed** another type; the embedded type's fields and methods are **promoted** and can be used as if they were declared on the outer struct. It is composition, not inheritance: the outer type *has* the inner one.
  ''', '''
  - **Fungsi konstruktor** bernama `NewThing` adalah konvensi ketika pembuatan sebuah nilai butuh validasi atau persiapan; sering kali ia mengembalikan pointer.
  - Field berhuruf kecil (`balance`) **tidak diekspor**: paket lain tidak bisa menyentuhnya, sehingga method yang menjaga aturannya. Di dalam paket yang sama (seperti di sini) field itu tetap terlihat.

  ## Embedding alih-alih pewarisan

  Tidak ada `extends`. Sebuah struct bisa **menyematkan** (embed) tipe lain; field dan method tipe yang disematkan **dinaikkan** dan bisa dipakai seolah-olah dideklarasikan di struct luar. Ini komposisi, bukan pewarisan: tipe luar *memiliki* tipe dalam.
  '''),
  R(G('''
  package main

  import "fmt"

  type Contact struct {
      Email string
  }

  func (c Contact) Notify(msg string) string {
      return "mail to " + c.Email + ": " + msg
  }

  type Customer struct {
      Name string
      Contact // embedded
  }

  type Supplier struct {
      Company string
      Contact
  }

  func main() {
      c := Customer{Name: "Ana", Contact: Contact{Email: "ana@example.com"}}
      s := Supplier{"PT Maju", Contact{"sales@maju.id"}}
      fmt.Println(c.Email)
      fmt.Println(c.Notify("order shipped"))
      fmt.Println(s.Notify("new order"))
  }
  ''')),
  M('''
  ## Printing your types: Stringer

  If a type has a method `String() string`, `fmt` uses it whenever the value is printed. This is Go's `toString`; it works because of an interface (`fmt.Stringer`), which is the next lesson.
  ''', '''
  ## Mencetak tipemu: Stringer

  Jika sebuah tipe punya method `String() string`, `fmt` memakainya setiap kali nilainya dicetak. Inilah `toString` milik Go; ia bekerja berkat sebuah interface (`fmt.Stringer`), yang dibahas di pelajaran berikutnya.
  '''),
  R(G('''
  package main

  import "fmt"

  type Temperature float64

  func (t Temperature) String() string {
      return fmt.Sprintf("%.1f°C", float64(t))
  }

  type Money int

  func (m Money) String() string {
      return fmt.Sprintf("Rp%d", int(m))
  }

  func main() {
      temps := []Temperature{30, 37.04}
      fmt.Println(temps, Money(15000))
      fmt.Printf("%v and %d\\n", Money(500), Money(500))
  }
  ''')),
  M('''
  Methods can be declared on any type you define, not just structs: here on a `float64` and an `int`. `%d` still prints the raw number.
  ''', '''
  Method bisa dideklarasikan pada tipe apa pun yang kamu definisikan, bukan hanya struct: di sini pada `float64` dan `int`. `%d` tetap mencetak angka mentahnya.
  '''),
], [
  Q(('What does `q := p` do when `p` is a struct?', 'Apa yang dilakukan `q := p` ketika `p` adalah struct?'),
    [('Both names share one struct', 'Kedua nama berbagi satu struct'), ('Copies all fields', 'Menyalin semua field'), ('A compile error', 'Error kompilasi')], 1,
    ('Structs are values.', 'Struct adalah nilai.')),
  Q(('When does a method need a pointer receiver?', 'Kapan method butuh receiver pointer?'),
    [('When it changes the receiver', 'Ketika ia mengubah receiver-nya'), ('Never', 'Tidak pernah'), ('Only for exported methods', 'Hanya untuk method yang diekspor')], 0,
    ('A value receiver works on a copy.', 'Receiver nilai bekerja pada salinan.')),
  Q(('How does Go reuse another type’s fields and methods?', 'Bagaimana Go memakai ulang field dan method tipe lain?'),
    [('`extends`', '`extends`'), ('Embedding the type in a struct', 'Menyematkan tipe itu di sebuah struct'), ('Copying the code', 'Menyalin kodenya')], 1,
    ('Embedded members are promoted.', 'Anggota yang disematkan dinaikkan.')),
  Q(('What makes `fmt.Println(x)` use your own text for `x`?', 'Apa yang membuat `fmt.Println(x)` memakai teks buatanmu untuk `x`?'),
    [('A `String() string` method', 'Method `String() string`'), ('A `print` tag', 'Tag `print`'), ('Exported fields', 'Field yang diekspor')], 0,
    ('That satisfies `fmt.Stringer`.', 'Itu memenuhi `fmt.Stringer`.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Implicit interfaces, small interfaces from the standard library, any, type assertions and type switches, generic functions and types, and constraints.',
   'Interface implisit, interface kecil dari pustaka standar, any, type assertion dan type switch, fungsi dan tipe generic, serta batasan (constraint).'),
  30, [
  M('''
  ## Implicit interfaces

  An interface lists method signatures. A type **satisfies** an interface simply by having those methods; there is no `implements` keyword. This lets you define an interface where it is used, even for types written by someone else, long after they were written.
  ''', '''
  ## Interface implisit

  Interface mendaftar signature method. Sebuah tipe **memenuhi** interface cukup dengan memiliki method-method itu; tidak ada kata kunci `implements`. Ini memungkinkanmu mendefinisikan interface di tempat ia dipakai, bahkan untuk tipe yang ditulis orang lain, jauh setelah tipe itu ditulis.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "math"
  )

  type Shape interface {
      Area() float64
      Perimeter() float64
  }

  type Rect struct{ W, H float64 }
  type Circle struct{ R float64 }

  func (r Rect) Area() float64        { return r.W * r.H }
  func (r Rect) Perimeter() float64   { return 2 * (r.W + r.H) }
  func (c Circle) Area() float64      { return math.Pi * c.R * c.R }
  func (c Circle) Perimeter() float64 { return 2 * math.Pi * c.R }

  func describe(s Shape) string {
      return fmt.Sprintf("%T area %.2f perimeter %.2f", s, s.Area(), s.Perimeter())
  }

  func main() {
      shapes := []Shape{Rect{2, 3}, Circle{1}}
      total := 0.0
      for _, s := range shapes {
          fmt.Println(describe(s))
          total += s.Area()
      }
      fmt.Printf("total %.2f\\n", total)
  }
  ''')),
  M('''
  ## Small interfaces

  The standard library is built on tiny interfaces: `fmt.Stringer` (`String() string`), `error` (`Error() string`), `io.Reader` (`Read([]byte) (int, error)`) and `io.Writer`. Anything that reads bytes, a file, a network connection or a string, is an `io.Reader`, so one function can process all of them. The Go proverb: *the bigger the interface, the weaker the abstraction*.
  ''', '''
  ## Interface kecil

  Pustaka standar dibangun di atas interface yang sangat kecil: `fmt.Stringer` (`String() string`), `error` (`Error() string`), `io.Reader` (`Read([]byte) (int, error)`), dan `io.Writer`. Apa pun yang membaca byte, file, koneksi jaringan, atau string, adalah `io.Reader`, sehingga satu fungsi bisa memproses semuanya. Pepatah Go: *semakin besar interface-nya, semakin lemah abstraksinya*.
  '''),
  R(G('''
  package main

  import (
      "bufio"
      "fmt"
      "io"
      "os"
      "strings"
  )

  func countLines(r io.Reader) int {
      sc := bufio.NewScanner(r)
      n := 0
      for sc.Scan() {
          n++
      }
      return n
  }

  func main() {
      fmt.Println(countLines(strings.NewReader("a\\nb\\nc\\n")))
      fmt.Println(countLines(os.Stdin))
      fmt.Fprintln(os.Stdout, "Fprintln works with any io.Writer")
  }
  '''), 'one\ntwo\n'),
  M('''
  ## any, type assertions and type switches

  `any` (the empty interface `interface{}`) holds a value of any type. To get the concrete value back, use a **type assertion** `v, ok := x.(string)` or a **type switch**, which checks several types in turn.
  ''', '''
  ## any, type assertion, dan type switch

  `any` (interface kosong `interface{}`) menampung nilai bertipe apa saja. Untuk mendapatkan kembali nilai konkretnya, pakai **type assertion** `v, ok := x.(string)` atau **type switch**, yang memeriksa beberapa tipe bergiliran.
  '''),
  R(G('''
  package main

  import "fmt"

  func describe(v any) string {
      switch x := v.(type) {
      case nil:
          return "nothing"
      case int:
          return fmt.Sprintf("int %d, doubled %d", x, x*2)
      case string:
          return fmt.Sprintf("string %q of length %d", x, len(x))
      case fmt.Stringer:
          return "a Stringer: " + x.String()
      default:
          return fmt.Sprintf("something else: %T", x)
      }
  }

  type Money int

  func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

  func main() {
      for _, v := range []any{42, "hai", Money(500), 3.5, nil} {
          fmt.Println(describe(v))
      }
      var x any = "text"
      n, ok := x.(int)
      fmt.Println(n, ok)
  }
  ''')),
  M('''
  The two-value assertion never panics; `x.(int)` without `ok` would panic when `x` is not an `int`.

  ## Generics

  Since Go 1.18 functions and types can take **type parameters** in square brackets. A **constraint** says what the type must support: `any` for anything, `comparable` for types usable with `==`, `cmp.Ordered` for types with `<`. A constraint can also be a union such as `~int | ~float64`.
  ''', '''
  Assertion dengan dua nilai tidak pernah panic; `x.(int)` tanpa `ok` akan panic ketika `x` bukan `int`.

  ## Generic

  Sejak Go 1.18, fungsi dan tipe bisa menerima **parameter tipe** di dalam kurung siku. **Constraint** menyatakan apa yang harus didukung tipe itu: `any` untuk apa saja, `comparable` untuk tipe yang bisa dipakai dengan `==`, `cmp.Ordered` untuk tipe yang punya `<`. Constraint juga bisa berupa union seperti `~int | ~float64`.
  '''),
  R(G('''
  package main

  import (
      "cmp"
      "fmt"
  )

  func Max[T cmp.Ordered](values ...T) T {
      best := values[0]
      for _, v := range values[1:] {
          if v > best {
              best = v
          }
      }
      return best
  }

  type Number interface {
      ~int | ~int64 | ~float64
  }

  func Sum[T Number](values []T) T {
      var total T
      for _, v := range values {
          total += v
      }
      return total
  }

  func Index[T comparable](values []T, target T) int {
      for i, v := range values {
          if v == target {
              return i
          }
      }
      return -1
  }

  func main() {
      fmt.Println(Max(3, 9, 4), Max("kiwi", "apple"), Max(2.5, 1.5))
      fmt.Println(Sum([]int{1, 2, 3}), Sum([]float64{0.5, 0.25}))
      fmt.Println(Index([]string{"a", "b"}, "b"), Index([]int{1}, 7))
  }
  ''')),
  M('''
  ## Generic types

  Types take type parameters too. `Stack[T]` below works for any element type, and the compiler checks that you only push `T` values.
  ''', '''
  ## Tipe generic

  Tipe juga bisa menerima parameter tipe. `Stack[T]` di bawah bekerja untuk tipe elemen apa pun, dan compiler memeriksa bahwa kamu hanya mendorong nilai `T`.
  '''),
  R(G('''
  package main

  import "fmt"

  type Stack[T any] struct {
      items []T
  }

  func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }

  func (s *Stack[T]) Pop() (T, bool) {
      var zero T
      if len(s.items) == 0 {
          return zero, false
      }
      v := s.items[len(s.items)-1]
      s.items = s.items[:len(s.items)-1]
      return v, true
  }

  type Pair[K comparable, V any] struct {
      Key K
      Val V
  }

  func main() {
      var s Stack[string]
      s.Push("a")
      s.Push("b")
      v, ok := s.Pop()
      fmt.Println(v, ok, len(s.items))
      p := Pair[string, int]{"age", 30}
      fmt.Printf("%+v\\n", p)
  }
  ''')),
  M('''
  `var zero T` gives the zero value of whatever `T` is, the idiomatic way to return "nothing" from a generic function, together with an `ok` flag.
  ''', '''
  `var zero T` memberikan nilai nol dari apa pun `T` itu, cara idiomatik untuk mengembalikan "tidak ada" dari fungsi generic, bersama flag `ok`.
  '''),
], [
  Q(('How does a type declare that it implements an interface?', 'Bagaimana sebuah tipe menyatakan bahwa ia mengimplementasikan interface?'),
    [('With `implements`', 'Dengan `implements`'), ('It does not; having the methods is enough', 'Tidak perlu; memiliki method-nya sudah cukup'), ('With a comment', 'Dengan komentar')], 1,
    ('Interfaces are satisfied implicitly.', 'Interface dipenuhi secara implisit.')),
  Q(('What does `v, ok := x.(string)` do when `x` holds an int?', 'Apa yang dilakukan `v, ok := x.(string)` ketika `x` berisi int?'),
    [('Panics', 'Panic'), ('Sets `ok` to false and `v` to ""', 'Mengatur `ok` menjadi false dan `v` menjadi ""'), ('Converts the int', 'Mengonversi int-nya')], 1,
    ('The two-value form never panics.', 'Bentuk dua nilai tidak pernah panic.')),
  Q(('Which constraint allows `<` on a type parameter?', 'Constraint mana yang mengizinkan `<` pada parameter tipe?'),
    [('`any`', '`any`'), ('`comparable`', '`comparable`'), ('`cmp.Ordered`', '`cmp.Ordered`')], 2,
    ('`comparable` only allows `==` and `!=`.', '`comparable` hanya mengizinkan `==` dan `!=`.')),
  Q(('Why is `io.Reader` so widely useful?', 'Mengapa `io.Reader` begitu berguna?'),
    [('It is fast', 'Cepat'), ('Its single method lets files, networks and strings be handled by the same code', 'Method tunggalnya memungkinkan file, jaringan, dan string ditangani kode yang sama'), ('It is generic', 'Ia generic')], 1,
    ('Small interfaces are easy to satisfy.', 'Interface kecil mudah dipenuhi.')),
])
