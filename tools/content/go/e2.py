import sys; sys.path.insert(0, 'tools/content')
from gen import *
from goutil import G
L = 'go'

exam(L, 'input-output', [
  Q(('Which verb left-aligns a string in 10 characters?', 'Verb mana yang membuat string rata kiri dalam 10 karakter?'),
    [('`%10s`', '`%10s`'), ('`%-10s`', '`%-10s`'), ('`%s10`', '`%s10`')], 1,
    ('A minus sign means left-aligned.', 'Tanda minus berarti rata kiri.')),
  Q(('What does `sc.Text()` return for an empty input line?', 'Apa yang dikembalikan `sc.Text()` untuk baris input kosong?'),
    [('`""`', '`""`'), ('`nil`', '`nil`'), ('It skips the line', 'Ia melewati barisnya')], 0,
    ('Scan returns true; the line is just empty.', 'Scan mengembalikan true; barisnya hanya kosong.')),
  Q(('Where does `fmt.Fprintln(os.Stderr, …)` write?', 'Ke mana `fmt.Fprintln(os.Stderr, …)` menulis?'),
    [('Standard output', 'Standard output'), ('Standard error', 'Standard error'), ('A file named Stderr', 'File bernama Stderr')], 1,
    ('Use it for diagnostics.', 'Pakai untuk pesan diagnostik.')),
], [
  T(('Receipt', 'Struk'),
    ('''
    Each line is `item price qty`. Print one line per item: the name left-aligned in 10 characters, then `qty x price` left-aligned in 10, then the line total right-aligned in 10. End with 30 `-` and `TOTAL` left-aligned in 20 followed by the grand total right-aligned in 10.
    ''', '''
    Setiap baris berisi `item harga jumlah`. Cetak satu baris per item: nama rata kiri dalam 10 karakter, lalu `jumlah x harga` rata kiri dalam 10, lalu total baris rata kanan dalam 10. Akhiri dengan 30 `-` dan `TOTAL` rata kiri dalam 20 diikuti total keseluruhan rata kanan dalam 10.
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        total := 0
        for {
            var name string
            var price, qty int
            if _, err := fmt.Scan(&name, &price, &qty); err != nil {
                break
            }
            @TODO@
        }
        fmt.Println(total)
    }
    '''),
    G('''
    package main

    import (
        "fmt"
        "strings"
    )

    func main() {
        total := 0
        for {
            var name string
            var price, qty int
            if _, err := fmt.Scan(&name, &price, &qty); err != nil {
                break
            }
            sum := price * qty
            total += sum
            fmt.Printf("%-10s%-10s%10d\\n", name, fmt.Sprintf("%d x %d", qty, price), sum)
        }
        fmt.Println(strings.Repeat("-", 30))
        fmt.Printf("%-20s%10d\\n", "TOTAL", total)
    }
    '''),
    [('tea 5000 2\ncake 18000 1\n', 'tea       2 x 5000       10000\ncake      1 x 18000      18000\n------------------------------\nTOTAL                    28000\n'),
     ('rice 12000 3\n', 'rice      3 x 12000      36000\n------------------------------\nTOTAL                    36000\n'),
     ('a 1 1\nb 2 2\nc 3 3\n', 'a         1 x 1              1\nb         2 x 2              4\nc         3 x 3              9\n------------------------------\nTOTAL                       14\n')],
    ('''
    **Theory.** Width and alignment live in the verb: `%-10s` pads on the right, `%10d` on the left. `fmt.Sprintf` builds the middle column as one string so it can be padded as a unit.

    **Practice.** `fmt.Scan` reads three values per item and returns an error at the end of input, which ends the loop. Keep the running `total` outside the loop.
    ''', '''
    **Teori.** Lebar dan perataan ada di dalam verb: `%-10s` mengisi di kanan, `%10d` di kiri. `fmt.Sprintf` membangun kolom tengah sebagai satu string agar bisa diisi sebagai satu kesatuan.

    **Praktik.** `fmt.Scan` membaca tiga nilai per item dan mengembalikan error di akhir input, yang mengakhiri loop. Simpan `total` berjalan di luar loop.
    ''')),
  T(('Statistics', 'Statistik'),
    ('''
    Read whole numbers separated by spaces or newlines. Print `count <n>`, `min <a>`, `max <b>` and `mean <m>` with the mean to 2 decimals. If there are no numbers print only `no data`.
    ''', '''
    Baca bilangan bulat yang dipisah spasi atau baris baru. Cetak `count <n>`, `min <a>`, `max <b>`, dan `mean <m>` dengan rata-rata 2 desimal. Jika tidak ada angka, cetak hanya `no data`.
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        var nums []int
        for {
            var n int
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            nums = append(nums, n)
        }
        @TODO@
        fmt.Println(len(nums))
    }
    '''),
    G('''
    package main

    import (
        "fmt"
        "slices"
    )

    func main() {
        var nums []int
        for {
            var n int
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            nums = append(nums, n)
        }
        if len(nums) == 0 {
            fmt.Println("no data")
            return
        }
        sum := 0
        for _, n := range nums {
            sum += n
        }
        fmt.Println("count", len(nums))
        fmt.Println("min", slices.Min(nums))
        fmt.Println("max", slices.Max(nums))
        fmt.Printf("mean %.2f\\n", float64(sum)/float64(len(nums)))
    }
    '''),
    [('4 8 15\n16 23 42\n', 'count 6\nmin 4\nmax 42\nmean 18.00\n'), ('7\n', 'count 1\nmin 7\nmax 7\nmean 7.00\n'), ('', 'no data\n')],
    ('''
    **Theory.** `fmt.Scan` treats spaces and newlines alike, so it reads numbers regardless of how they are laid out. `slices.Min` and `slices.Max` panic on an empty slice, so check the length first.

    **Practice.** Return early for the empty case. Convert both operands to `float64` before dividing, or the mean loses its fraction.
    ''', '''
    **Teori.** `fmt.Scan` memperlakukan spasi dan baris baru sama, sehingga ia membaca angka bagaimanapun tata letaknya. `slices.Min` dan `slices.Max` panic pada slice kosong, jadi periksa panjangnya lebih dulu.

    **Praktik.** Kembali lebih awal untuk kasus kosong. Konversi kedua operan ke `float64` sebelum membagi, kalau tidak rata-ratanya kehilangan pecahan.
    ''')),
])

