import sys; sys.path.insert(0, 'tools/content')
from gen import *
from goutil import G
L = 'go'

exam(L, 'collections', [
  Q(('What does `append` return?', 'Apa yang dikembalikan `append`?'),
    [('Nothing', 'Tidak ada'), ('The updated slice, possibly backed by a new array', 'Slice yang diperbarui, mungkin dengan array baru'), ('An error', 'Error')], 1,
    ('Always write `s = append(s, …)`.', 'Selalu tulis `s = append(s, …)`.')),
  Q(('What does `s[1:3]` share with `s`?', 'Apa yang dibagi `s[1:3]` dengan `s`?'),
    [('Nothing', 'Tidak ada'), ('The same underlying array', 'Array dasar yang sama'), ('Only the length', 'Hanya panjangnya')], 1,
    ('Use slices.Clone for an independent copy.', 'Pakai slices.Clone untuk salinan mandiri.')),
  Q(('What does `cmp.Compare(a, b)` return when a < b?', 'Apa yang dikembalikan `cmp.Compare(a, b)` ketika a < b?'),
    [('-1', '-1'), ('0', '0'), ('1', '1')], 0,
    ('Negative, zero or positive, as SortFunc expects.', 'Negatif, nol, atau positif, seperti yang diharapkan SortFunc.')),
], [
  T(('Top three', 'Tiga teratas'),
    ('''
    Each line is `name score`. Print the three highest scores as `rank. name score` (fewer if there are fewer players); ties sorted by name A to Z. Use a struct and `slices.SortFunc`.
    ''', '''
    Setiap baris berisi `nama skor`. Cetak tiga skor tertinggi sebagai `peringkat. nama skor` (lebih sedikit jika pemainnya lebih sedikit); skor seri diurutkan menurut nama A sampai Z. Pakai struct dan `slices.SortFunc`.
    '''),
    G('''
    package main

    import "fmt"

    type Entry struct {
        Name  string
        Score int
    }

    func main() {
        var entries []Entry
        for {
            var e Entry
            if _, err := fmt.Scan(&e.Name, &e.Score); err != nil {
                break
            }
            entries = append(entries, e)
        }
        @TODO@
        fmt.Println(len(entries))
    }
    '''),
    G('''
    package main

    import (
        "cmp"
        "fmt"
        "slices"
    )

    type Entry struct {
        Name  string
        Score int
    }

    func main() {
        var entries []Entry
        for {
            var e Entry
            if _, err := fmt.Scan(&e.Name, &e.Score); err != nil {
                break
            }
            entries = append(entries, e)
        }
        slices.SortFunc(entries, func(a, b Entry) int {
            return cmp.Or(cmp.Compare(b.Score, a.Score), cmp.Compare(a.Name, b.Name))
        })
        for i, e := range entries[:min(3, len(entries))] {
            fmt.Printf("%d. %s %d\\n", i+1, e.Name, e.Score)
        }
    }
    '''),
    [('ana 70\nbudi 95\ncici 80\ndedi 60\n', '1. budi 95\n2. cici 80\n3. ana 70\n'), ('zaki 50\nadi 50\n', '1. adi 50\n2. zaki 50\n'), ('x 1\ny 3\nz 3\nw 3\n', '1. w 3\n2. y 3\n3. z 3\n')],
    ('''
    **Theory.** `slices.SortFunc` sorts in place with a comparison returning negative, zero or positive. Swapping `a` and `b` in the score comparison sorts descending; `cmp.Or` falls back to the name on ties.

    **Practice.** `fmt.Scan` can fill struct fields directly through their addresses. `entries[:min(3, len(entries))]` avoids slicing past the end when there are fewer than three players.
    ''', '''
    **Teori.** `slices.SortFunc` mengurutkan di tempat dengan pembanding yang mengembalikan negatif, nol, atau positif. Menukar `a` dan `b` pada perbandingan skor mengurutkan menurun; `cmp.Or` beralih ke nama ketika seri.

    **Praktik.** `fmt.Scan` bisa mengisi field struct langsung lewat alamatnya. `entries[:min(3, len(entries))]` menghindari pemotongan melewati ujung ketika pemainnya kurang dari tiga.
    ''')),
  T(('Rotate and chunk', 'Putar dan potong'),
    ('''
    The first line holds numbers, the second `k size`. Write generic `Rotate[T any](xs []T, k int) []T` (left by k, k may exceed the length, new slice) and `Chunk[T any](xs []T, size int) [][]T`. Print the rotated slice and its chunks with `fmt.Println`.
    ''', '''
    Baris pertama berisi angka-angka, baris kedua `k size`. Tulis `Rotate[T any](xs []T, k int) []T` (ke kiri sebanyak k, k boleh melebihi panjangnya, slice baru) dan `Chunk[T any](xs []T, size int) [][]T` yang generic. Cetak slice hasil putaran dan potongannya dengan `fmt.Println`.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strconv"
        "strings"
    )

    func Rotate[T any](xs []T, k int) []T {
        @TODO@
        return xs
    }

    func Chunk[T any](xs []T, size int) [][]T {
        return nil
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        var nums []int
        for _, f := range strings.Fields(sc.Text()) {
            n, _ := strconv.Atoi(f)
            nums = append(nums, n)
        }
        var k, size int
        sc.Scan()
        fmt.Sscan(sc.Text(), &k, &size)
        r := Rotate(nums, k)
        fmt.Println(r)
        fmt.Println(Chunk(r, size))
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strconv"
        "strings"
    )

    func Rotate[T any](xs []T, k int) []T {
        if len(xs) == 0 {
            return nil
        }
        k %= len(xs)
        out := make([]T, 0, len(xs))
        out = append(out, xs[k:]...)
        return append(out, xs[:k]...)
    }

    func Chunk[T any](xs []T, size int) [][]T {
        var out [][]T
        for i := 0; i < len(xs); i += size {
            out = append(out, xs[i:min(i+size, len(xs))])
        }
        return out
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        var nums []int
        for _, f := range strings.Fields(sc.Text()) {
            n, _ := strconv.Atoi(f)
            nums = append(nums, n)
        }
        var k, size int
        sc.Scan()
        fmt.Sscan(sc.Text(), &k, &size)
        r := Rotate(nums, k)
        fmt.Println(r)
        fmt.Println(Chunk(r, size))
    }
    '''),
    [('1 2 3 4 5\n2 2\n', '[3 4 5 1 2]\n[[3 4] [5 1] [2]]\n'), ('7 8 9\n4 3\n', '[8 9 7]\n[[8 9 7]]\n'), ('1 2 3 4\n0 1\n', '[1 2 3 4]\n[[1] [2] [3] [4]]\n')],
    ('''
    **Theory.** Type parameters make `Rotate` and `Chunk` work for slices of any element type. Building a new slice with `append(out, xs[k:]...)` leaves the input untouched; slicing alone would share it.

    **Practice.** `k %= len(xs)` handles large shifts (guard the empty case first, or `%` by zero panics). The last chunk uses `min(i+size, len(xs))` so it may be shorter.
    ''', '''
    **Teori.** Parameter tipe membuat `Rotate` dan `Chunk` bekerja untuk slice dengan tipe elemen apa pun. Membangun slice baru dengan `append(out, xs[k:]...)` membiarkan input tidak berubah; memotong saja akan berbagi array dengannya.

    **Praktik.** `k %= len(xs)` menangani pergeseran besar (jaga kasus kosong lebih dulu, kalau tidak `%` dengan nol akan panic). Potongan terakhir memakai `min(i+size, len(xs))` sehingga boleh lebih pendek.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `v, ok := m["x"]` give when "x" is missing?', 'Apa yang diberikan `v, ok := m["x"]` ketika "x" tidak ada?'),
    [('A panic', 'Panic'), ('The zero value and `false`', 'Nilai nol dan `false`'), ('`nil, nil`', '`nil, nil`')], 1,
    ('The comma-ok form tells missing from zero.', 'Bentuk comma-ok membedakan "tidak ada" dari nol.')),
  Q(('Which is a common set type in Go?', 'Mana tipe set yang umum di Go?'),
    [('`map[string]struct{}`', '`map[string]struct{}`'), ('`set[string]`', '`set[string]`'), ('`[]string`', '`[]string`')], 0,
    ('Go has no built-in set.', 'Go tidak punya set bawaan.')),
  Q(('How do you print map entries in a stable order in a loop?', 'Bagaimana mencetak entri map dengan urutan stabil di dalam loop?'),
    [('Range over the map', 'Range atas map'), ('Range over `slices.Sorted(maps.Keys(m))`', 'Range atas `slices.Sorted(maps.Keys(m))`'), ('Use a buffered channel', 'Pakai channel ber-buffer')], 1,
    ('Map iteration order varies.', 'Urutan iterasi map berubah-ubah.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all words, lower-case them and trim the characters `.,!?` from both ends; ignore words that become empty. Print `word count` lines, most frequent first and A to Z on ties.
    ''', '''
    Baca semua kata, ubah ke huruf kecil, dan pangkas karakter `.,!?` dari kedua ujungnya; abaikan kata yang menjadi kosong. Cetak baris `kata jumlah`, dari yang paling sering dan A sampai Z jika seri.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Split(bufio.ScanWords)
        counts := map[string]int{}
        for sc.Scan() {
            @TODO@
        }
        fmt.Print("")
        _ = counts
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "cmp"
        "fmt"
        "maps"
        "os"
        "slices"
        "strings"
    )

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Split(bufio.ScanWords)
        counts := map[string]int{}
        for sc.Scan() {
            w := strings.Trim(strings.ToLower(sc.Text()), ".,!?")
            if w != "" {
                counts[w]++
            }
        }
        words := slices.Collect(maps.Keys(counts))
        slices.SortFunc(words, func(a, b string) int {
            return cmp.Or(cmp.Compare(counts[b], counts[a]), cmp.Compare(a, b))
        })
        for _, w := range words {
            fmt.Println(w, counts[w])
        }
    }
    '''),
    [('The cat. The hat!\n', 'the 2\ncat 1\nhat 1\n'), ('Go, go, GO?\nstop\n', 'go 3\nstop 1\n'), ('!!! ...\n', '')],
    ('''
    **Theory.** `counts[w]++` works on a missing key because it starts from the zero value 0. Maps have no order, so collect the keys and sort them with a two-level comparison.

    **Practice.** `strings.Trim(s, ".,!?")` removes any of those characters from both ends only. Skip words that are empty after trimming so lone punctuation is not counted.
    ''', '''
    **Teori.** `counts[w]++` bekerja pada kunci yang tidak ada karena dimulai dari nilai nol 0. Map tidak berurutan, jadi kumpulkan kuncinya lalu urutkan dengan perbandingan dua tingkat.

    **Praktik.** `strings.Trim(s, ".,!?")` membuang karakter-karakter itu hanya dari kedua ujung. Lewati kata yang kosong setelah dipangkas agar tanda baca yang berdiri sendiri tidak terhitung.
    ''')),
  T(('Course overlap', 'Irisan kelas'),
    ('''
    Two lines list student names taking two courses. Print `both: …`, `only first: …` and `only second: …` with names sorted and joined by `, `, or `-` when empty. Use `map[string]struct{}` as a set.
    ''', '''
    Dua baris mendaftar nama siswa yang mengambil dua kelas. Cetak `both: …`, `only first: …`, dan `only second: …` dengan nama terurut dan digabung `, `, atau `-` jika kosong. Pakai `map[string]struct{}` sebagai set.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
    )

    type Set map[string]struct{}

    func toSet(line string) Set {
        s := Set{}
        for _, name := range strings.Fields(line) {
            s[name] = struct{}{}
        }
        return s
    }

    func show(s Set) string {
        @TODO@
        return "-"
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        first := toSet(sc.Text())
        sc.Scan()
        second := toSet(sc.Text())
        fmt.Println("both:", show(first), len(second))
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "maps"
        "os"
        "slices"
        "strings"
    )

    type Set map[string]struct{}

    func toSet(line string) Set {
        s := Set{}
        for _, name := range strings.Fields(line) {
            s[name] = struct{}{}
        }
        return s
    }

    func show(s Set) string {
        if len(s) == 0 {
            return "-"
        }
        return strings.Join(slices.Sorted(maps.Keys(s)), ", ")
    }

    func filter(a, b Set, wantInB bool) Set {
        out := Set{}
        for name := range a {
            if _, ok := b[name]; ok == wantInB {
                out[name] = struct{}{}
            }
        }
        return out
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        first := toSet(sc.Text())
        sc.Scan()
        second := toSet(sc.Text())
        fmt.Println("both:", show(filter(first, second, true)))
        fmt.Println("only first:", show(filter(first, second, false)))
        fmt.Println("only second:", show(filter(second, first, false)))
    }
    '''),
    [('ana budi cici\ncici dedi ana\n', 'both: ana, cici\nonly first: budi\nonly second: dedi\n'), ('x y\nx y\n', 'both: x, y\nonly first: -\nonly second: -\n'), ('a\nb\n', 'both: -\nonly first: a\nonly second: b\n')],
    ('''
    **Theory.** A map with empty-struct values is Go's set: membership is the comma-ok lookup, and the values cost no memory. Intersection and difference are a loop over one set testing membership in the other.

    **Practice.** One helper with a `wantInB` flag computes both intersection and difference. `slices.Sorted(maps.Keys(s))` turns the set into a sorted slice for stable output.
    ''', '''
    **Teori.** Map dengan nilai struct kosong adalah set di Go: keanggotaan diperiksa dengan lookup comma-ok, dan nilainya tidak memakan memori. Irisan dan selisih adalah loop atas satu set yang menguji keanggotaan di set lainnya.

    **Praktik.** Satu helper dengan flag `wantInB` menghitung irisan sekaligus selisih. `slices.Sorted(maps.Keys(s))` mengubah set menjadi slice terurut agar outputnya stabil.
    ''')),
])