exam(L, 'conditionals', [
  Q(('Do Go switch cases need `break`?', 'Apakah case switch di Go butuh `break`?'),
    [('Yes', 'Ya'), ('No, each case ends by itself', 'Tidak, setiap case berakhir dengan sendirinya'), ('Only the last one', 'Hanya yang terakhir')], 1,
    ('Use `fallthrough` to continue on purpose.', 'Pakai `fallthrough` untuk sengaja melanjutkan.')),
  Q(('What is `switch { case x < 0: … }`?', 'Apa itu `switch { case x < 0: … }`?'),
    [('A syntax error', 'Error sintaks'), ('A switch on `true`: the first true case runs', 'Switch atas `true`: case pertama yang benar dijalankan'), ('A loop', 'Sebuah loop')], 1,
    ('Good for ranges.', 'Bagus untuk rentang.')),
  Q(('Where is `err` visible in `if n, err := f(); err != nil { … }`?', 'Di mana `err` terlihat pada `if n, err := f(); err != nil { … }`?'),
    [('Only in the if/else chain', 'Hanya di rangkaian if/else'), ('In the whole function', 'Di seluruh fungsi'), ('Nowhere', 'Tidak di mana pun')], 0,
    ('Short statements limit scope.', 'Pernyataan pendek membatasi cakupan.')),
], [
  T(('Ticket price', 'Harga tiket'),
    ('''
    Each line is `age day` with day `weekday` or `weekend`. Under 3 is free (`0`), 3 to 12 costs 20000, 60 and over 25000, otherwise 40000; weekends add 10000 to any non-free ticket. Print the price, or `invalid` if the age is negative or over 130 or the day is unknown.
    ''', '''
    Setiap baris berisi `umur hari` dengan hari `weekday` atau `weekend`. Di bawah 3 gratis (`0`), 3 sampai 12 harganya 20000, 60 ke atas 25000, selain itu 40000; akhir pekan menambah 10000 untuk tiket yang tidak gratis. Cetak harganya, atau `invalid` jika umurnya negatif atau di atas 130 atau harinya tidak dikenal.
    '''),
    G('''
    package main

    import "fmt"

    func price(age int, day string) (int, bool) {
        @TODO@
        return 0, false
    }

    func main() {
        for {
            var age int
            var day string
            if _, err := fmt.Scan(&age, &day); err != nil {
                break
            }
            if p, ok := price(age, day); ok {
                fmt.Println(p)
            } else {
                fmt.Println("invalid")
            }
        }
    }
    '''),
    G('''
    package main

    import "fmt"

    func price(age int, day string) (int, bool) {
        if age < 0 || age > 130 || (day != "weekday" && day != "weekend") {
            return 0, false
        }
        var base int
        switch {
        case age < 3:
            return 0, true
        case age <= 12:
            base = 20000
        case age >= 60:
            base = 25000
        default:
            base = 40000
        }
        if day == "weekend" {
            base += 10000
        }
        return base, true
    }

    func main() {
        for {
            var age int
            var day string
            if _, err := fmt.Scan(&age, &day); err != nil {
                break
            }
            if p, ok := price(age, day); ok {
                fmt.Println(p)
            } else {
                fmt.Println("invalid")
            }
        }
    }
    '''),
    [('2 weekend\n', '0\n'), ('12 weekday\n13 weekend\n60 weekday\n', '20000\n50000\n25000\n'), ('30 holiday\n-1 weekday\n131 weekend\n', 'invalid\ninvalid\ninvalid\n')],
    ('''
    **Theory.** A `switch` with no value checks its cases top to bottom and runs the first true one, which makes range checks read like a table. Returning `(int, bool)` is the "comma-ok" way to signal an invalid input.

    **Practice.** Validate first and return early, then pick the base price, then apply the weekend surcharge in one place. Free tickets return before the surcharge.
    ''', '''
    **Teori.** `switch` tanpa nilai memeriksa case dari atas ke bawah dan menjalankan yang pertama benar, sehingga pemeriksaan rentang terbaca seperti tabel. Mengembalikan `(int, bool)` adalah cara "comma-ok" untuk menandai input yang tidak sah.

    **Praktik.** Validasi lebih dulu dan kembali lebih awal, lalu pilih harga dasar, lalu terapkan biaya akhir pekan di satu tempat. Tiket gratis kembali sebelum biaya tambahan.
    ''')),
  T(('Grade report', 'Laporan nilai'),
    ('''
    Each line is `name score`. Print `name: grade` with A for 85 and up, B for 70 and up, C for 55 and up, D below. If the score is not a whole number from 0 to 100, print `name: invalid score`. Use `strconv.Atoi` and a `switch`.
    ''', '''
    Setiap baris berisi `nama skor`. Cetak `nama: nilai` dengan A untuk 85 ke atas, B untuk 70 ke atas, C untuk 55 ke atas, D di bawahnya. Jika skornya bukan bilangan bulat 0 sampai 100, cetak `nama: invalid score`. Pakai `strconv.Atoi` dan `switch`.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
    )

    func grade(scoreText string) string {
        @TODO@
        return "invalid score"
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            name, score, _ := strings.Cut(sc.Text(), " ")
            fmt.Printf("%s: %s\\n", name, grade(score))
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
        "strings"
    )

    func grade(scoreText string) string {
        n, err := strconv.Atoi(scoreText)
        switch {
        case err != nil || n < 0 || n > 100:
            return "invalid score"
        case n >= 85:
            return "A"
        case n >= 70:
            return "B"
        case n >= 55:
            return "C"
        default:
            return "D"
        }
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            name, score, _ := strings.Cut(sc.Text(), " ")
            fmt.Printf("%s: %s\\n", name, grade(score))
        }
    }
    '''),
    [('Ana 92\n', 'Ana: A\n'), ('Budi 70\nCici 54\nDedi 55\n', 'Budi: B\nCici: D\nDedi: C\n'), ('Eka 101\nFajar x\n', 'Eka: invalid score\nFajar: invalid score\n')],
    ('''
    **Theory.** Cases are checked in order, so put the error case first; later cases can then assume `n` is valid. Boundaries use `>=`, which makes 85, 70 and 55 belong to the higher grade.

    **Practice.** `strings.Cut` splits the line at the first space. Combining the parse error and the range check in one case keeps all invalid input on one path.
    ''', '''
    **Teori.** Case diperiksa berurutan, jadi taruh kasus error lebih dulu; case berikutnya lalu bisa menganggap `n` sah. Batasnya memakai `>=`, sehingga 85, 70, dan 55 masuk ke nilai yang lebih tinggi.

    **Praktik.** `strings.Cut` memecah baris di spasi pertama. Menggabungkan error penguraian dan pemeriksaan rentang dalam satu case menjaga semua input yang tidak sah di satu jalur.
    ''')),
])

exam(L, 'loops', [
  Q(('Which is Go’s infinite loop?', 'Mana loop tanpa akhir di Go?'),
    [('`while true {}`', '`while true {}`'), ('`for {}`', '`for {}`'), ('`loop {}`', '`loop {}`')], 1,
    ('Leave it with break or return.', 'Keluar dengan break atau return.')),
  Q(('What does `break outer` do inside a nested loop?', 'Apa yang dilakukan `break outer` di dalam loop bersarang?'),
    [('Leaves the loop labelled `outer`', 'Keluar dari loop berlabel `outer`'), ('Leaves the program', 'Keluar dari program'), ('Nothing', 'Tidak ada')], 0,
    ('Labels name loops for break and continue.', 'Label menamai loop untuk break dan continue.')),
  Q(('Why sort map keys before printing in a loop?', 'Mengapa mengurutkan kunci map sebelum mencetak dalam loop?'),
    [('Maps are slow', 'Map lambat'), ('Range order over a map is unspecified', 'Urutan range atas map tidak ditentukan'), ('fmt requires it', 'fmt mewajibkannya')], 1,
    ('Sorting makes output stable.', 'Mengurutkan membuat output stabil.')),
], [
  T(('FizzBuzz range', 'FizzBuzz dalam rentang'),
    ('''
    The input holds `from to`. For each number from `from` up to `to` (inclusive), print `FizzBuzz` if divisible by 15, `Fizz` by 3, `Buzz` by 5, otherwise the number. Print nothing if `from > to`.
    ''', '''
    Input berisi `dari sampai`. Untuk setiap angka dari `dari` naik sampai `sampai` (inklusif), cetak `FizzBuzz` jika habis dibagi 15, `Fizz` jika habis dibagi 3, `Buzz` jika habis dibagi 5, selain itu angkanya. Jangan cetak apa pun jika `dari > sampai`.
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        var from, to int
        fmt.Scan(&from, &to)
        @TODO@
        fmt.Println(from, to)
    }
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        var from, to int
        fmt.Scan(&from, &to)
        for n := from; n <= to; n++ {
            switch {
            case n%15 == 0:
                fmt.Println("FizzBuzz")
            case n%3 == 0:
                fmt.Println("Fizz")
            case n%5 == 0:
                fmt.Println("Buzz")
            default:
                fmt.Println(n)
            }
        }
    }
    '''),
    [('9 15\n', 'Fizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n'), ('1 2\n', '1\n2\n'), ('5 3\n', '')],
    ('''
    **Theory.** A three-part `for` whose condition is false at the start never runs its body, which handles `from > to` for free. A value-less `switch` checks the cases in order.

    **Practice.** Test 15 before 3 and 5. The starter prints the two numbers only so it compiles; replace that line with the loop.
    ''', '''
    **Teori.** `for` tiga bagian yang kondisinya salah sejak awal tidak pernah menjalankan isinya, sehingga `dari > sampai` tertangani dengan sendirinya. `switch` tanpa nilai memeriksa case berurutan.

    **Praktik.** Uji 15 sebelum 3 dan 5. Kode awal mencetak kedua angka hanya agar terkompilasi; ganti baris itu dengan loop-nya.
    ''')),
  T(('First repeated word', 'Kata pertama yang berulang'),
    ('''
    Read words (case-insensitive) from all lines. Print the first word that appears a second time, in lower case, with the 1-based position of that second appearance: `<word> at <pos>`. If no word repeats, print `no repeats`.
    ''', '''
    Baca kata-kata (tanpa membedakan huruf besar kecil) dari semua baris. Cetak kata pertama yang muncul untuk kedua kalinya, dalam huruf kecil, beserta posisi (mulai 1) kemunculan kedua itu: `<kata> at <posisi>`. Jika tidak ada yang berulang, cetak `no repeats`.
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
        seen := map[string]bool{}
        answer := "no repeats"
        @TODO@
        _ = seen
        _ = sc
        fmt.Println(answer)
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

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Split(bufio.ScanWords)
        seen := map[string]bool{}
        answer := "no repeats"
        for pos := 1; sc.Scan(); pos++ {
            w := strings.ToLower(sc.Text())
            if seen[w] {
                answer = fmt.Sprintf("%s at %d", w, pos)
                break
            }
            seen[w] = true
        }
        fmt.Println(answer)
    }
    '''),
    [('the cat saw The dog\n', 'the at 4\n'), ('one two\nthree two one\n', 'two at 4\n'), ('all different words\n', 'no repeats\n')],
    ('''
    **Theory.** `sc.Split(bufio.ScanWords)` makes the scanner return one word at a time across lines. A `map[string]bool` answers "seen before?" and its zero value `false` covers new words.

    **Practice.** A `for` can combine a counter with the `Scan()` condition. `break` stops at the first repeat, so the rest of the input is never read.
    ''', '''
    **Teori.** `sc.Split(bufio.ScanWords)` membuat scanner mengembalikan satu kata setiap kali, lintas baris. `map[string]bool` menjawab "sudah pernah terlihat?" dan nilai nolnya `false` mencakup kata baru.

    **Praktik.** Sebuah `for` bisa menggabungkan penghitung dengan kondisi `Scan()`. `break` berhenti di pengulangan pertama, sehingga sisa input tidak pernah dibaca.
    ''')),
])