exam(L, 'oop', [
  Q(('Why does `Deposit` use a pointer receiver `(a *Account)`?', 'Mengapa `Deposit` memakai receiver pointer `(a *Account)`?'),
    [('Pointers are faster', 'Pointer lebih cepat'), ('So it changes the caller’s account, not a copy', 'Agar ia mengubah rekening pemanggil, bukan salinannya'), ('It is required for methods', 'Diwajibkan untuk method')], 1,
    ('Value receivers work on copies.', 'Receiver nilai bekerja pada salinan.')),
  Q(('How does Go reuse behaviour between types?', 'Bagaimana Go memakai ulang perilaku antartipe?'),
    [('Inheritance with extends', 'Pewarisan dengan extends'), ('Embedding and interfaces', 'Embedding dan interface'), ('Macros', 'Makro')], 1,
    ('Composition over inheritance.', 'Komposisi alih-alih pewarisan.')),
  Q(('What is the convention for a constructor?', 'Apa konvensi untuk konstruktor?'),
    [('A function named `NewThing`', 'Fungsi bernama `NewThing`'), ('A method called `init`', 'Method bernama `init`'), ('The `constructor` keyword', 'Kata kunci `constructor`')], 0,
    ('It can validate and return an error.', 'Ia bisa memvalidasi dan mengembalikan error.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Implement `type Account struct` with an unexported balance and methods `Deposit(n int) error`, `Withdraw(n int) error` (errors `amount must be positive` for `n <= 0` and `insufficient funds`) and `Balance() int`. Input: the owner name, then `d n` / `w n` lines. Print `owner: balance` after each, or `error: <message>`.
    ''', '''
    Implementasikan `type Account struct` dengan saldo yang tidak diekspor dan method `Deposit(n int) error`, `Withdraw(n int) error` (error `amount must be positive` untuk `n <= 0` dan `insufficient funds`), serta `Balance() int`. Input: nama pemilik, lalu baris `d n` / `w n`. Cetak `pemilik: saldo` setelah setiap perintah, atau `error: <pesan>`.
    '''),
    G('''
    package main

    import "fmt"

    type Account struct {
        Owner string
        @TODO@
    }

    func (a *Account) Deposit(n int) error  { return nil }
    func (a *Account) Withdraw(n int) error { return nil }
    func (a *Account) Balance() int         { return 0 }

    func main() {
        acc := &Account{}
        fmt.Scan(&acc.Owner)
        for {
            var cmd string
            var n int
            if _, err := fmt.Scan(&cmd, &n); err != nil {
                break
            }
            var err error
            if cmd == "d" {
                err = acc.Deposit(n)
            } else {
                err = acc.Withdraw(n)
            }
            if err != nil {
                fmt.Println("error:", err)
                continue
            }
            fmt.Printf("%s: %d\\n", acc.Owner, acc.Balance())
        }
    }
    '''),
    G('''
    package main

    import (
        "errors"
        "fmt"
    )

    type Account struct {
        Owner   string
        balance int
    }

    var (
        ErrAmount = errors.New("amount must be positive")
        ErrFunds  = errors.New("insufficient funds")
    )

    func (a *Account) Deposit(n int) error {
        if n <= 0 {
            return ErrAmount
        }
        a.balance += n
        return nil
    }

    func (a *Account) Withdraw(n int) error {
        if n <= 0 {
            return ErrAmount
        }
        if n > a.balance {
            return ErrFunds
        }
        a.balance -= n
        return nil
    }

    func (a *Account) Balance() int { return a.balance }

    func main() {
        acc := &Account{}
        fmt.Scan(&acc.Owner)
        for {
            var cmd string
            var n int
            if _, err := fmt.Scan(&cmd, &n); err != nil {
                break
            }
            var err error
            if cmd == "d" {
                err = acc.Deposit(n)
            } else {
                err = acc.Withdraw(n)
            }
            if err != nil {
                fmt.Println("error:", err)
                continue
            }
            fmt.Printf("%s: %d\\n", acc.Owner, acc.Balance())
        }
    }
    '''),
    [('Nina\nd 100\nw 30\n', 'Nina: 100\nNina: 70\n'), ('Budi\nw 5\nd -1\nd 5\nw 5\n', 'error: insufficient funds\nerror: amount must be positive\nBudi: 5\nBudi: 0\n'), ('X\nd 0\n', 'error: amount must be positive\n')],
    ('''
    **Theory.** Pointer receivers let methods change the account itself. The lower-case `balance` field cannot be touched from other packages, so the methods are the only way in and they enforce the rules.

    **Practice.** Sentinel errors (`ErrAmount`, `ErrFunds`) let callers check with `errors.Is`. Validate the amount before the balance so the messages follow the stated order.
    ''', '''
    **Teori.** Receiver pointer memungkinkan method mengubah rekening itu sendiri. Field `balance` berhuruf kecil tidak bisa disentuh dari paket lain, sehingga method adalah satu-satunya jalan masuk dan merekalah yang menegakkan aturannya.

    **Praktik.** Error sentinel (`ErrAmount`, `ErrFunds`) memungkinkan pemanggil memeriksa dengan `errors.Is`. Validasi nominal sebelum saldo agar pesannya mengikuti urutan yang disebutkan.
    ''')),
  T(('Employees and pay', 'Karyawan dan gaji'),
    ('''
    Define `type Payer interface { Pay() int; Name() string }` with types `Salaried{name, monthly}` and `Hourly{name, rate, hours}` where hours over 160 pay 1.5×. Embed a `Person{Name}` struct in both to provide `Name()`. Lines are `s name monthly` or `h name rate hours`; print `name: pay` per line and `total: <sum>`.
    ''', '''
    Definisikan `type Payer interface { Pay() int; Name() string }` dengan tipe `Salaried{name, monthly}` dan `Hourly{name, rate, hours}` dengan jam di atas 160 dibayar 1,5×. Sematkan struct `Person{Name}` di keduanya untuk menyediakan `Name()`. Barisnya `s nama bulanan` atau `h nama tarif jam`; cetak `nama: gaji` per baris dan `total: <jumlah>`.
    '''),
    G('''
    package main

    import "fmt"

    type Payer interface {
        Pay() int
        Name() string
    }

    @TODO@

    func main() {
        var staff []Payer
        for {
            var kind, name string
            var a int
            if _, err := fmt.Scan(&kind, &name, &a); err != nil {
                break
            }
        }
        fmt.Println("total:", len(staff))
    }
    '''),
    G('''
    package main

    import "fmt"

    type Payer interface {
        Pay() int
        Name() string
    }

    type Person struct{ name string }

    func (p Person) Name() string { return p.name }

    type Salaried struct {
        Person
        Monthly int
    }

    func (s Salaried) Pay() int { return s.Monthly }

    type Hourly struct {
        Person
        Rate, Hours int
    }

    func (h Hourly) Pay() int {
        extra := max(0, h.Hours-160)
        return h.Rate*(h.Hours-extra) + h.Rate*extra*3/2
    }

    func main() {
        var staff []Payer
        for {
            var kind, name string
            var a int
            if _, err := fmt.Scan(&kind, &name, &a); err != nil {
                break
            }
            if kind == "s" {
                staff = append(staff, Salaried{Person{name}, a})
            } else {
                var hours int
                fmt.Scan(&hours)
                staff = append(staff, Hourly{Person{name}, a, hours})
            }
        }
        total := 0
        for _, p := range staff {
            fmt.Printf("%s: %d\\n", p.Name(), p.Pay())
            total += p.Pay()
        }
        fmt.Println("total:", total)
    }
    '''),
    [('s Ana 8000000\nh Budi 50000 100\n', 'Ana: 8000000\nBudi: 5000000\ntotal: 13000000\n'), ('h Cici 40000 170\n', 'Cici: 7000000\ntotal: 7000000\n'), ('s A 1\ns B 2\nh C 10 160\n', 'A: 1\nB: 2\nC: 1600\ntotal: 1603\n')],
    ('''
    **Theory.** Both types satisfy `Payer` implicitly: `Pay` is their own and `Name` is promoted from the embedded `Person`. A `[]Payer` holds either kind, and each call runs the right method.

    **Practice.** Read the extra `hours` value only for hourly lines. Compute overtime with `max(0, hours-160)` and multiply by `3/2` after the rate so integer division does not lose the half.
    ''', '''
    **Teori.** Kedua tipe memenuhi `Payer` secara implisit: `Pay` milik mereka sendiri dan `Name` dinaikkan dari `Person` yang disematkan. `[]Payer` menampung keduanya, dan setiap pemanggilan menjalankan method yang tepat.

    **Praktik.** Baca nilai `hours` tambahan hanya untuk baris hourly. Hitung lembur dengan `max(0, hours-160)` dan kalikan dengan `3/2` setelah tarif agar pembagian bilangan bulat tidak kehilangan setengahnya.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What does a type need to satisfy `fmt.Stringer`?', 'Apa yang dibutuhkan sebuah tipe untuk memenuhi `fmt.Stringer`?'),
    [('`implements fmt.Stringer`', '`implements fmt.Stringer`'), ('A method `String() string`', 'Method `String() string`'), ('A `Name` field', 'Field `Name`')], 1,
    ('Interfaces are satisfied implicitly.', 'Interface dipenuhi secara implisit.')),
  Q(('Which constraint allows `==` on type parameter T?', 'Constraint mana yang mengizinkan `==` pada parameter tipe T?'),
    [('`any`', '`any`'), ('`comparable`', '`comparable`'), ('`fmt.Stringer`', '`fmt.Stringer`')], 1,
    ('`cmp.Ordered` also allows `<`.', '`cmp.Ordered` juga mengizinkan `<`.')),
  Q(('What does `x.(int)` do when x holds a string?', 'Apa yang dilakukan `x.(int)` ketika x berisi string?'),
    [('Returns 0', 'Mengembalikan 0'), ('Panics', 'Panic'), ('Converts it', 'Mengonversinya')], 1,
    ('Use `v, ok := x.(int)` to avoid the panic.', 'Pakai `v, ok := x.(int)` untuk menghindari panic.')),
], [
  T(('Generic stack', 'Stack generic'),
    ('''
    Implement `type Stack[T any] struct` with `Push(T)`, `Pop() (T, bool)`, `Peek() (T, bool)` and `Len() int`. Commands: `push x`, `pop`, `peek`, `size`. Print the result of each command except `push`; print `empty` when pop or peek finds nothing.
    ''', '''
    Implementasikan `type Stack[T any] struct` dengan `Push(T)`, `Pop() (T, bool)`, `Peek() (T, bool)`, dan `Len() int`. Perintah: `push x`, `pop`, `peek`, `size`. Cetak hasil setiap perintah kecuali `push`; cetak `empty` ketika pop atau peek tidak menemukan apa pun.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
    )

    type Stack[T any] struct {
        @TODO@
    }

    func (s *Stack[T]) Push(v T) {}

    func (s *Stack[T]) Pop() (T, bool) {
        var zero T
        return zero, false
    }

    func (s *Stack[T]) Peek() (T, bool) {
        var zero T
        return zero, false
    }

    func (s *Stack[T]) Len() int { return 0 }

    func main() {
        var s Stack[string]
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            cmd, arg, _ := strings.Cut(sc.Text(), " ")
            switch cmd {
            case "push":
                s.Push(arg)
            case "pop", "peek":
                var v string
                var ok bool
                if cmd == "pop" {
                    v, ok = s.Pop()
                } else {
                    v, ok = s.Peek()
                }
                if !ok {
                    v = "empty"
                }
                fmt.Println(v)
            case "size":
                fmt.Println(s.Len())
            }
        }
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
    )

    type Stack[T any] struct {
        items []T
    }

    func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }

    func (s *Stack[T]) Pop() (T, bool) {
        v, ok := s.Peek()
        if ok {
            s.items = s.items[:len(s.items)-1]
        }
        return v, ok
    }

    func (s *Stack[T]) Peek() (T, bool) {
        var zero T
        if len(s.items) == 0 {
            return zero, false
        }
        return s.items[len(s.items)-1], true
    }

    func (s *Stack[T]) Len() int { return len(s.items) }

    func main() {
        var s Stack[string]
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            cmd, arg, _ := strings.Cut(sc.Text(), " ")
            switch cmd {
            case "push":
                s.Push(arg)
            case "pop", "peek":
                var v string
                var ok bool
                if cmd == "pop" {
                    v, ok = s.Pop()
                } else {
                    v, ok = s.Peek()
                }
                if !ok {
                    v = "empty"
                }
                fmt.Println(v)
            case "size":
                fmt.Println(s.Len())
            }
        }
    }
    '''),
    [('push a\npush b\npeek\npop\nsize\n', 'b\nb\n1\n'), ('pop\npeek\nsize\n', 'empty\nempty\n0\n'), ('push x\npop\npop\n', 'x\nempty\n')],
    ('''
    **Theory.** `Stack[T]` is written once for every element type; `var zero T` provides "no value" for whatever `T` is, paired with an `ok` flag. The zero `Stack` (a nil slice) is ready to use.

    **Practice.** Implement `Pop` with `Peek` so the empty check lives in one place. Pointer receivers are needed because `Push` and `Pop` change the slice.
    ''', '''
    **Teori.** `Stack[T]` ditulis sekali untuk setiap tipe elemen; `var zero T` menyediakan "tidak ada nilai" untuk apa pun `T` itu, berpasangan dengan flag `ok`. `Stack` bernilai nol (slice nil) siap dipakai.

    **Praktik.** Implementasikan `Pop` dengan `Peek` agar pemeriksaan kosong hanya ada di satu tempat. Receiver pointer dibutuhkan karena `Push` dan `Pop` mengubah slice-nya.
    ''')),
  T(('Describe anything', 'Jelaskan apa saja'),
    ('''
    Write `describe(v any) string` using a type switch: `int` → `int <v> (even|odd)`, `string` → `string "<v>" (<n> runes)`, `bool` → `bool <v>`, a `fmt.Stringer` → `stringer <String()>`, `nil` → `nil`, anything else → `other <type>` (with `%T`). The given `parse` turns each input line into a value of the matching type.
    ''', '''
    Tulis `describe(v any) string` dengan type switch: `int` → `int <v> (even|odd)`, `string` → `string "<v>" (<n> runes)`, `bool` → `bool <v>`, sebuah `fmt.Stringer` → `stringer <String()>`, `nil` → `nil`, lainnya → `other <tipe>` (dengan `%T`). `parse` yang sudah disediakan mengubah setiap baris input menjadi nilai dengan tipe yang sesuai.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strconv"
    )

    type Money int

    func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

    func describe(v any) string {
        @TODO@
        return "other"
    }

    func parse(s string) any {
        if s == "nil" {
            return nil
        }
        if s == "true" || s == "false" {
            return s == "true"
        }
        if len(s) > 2 && s[:2] == "Rp" {
            n, _ := strconv.Atoi(s[2:])
            return Money(n)
        }
        if n, err := strconv.Atoi(s); err == nil {
            return n
        }
        if f, err := strconv.ParseFloat(s, 64); err == nil {
            return f
        }
        return s
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(describe(parse(sc.Text())))
        }
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strconv"
        "unicode/utf8"
    )

    type Money int

    func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

    func describe(v any) string {
        switch x := v.(type) {
        case nil:
            return "nil"
        case int:
            parity := "even"
            if x%2 != 0 {
                parity = "odd"
            }
            return fmt.Sprintf("int %d (%s)", x, parity)
        case string:
            return fmt.Sprintf("string %q (%d runes)", x, utf8.RuneCountInString(x))
        case bool:
            return fmt.Sprintf("bool %t", x)
        case fmt.Stringer:
            return "stringer " + x.String()
        default:
            return fmt.Sprintf("other %T", x)
        }
    }

    func parse(s string) any {
        if s == "nil" {
            return nil
        }
        if s == "true" || s == "false" {
            return s == "true"
        }
        if len(s) > 2 && s[:2] == "Rp" {
            n, _ := strconv.Atoi(s[2:])
            return Money(n)
        }
        if n, err := strconv.Atoi(s); err == nil {
            return n
        }
        if f, err := strconv.ParseFloat(s, 64); err == nil {
            return f
        }
        return s
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(describe(parse(sc.Text())))
        }
    }
    '''),
    [('42\n', 'int 42 (even)\n'), ('-7\nhai\ntrue\n', 'int -7 (odd)\nstring "hai" (3 runes)\nbool true\n'), ('Rp500\nnil\n2.5\ncafé\n', 'stringer Rp500\nnil\nother float64\nstring "café" (4 runes)\n')],
    ('''
    **Theory.** A type switch `switch x := v.(type)` checks the dynamic type of an `any` value; inside each case `x` already has that type. An interface case such as `fmt.Stringer` matches any type with the right method.

    **Practice.** Order matters only between overlapping cases; `Money` is not an `int` (it is a distinct named type), so it falls through to the `Stringer` case. `%T` prints the type name for the default case.
    ''', '''
    **Teori.** Type switch `switch x := v.(type)` memeriksa tipe dinamis dari nilai `any`; di dalam setiap case `x` sudah bertipe itu. Case berupa interface seperti `fmt.Stringer` cocok dengan tipe apa pun yang punya method yang tepat.

    **Praktik.** Urutan hanya penting di antara case yang tumpang tindih; `Money` bukan `int` (ia tipe bernama tersendiri), jadi ia jatuh ke case `Stringer`. `%T` mencetak nama tipe untuk case bawaan.
    ''')),
])