exam(L, 'functions', [
  Q(('What does `func f() (int, error)` return?', 'Apa yang dikembalikan `func f() (int, error)`?'),
    [('A tuple object', 'Objek tuple'), ('Two values', 'Dua nilai'), ('An int or an error', 'Sebuah int atau sebuah error')], 1,
    ('Callers receive both: `n, err := f()`.', 'Pemanggil menerima keduanya: `n, err := f()`.')),
  Q(('In what order do three deferred calls run?', 'Dalam urutan apa tiga pemanggilan yang di-defer berjalan?'),
    [('First to last', 'Pertama ke terakhir'), ('Last to first', 'Terakhir ke pertama'), ('Random', 'Acak')], 1,
    ('Defers form a stack.', 'Defer membentuk stack.')),
  Q(('How do you pass slice `xs` to `func sum(nums ...int)`?', 'Bagaimana mengoper slice `xs` ke `func sum(nums ...int)`?'),
    [('`sum(xs...)`', '`sum(xs...)`'), ('`sum(xs)`', '`sum(xs)`'), ('`sum(&xs)`', '`sum(&xs)`')], 0,
    ('`...` spreads the slice.', '`...` menyebarkan slice.')),
], [
  T(('Min, max and mean', 'Min, maks, dan rata-rata'),
    ('''
    Write `stats(nums ...float64) (lo, hi, mean float64, ok bool)` returning `ok = false` for no numbers. Each input line holds numbers separated by spaces; print `min max mean` with 2 decimals each, or `empty` for an empty line.
    ''', '''
    Tulis `stats(nums ...float64) (lo, hi, mean float64, ok bool)` yang mengembalikan `ok = false` ketika tidak ada angka. Setiap baris input berisi angka yang dipisah spasi; cetak `min maks rata-rata` masing-masing dengan 2 desimal, atau `empty` untuk baris kosong.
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

    func stats(nums ...float64) (lo, hi, mean float64, ok bool) {
        @TODO@
        return
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            var nums []float64
            for _, f := range strings.Fields(sc.Text()) {
                n, _ := strconv.ParseFloat(f, 64)
                nums = append(nums, n)
            }
            if lo, hi, mean, ok := stats(nums...); ok {
                fmt.Printf("%.2f %.2f %.2f\\n", lo, hi, mean)
            } else {
                fmt.Println("empty")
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
        "strconv"
        "strings"
    )

    func stats(nums ...float64) (lo, hi, mean float64, ok bool) {
        if len(nums) == 0 {
            return
        }
        lo, hi = nums[0], nums[0]
        sum := 0.0
        for _, n := range nums {
            lo = min(lo, n)
            hi = max(hi, n)
            sum += n
        }
        return lo, hi, sum / float64(len(nums)), true
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            var nums []float64
            for _, f := range strings.Fields(sc.Text()) {
                n, _ := strconv.ParseFloat(f, 64)
                nums = append(nums, n)
            }
            if lo, hi, mean, ok := stats(nums...); ok {
                fmt.Printf("%.2f %.2f %.2f\\n", lo, hi, mean)
            } else {
                fmt.Println("empty")
            }
        }
    }
    '''),
    [('3 9 6\n', '3.00 9.00 6.00\n'), ('2.5\n\n-1 1\n', '2.50 2.50 2.50\nempty\n-1.00 1.00 0.00\n'), ('10 20 30 40\n', '10.00 40.00 25.00\n')],
    ('''
    **Theory.** Named results start at their zero values, so a bare `return` in the empty case gives `0, 0, 0, false`. A variadic parameter receives a slice; `nums...` passes an existing slice to it.

    **Practice.** Seed `lo` and `hi` with the first element, then fold in the rest with the built-in `min` and `max`. The `ok` flag lets the caller tell "no data" from real zeros.
    ''', '''
    **Teori.** Hasil bernama dimulai dari nilai nolnya, jadi `return` tanpa nilai di kasus kosong menghasilkan `0, 0, 0, false`. Parameter variadic menerima slice; `nums...` mengoper slice yang sudah ada kepadanya.

    **Praktik.** Isi awal `lo` dan `hi` dengan elemen pertama, lalu gabungkan sisanya dengan `min` dan `max` bawaan. Flag `ok` membuat pemanggil bisa membedakan "tidak ada data" dari nol yang sungguhan.
    ''')),
  T(('Account closure', 'Rekening dengan closure'),
    ('''
    Write `makeAccount(start int) (deposit func(int), withdraw func(int) bool, balance func() int)`. `withdraw` returns `false` and changes nothing when the balance is too small. Input: the starting balance, then lines `d <n>` or `w <n>`. After each command print the balance, or `refused`.
    ''', '''
    Tulis `makeAccount(start int) (deposit func(int), withdraw func(int) bool, balance func() int)`. `withdraw` mengembalikan `false` dan tidak mengubah apa pun ketika saldonya kurang. Input: saldo awal, lalu baris `d <n>` atau `w <n>`. Setelah setiap perintah cetak saldonya, atau `refused`.
    '''),
    G('''
    package main

    import "fmt"

    func makeAccount(start int) (func(int), func(int) bool, func() int) {
        @TODO@
        return func(int) {}, func(int) bool { return false }, func() int { return start }
    }

    func main() {
        var start int
        fmt.Scan(&start)
        deposit, withdraw, balance := makeAccount(start)
        for {
            var cmd string
            var n int
            if _, err := fmt.Scan(&cmd, &n); err != nil {
                break
            }
            if cmd == "d" {
                deposit(n)
            } else if !withdraw(n) {
                fmt.Println("refused")
                continue
            }
            fmt.Println(balance())
        }
    }
    '''),
    G('''
    package main

    import "fmt"

    func makeAccount(start int) (func(int), func(int) bool, func() int) {
        bal := start
        deposit := func(n int) { bal += n }
        withdraw := func(n int) bool {
            if n > bal {
                return false
            }
            bal -= n
            return true
        }
        balance := func() int { return bal }
        return deposit, withdraw, balance
    }

    func main() {
        var start int
        fmt.Scan(&start)
        deposit, withdraw, balance := makeAccount(start)
        for {
            var cmd string
            var n int
            if _, err := fmt.Scan(&cmd, &n); err != nil {
                break
            }
            if cmd == "d" {
                deposit(n)
            } else if !withdraw(n) {
                fmt.Println("refused")
                continue
            }
            fmt.Println(balance())
        }
    }
    '''),
    [('100\nd 50\nw 30\n', '150\n120\n'), ('0\nw 1\nd 5\nw 5\n', 'refused\n5\n0\n'), ('10\nw 10\nw 1\n', '0\nrefused\n')],
    ('''
    **Theory.** The three closures share one variable `bal`, which lives on after `makeAccount` returns; nothing else can reach it. Functions are values, so they can be returned like any other result.

    **Practice.** Check before changing state, so a refused withdrawal leaves `bal` untouched. Returning several functions is uncommon in real Go (a struct with methods is more usual), but it shows closures clearly.
    ''', '''
    **Teori.** Ketiga closure berbagi satu variabel `bal`, yang tetap hidup setelah `makeAccount` kembali; tidak ada yang lain yang bisa menjangkaunya. Fungsi adalah nilai, sehingga bisa dikembalikan seperti hasil lainnya.

    **Praktik.** Periksa sebelum mengubah keadaan, agar penarikan yang ditolak tidak mengubah `bal`. Mengembalikan beberapa fungsi jarang di Go sungguhan (struct dengan method lebih umum), tetapi ini menunjukkan closure dengan jelas.
    ''')),
])
