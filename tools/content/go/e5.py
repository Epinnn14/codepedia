import sys; sys.path.insert(0, 'tools/content')
from gen import *
from goutil import G
L = 'go'

exam(L, 'memory', [
  Q(('A function takes `c Counter` (a struct) and increments `c.N`. What does the caller see?', 'Sebuah fungsi menerima `c Counter` (struct) dan menaikkan `c.N`. Apa yang dilihat pemanggil?'),
    [('The new value', 'Nilai baru'), ('No change: the function got a copy', 'Tidak berubah: fungsinya menerima salinan'), ('A compile error', 'Error kompilasi')], 1,
    ('Pass `*Counter` to change the original.', 'Oper `*Counter` untuk mengubah aslinya.')),
  Q(('Which types share their data when copied?', 'Tipe mana yang berbagi datanya ketika disalin?'),
    [('Arrays and structs', 'Array dan struct'), ('Slices and maps', 'Slice dan map'), ('Ints and strings', 'Int dan string')], 1,
    ('They are small headers pointing at shared storage.', 'Keduanya header kecil yang menunjuk penyimpanan bersama.')),
  Q(('What does `s[0:2:2]` change compared to `s[0:2]`?', 'Apa bedanya `s[0:2:2]` dibanding `s[0:2]`?'),
    [('The capacity is 2, so append must copy', 'Kapasitasnya 2, jadi append harus menyalin'), ('The length is 4', 'Panjangnya 4'), ('Nothing', 'Tidak ada')], 0,
    ('It prevents appends from overwriting the shared array.', 'Ini mencegah append menimpa array bersama.')),
], [
  T(('Pointers to update', 'Pointer untuk memperbarui'),
    ('''
    Define `type Item struct { Name string; Qty int }`. Write `restock(items []*Item, name string, n int) bool` that adds `n` to the item with that name through its pointer and reports whether it was found. Input: the first line is `name=qty` pairs, then `name n` lines. Print `ok` or `missing name` per line, then every item as `name qty` in input order.
    ''', '''
    Definisikan `type Item struct { Name string; Qty int }`. Tulis `restock(items []*Item, name string, n int) bool` yang menambahkan `n` ke item dengan nama itu lewat pointernya dan melaporkan apakah item ditemukan. Input: baris pertama berisi pasangan `nama=jumlah`, lalu baris `nama n`. Cetak `ok` atau `missing nama` per baris, lalu setiap item sebagai `nama jumlah` sesuai urutan input.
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

    type Item struct {
        Name string
        Qty  int
    }

    func restock(items []*Item, name string, n int) bool {
        @TODO@
        return false
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        var items []*Item
        for _, pair := range strings.Fields(sc.Text()) {
            name, q, _ := strings.Cut(pair, "=")
            qty, _ := strconv.Atoi(q)
            items = append(items, &Item{name, qty})
        }
        for sc.Scan() {
            name, nText, _ := strings.Cut(sc.Text(), " ")
            n, _ := strconv.Atoi(nText)
            if restock(items, name, n) {
                fmt.Println("ok")
            } else {
                fmt.Println("missing", name)
            }
        }
        for _, it := range items {
            fmt.Println(it.Name, it.Qty)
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

    type Item struct {
        Name string
        Qty  int
    }

    func restock(items []*Item, name string, n int) bool {
        for _, it := range items {
            if it.Name == name {
                it.Qty += n
                return true
            }
        }
        return false
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        var items []*Item
        for _, pair := range strings.Fields(sc.Text()) {
            name, q, _ := strings.Cut(pair, "=")
            qty, _ := strconv.Atoi(q)
            items = append(items, &Item{name, qty})
        }
        for sc.Scan() {
            name, nText, _ := strings.Cut(sc.Text(), " ")
            n, _ := strconv.Atoi(nText)
            if restock(items, name, n) {
                fmt.Println("ok")
            } else {
                fmt.Println("missing", name)
            }
        }
        for _, it := range items {
            fmt.Println(it.Name, it.Qty)
        }
    }
    '''),
    [('tea=5 rice=2\ntea 3\n', 'ok\ntea 8\nrice 2\n'), ('a=1\nb 1\na 1\na 1\n', 'missing b\nok\nok\na 3\n'), ('x=0\n', 'x 0\n')],
    ('''
    **Theory.** The slice holds pointers, so the loop variable `it` is a copy of a pointer that still points at the shared `Item`; `it.Qty += n` updates the real item. With `[]Item`, the loop variable would be a copy of the struct and the change would be lost.

    **Practice.** Return as soon as the item is found. `&Item{…}` creates an item and takes its address in one step; Go keeps it alive as long as the pointer exists.
    ''', '''
    **Teori.** Slice-nya berisi pointer, jadi variabel loop `it` adalah salinan pointer yang tetap menunjuk ke `Item` bersama; `it.Qty += n` memperbarui item yang asli. Dengan `[]Item`, variabel loop akan menjadi salinan struct dan perubahannya hilang.

    **Praktik.** Kembali begitu item ditemukan. `&Item{…}` membuat item dan mengambil alamatnya dalam satu langkah; Go menjaganya tetap hidup selama pointernya ada.
    ''')),
  T(('Safe sub-slices', 'Sub-slice yang aman'),
    ('''
    The input holds numbers. Split them into `left` (first half, rounded down) and `right` (the rest) so that appending to `left` can never overwrite `right`. Append `-1` to `left` and `-2` to `right`, then print `left`, `right`, and the original numbers with `fmt.Println`.
    ''', '''
    Input berisi angka-angka. Pecah menjadi `left` (separuh pertama, dibulatkan ke bawah) dan `right` (sisanya) sehingga menambah ke `left` tidak pernah menimpa `right`. Tambahkan `-1` ke `left` dan `-2` ke `right`, lalu cetak `left`, `right`, dan angka-angka aslinya dengan `fmt.Println`.
    '''),
    G('''
    package main

    import "fmt"

    func split(nums []int) (left, right []int) {
        @TODO@
        half := len(nums) / 2
        return nums[:half], nums[half:]
    }

    func main() {
        var nums []int
        for {
            var n int
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            nums = append(nums, n)
        }
        orig := append([]int(nil), nums...)
        left, right := split(nums)
        left = append(left, -1)
        right = append(right, -2)
        fmt.Println(left)
        fmt.Println(right)
        fmt.Println(orig)
    }
    '''),
    G('''
    package main

    import "fmt"

    func split(nums []int) (left, right []int) {
        half := len(nums) / 2
        return nums[:half:half], nums[half:]
    }

    func main() {
        var nums []int
        for {
            var n int
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            nums = append(nums, n)
        }
        orig := append([]int(nil), nums...)
        left, right := split(nums)
        left = append(left, -1)
        right = append(right, -2)
        fmt.Println(left)
        fmt.Println(right)
        fmt.Println(orig)
    }
    '''),
    [('1 2 3 4\n', '[1 2 -1]\n[3 4 -2]\n[1 2 3 4]\n'), ('5 6 7\n', '[5 -1]\n[6 7 -2]\n[5 6 7]\n'), ('9\n', '[-1]\n[9 -2]\n[9]\n')],
    ('''
    **Theory.** `nums[:half]` has spare capacity reaching into `right`'s elements, so `append(left, -1)` would overwrite `right[0]`. The full slice expression `nums[:half:half]` caps the capacity, forcing `append` to allocate a new array.

    **Practice.** The starter shows the bug: run it and see `right` change. One extra index fixes it; `slices.Clone` would also work but always copies.
    ''', '''
    **Teori.** `nums[:half]` punya kapasitas sisa yang menjangkau elemen-elemen `right`, sehingga `append(left, -1)` akan menimpa `right[0]`. Full slice expression `nums[:half:half]` membatasi kapasitasnya, memaksa `append` mengalokasikan array baru.

    **Praktik.** Kode awal memperlihatkan bug-nya: jalankan dan lihat `right` berubah. Satu indeks tambahan memperbaikinya; `slices.Clone` juga bisa, tetapi selalu menyalin.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What does an unbuffered channel send do?', 'Apa yang dilakukan pengiriman pada channel tanpa buffer?'),
    [('Returns immediately', 'Langsung kembali'), ('Blocks until a receiver takes the value', 'Memblokir sampai penerima mengambil nilainya'), ('Drops the value', 'Membuang nilainya')], 1,
    ('It synchronises the two goroutines.', 'Ia menyinkronkan kedua goroutine.')),
  Q(('Who should close a channel?', 'Siapa yang sebaiknya menutup channel?'),
    [('The sender, when no more values will come', 'Pengirim, ketika tidak ada nilai lagi yang akan datang'), ('Every receiver', 'Setiap penerima'), ('Nobody, ever', 'Tidak ada, tidak pernah')], 0,
    ('Sending on a closed channel panics.', 'Mengirim ke channel yang sudah ditutup menyebabkan panic.')),
  Q(('What does `wg.Wait()` do?', 'Apa yang dilakukan `wg.Wait()`?'),
    [('Sleeps one second', 'Tidur satu detik'), ('Blocks until all goroutines in the group are done', 'Memblokir sampai semua goroutine di kelompok selesai'), ('Starts goroutines', 'Memulai goroutine')], 1,
    ('Pair it with Add/Done or wg.Go.', 'Pasangkan dengan Add/Done atau wg.Go.')),
], [
  T(('Concurrent fetches', 'Pengambilan konkuren'),
    ('''
    Each line is `name delayMs` (all delays different). Start one goroutine per job that sleeps its delay and sends the name on a shared channel; print `done <name>` in the order they finish. Then print `all <n> done`. Use `sync.WaitGroup` to close the channel when every job has sent.
    ''', '''
    Setiap baris berisi `nama jedaMs` (semua jeda berbeda). Jalankan satu goroutine per pekerjaan yang tidur selama jedanya lalu mengirim namanya ke channel bersama; cetak `done <nama>` sesuai urutan selesainya. Lalu cetak `all <n> done`. Pakai `sync.WaitGroup` untuk menutup channel setelah setiap pekerjaan mengirim.
    '''),
    G('''
    package main

    import (
        "fmt"
        "time"
    )

    type Job struct {
        Name  string
        Delay time.Duration
    }

    func main() {
        var jobs []Job
        for {
            var j Job
            var ms int
            if _, err := fmt.Scan(&j.Name, &ms); err != nil {
                break
            }
            j.Delay = time.Duration(ms) * time.Millisecond
            jobs = append(jobs, j)
        }
        @TODO@
        fmt.Printf("all %d done\\n", len(jobs))
    }
    '''),
    G('''
    package main

    import (
        "fmt"
        "sync"
        "time"
    )

    type Job struct {
        Name  string
        Delay time.Duration
    }

    func main() {
        var jobs []Job
        for {
            var j Job
            var ms int
            if _, err := fmt.Scan(&j.Name, &ms); err != nil {
                break
            }
            j.Delay = time.Duration(ms) * time.Millisecond
            jobs = append(jobs, j)
        }
        done := make(chan string)
        var wg sync.WaitGroup
        for _, j := range jobs {
            wg.Go(func() {
                time.Sleep(j.Delay)
                done <- j.Name
            })
        }
        go func() {
            wg.Wait()
            close(done)
        }()
        for name := range done {
            fmt.Println("done", name)
        }
        fmt.Printf("all %d done\\n", len(jobs))
    }
    '''),
    [('slow 90\nfast 10\nmid 50\n', 'done fast\ndone mid\ndone slow\nall 3 done\n'), ('a 40\nb 20\n', 'done b\ndone a\nall 2 done\n'), ('only 5\n', 'done only\nall 1 done\n')],
    ('''
    **Theory.** Each goroutine runs independently and sends when its sleep ends, so the channel delivers names in finishing order. `range` over the channel needs the channel closed, and only the side that knows every sender is done (after `wg.Wait()`) may close it.

    **Practice.** Close in a separate goroutine so `main` can keep receiving; closing after `wg.Wait()` in `main` would deadlock, because the senders block until someone receives.
    ''', '''
    **Teori.** Setiap goroutine berjalan sendiri-sendiri dan mengirim ketika tidurnya selesai, sehingga channel mengantar nama sesuai urutan selesai. `range` atas channel butuh channel yang ditutup, dan hanya pihak yang tahu setiap pengirim sudah selesai (setelah `wg.Wait()`) yang boleh menutupnya.

    **Praktik.** Tutup di goroutine terpisah agar `main` tetap bisa menerima; menutup setelah `wg.Wait()` di `main` akan deadlock, karena pengirim memblokir sampai ada yang menerima.
    ''')),
  T(('Worker pool', 'Kumpulan worker'),
    ('''
    The first line is the number of workers `k`; each following line is a number. Start `k` workers reading numbers from a jobs channel and sending `n*n` on a results channel. Sum all results with a `sync.Mutex`-free design (only `main` adds) and print `sum <total>` and `count <n>`.
    ''', '''
    Baris pertama adalah jumlah worker `k`; setiap baris berikutnya berisi angka. Jalankan `k` worker yang membaca angka dari channel jobs dan mengirim `n*n` ke channel results. Jumlahkan semua hasil tanpa `sync.Mutex` (hanya `main` yang menjumlahkan) lalu cetak `sum <total>` dan `count <n>`.
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        var k int
        fmt.Scan(&k)
        var nums []int
        for {
            var n int
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            nums = append(nums, n)
        }
        @TODO@
        fmt.Println("sum", 0)
        fmt.Println("count", len(nums), k)
    }
    '''),
    G('''
    package main

    import (
        "fmt"
        "sync"
    )

    func main() {
        var k int
        fmt.Scan(&k)
        var nums []int
        for {
            var n int
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            nums = append(nums, n)
        }
        jobs := make(chan int)
        results := make(chan int)
        var wg sync.WaitGroup
        for range k {
            wg.Go(func() {
                for n := range jobs {
                    results <- n * n
                }
            })
        }
        go func() {
            for _, n := range nums {
                jobs <- n
            }
            close(jobs)
        }()
        go func() {
            wg.Wait()
            close(results)
        }()
        sum, count := 0, 0
        for r := range results {
            sum += r
            count++
        }
        fmt.Println("sum", sum)
        fmt.Println("count", count)
    }
    '''),
    [('3\n1\n2\n3\n', 'sum 14\ncount 3\n'), ('1\n10\n', 'sum 100\ncount 1\n'), ('4\n', 'sum 0\ncount 0\n')],
    ('''
    **Theory.** A fixed number of workers reading one jobs channel caps how much runs at once. The sum stays correct without a mutex because only `main` touches it: values are handed over through the channel instead of shared.

    **Practice.** Three closings in order: the feeder closes `jobs` when it has sent everything, workers end their `range`, and a helper closes `results` after `wg.Wait()`, which ends `main`'s loop.
    ''', '''
    **Teori.** Sejumlah worker tetap yang membaca satu channel jobs membatasi berapa banyak yang berjalan sekaligus. Jumlahnya tetap benar tanpa mutex karena hanya `main` yang menyentuhnya: nilai diserahkan lewat channel, bukan dipakai bersama.

    **Praktik.** Tiga penutupan berurutan: pengumpan menutup `jobs` setelah mengirim semuanya, worker mengakhiri `range`-nya, dan sebuah helper menutup `results` setelah `wg.Wait()`, yang mengakhiri loop di `main`.
    ''')),
])

exam(L, 'testing', [
  Q(('What is the signature of a Go test?', 'Apa signature sebuah tes Go?'),
    [('`func TestX(t *testing.T)`', '`func TestX(t *testing.T)`'), ('`func test_x()`', '`func test_x()`'), ('`@Test func X()`', '`@Test func X()`')], 0,
    ('It lives in a `_test.go` file.', 'Ia berada di file `_test.go`.')),
  Q(('What does a table-driven test look like?', 'Seperti apa tes berbasis tabel?'),
    [('One test function per case', 'Satu fungsi tes per kasus'), ('A slice of cases looped over with `t.Run`', 'Slice berisi kasus yang diulang dengan `t.Run`'), ('A CSV file', 'File CSV')], 1,
    ('Adding a case is adding a line.', 'Menambah kasus berarti menambah satu baris.')),
  Q(('Which command finds suspicious code such as wrong Printf verbs?', 'Perintah mana yang menemukan kode mencurigakan seperti verb Printf yang salah?'),
    [('`go vet`', '`go vet`'), ('`go fmt`', '`go fmt`'), ('`go mod tidy`', '`go mod tidy`')], 0,
    ('`go test` also runs a subset of vet checks.', '`go test` juga menjalankan sebagian pemeriksaan vet.')),
], [
  T(('Make the tests pass', 'Buat tesnya lolos'),
    ('''
    The starter has a table of cases and a buggy `Slugify`. A slug is lower case, with each run of characters other than `a`–`z` and `0`–`9` replaced by one `-`, and no `-` at either end. Fix `Slugify`; the program prints the test summary, then the slug of each input line.
    ''', '''
    Kode awal berisi tabel kasus dan `Slugify` yang punya bug. Slug berhuruf kecil, setiap rangkaian karakter selain `a`–`z` dan `0`–`9` diganti satu `-`, dan tidak ada `-` di kedua ujung. Perbaiki `Slugify`; program mencetak ringkasan tes, lalu slug dari setiap baris input.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
    )

    func Slugify(title string) string {
        @TODO@
        return strings.ReplaceAll(strings.ToLower(title), " ", "-")
    }

    func main() {
        cases := []struct{ in, want string }{
            {"Hello World", "hello-world"},
            {"  Go 1.26: what's new?  ", "go-1-26-what-s-new"},
            {"!!!", ""},
        }
        failed := 0
        for _, c := range cases {
            if got := Slugify(c.in); got != c.want {
                failed++
                fmt.Printf("FAIL %q: got %q\\n", c.in, got)
            }
        }
        if failed == 0 {
            fmt.Println("all tests pass")
        } else {
            fmt.Println(failed, "failed")
        }
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(Slugify(sc.Text()))
        }
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "regexp"
        "strings"
    )

    var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

    func Slugify(title string) string {
        return strings.Trim(nonAlnum.ReplaceAllString(strings.ToLower(title), "-"), "-")
    }

    func main() {
        cases := []struct{ in, want string }{
            {"Hello World", "hello-world"},
            {"  Go 1.26: what's new?  ", "go-1-26-what-s-new"},
            {"!!!", ""},
        }
        failed := 0
        for _, c := range cases {
            if got := Slugify(c.in); got != c.want {
                failed++
                fmt.Printf("FAIL %q: got %q\\n", c.in, got)
            }
        }
        if failed == 0 {
            fmt.Println("all tests pass")
        } else {
            fmt.Println(failed, "failed")
        }
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(Slugify(sc.Text()))
        }
    }
    '''),
    [('Learn Rust in 2026!\n', 'all tests pass\nlearn-rust-in-2026\n'), ('a--b\n', 'all tests pass\na-b\n'), ('Café au lait\n', 'all tests pass\ncaf-au-lait\n')],
    ('''
    **Theory.** A table of cases is the core of a Go test: each row is input and expected output, and the loop reports every failure. The edge cases (spaces at the ends, punctuation, nothing left) are where the naive version fails.

    **Practice.** Compile the regular expression once at package level with `regexp.MustCompile`. Replace runs of unwanted characters with `-`, then `strings.Trim(s, "-")` removes dashes at both ends.
    ''', '''
    **Teori.** Tabel kasus adalah inti tes Go: setiap baris adalah input dan output yang diharapkan, dan loop-nya melaporkan setiap kegagalan. Kasus tepian (spasi di ujung, tanda baca, tidak ada yang tersisa) adalah tempat versi naif gagal.

    **Praktik.** Kompilasi regular expression sekali di tingkat paket dengan `regexp.MustCompile`. Ganti rangkaian karakter yang tidak diinginkan dengan `-`, lalu `strings.Trim(s, "-")` membuang tanda strip di kedua ujung.
    ''')),
  T(('Testable time', 'Waktu yang bisa diuji'),
    ('''
    Write `IsOpen(t time.Time) bool` for a shop open Monday to Friday 08:00–17:00 and Saturday 09:00–13:00, closed Sunday; the closing minute is closed. Input lines are `YYYY-MM-DD HH:MM`; print `open` or `closed`.
    ''', '''
    Tulis `IsOpen(t time.Time) bool` untuk toko yang buka Senin sampai Jumat 08:00–17:00 dan Sabtu 09:00–13:00, tutup hari Minggu; tepat di menit tutup sudah dianggap tutup. Baris input berupa `YYYY-MM-DD HH:MM`; cetak `open` atau `closed`.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "time"
    )

    func IsOpen(t time.Time) bool {
        @TODO@
        return false
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            t, err := time.Parse("2006-01-02 15:04", sc.Text())
            if err != nil {
                fmt.Println("bad time")
                continue
            }
            if IsOpen(t) {
                fmt.Println("open")
            } else {
                fmt.Println("closed")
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
        "time"
    )

    func IsOpen(t time.Time) bool {
        minutes := t.Hour()*60 + t.Minute()
        switch t.Weekday() {
        case time.Sunday:
            return false
        case time.Saturday:
            return minutes >= 9*60 && minutes < 13*60
        default:
            return minutes >= 8*60 && minutes < 17*60
        }
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            t, err := time.Parse("2006-01-02 15:04", sc.Text())
            if err != nil {
                fmt.Println("bad time")
                continue
            }
            if IsOpen(t) {
                fmt.Println("open")
            } else {
                fmt.Println("closed")
            }
        }
    }
    '''),
    [('2026-08-17 08:00\n', 'open\n'), ('2026-08-21 16:59\n2026-08-21 17:00\n2026-08-22 12:30\n2026-08-22 13:00\n', 'open\nclosed\nopen\nclosed\n'), ('2026-08-23 10:00\n2026-08-19 07:59\n2026-08-22 08:30\n', 'closed\nclosed\nclosed\n')],
    ('''
    **Theory.** `IsOpen` takes the time as a parameter instead of calling `time.Now()`, so it is a pure function: tests can check Sunday or 16:59 at any moment and always get the same answer.

    **Practice.** Convert to minutes since midnight and use half-open ranges (`open <= t < close`). `time.Weekday` constants make the switch read like the opening-hours sign.
    ''', '''
    **Teori.** `IsOpen` menerima waktu sebagai parameter alih-alih memanggil `time.Now()`, sehingga ia fungsi murni: tes bisa memeriksa hari Minggu atau pukul 16:59 kapan saja dan selalu mendapat jawaban yang sama.

    **Praktik.** Ubah ke menit sejak tengah malam dan pakai rentang setengah terbuka (`buka <= t < tutup`). Konstanta `time.Weekday` membuat switch terbaca seperti papan jam buka.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which name follows Go style for an HTTP URL helper?', 'Nama mana yang mengikuti gaya Go untuk helper URL HTTP?'),
    [('`parseHttpUrl`', '`parseHttpUrl`'), ('`parseHTTPURL`', '`parseHTTPURL`'), ('`parse_http_url`', '`parse_http_url`')], 1,
    ('Acronyms keep one case.', 'Akronim memakai satu bentuk huruf.')),
  Q(('What does "accept interfaces, return structs" mean?', 'Apa arti "terima interface, kembalikan struct"?'),
    [('Parameters ask for the smallest behaviour needed; results are concrete types', 'Parameter meminta perilaku terkecil yang dibutuhkan; hasil berupa tipe konkret'), ('Never use structs', 'Jangan pernah memakai struct'), ('Return `any`', 'Kembalikan `any`')], 0,
    ('Callers stay flexible and get full types back.', 'Pemanggil tetap fleksibel dan mendapat tipe lengkap.')),
  Q(('Why is a usable zero value good design?', 'Mengapa nilai nol yang bisa langsung dipakai adalah desain yang baik?'),
    [('`var x T` works without a constructor', '`var x T` bisa dipakai tanpa konstruktor'), ('It is faster', 'Lebih cepat'), ('gofmt requires it', 'gofmt mewajibkannya')], 0,
    ('Like `sync.Mutex` and `bytes.Buffer`.', 'Seperti `sync.Mutex` dan `bytes.Buffer`.')),
], [
  T(('Parse orders', 'Mengurai pesanan'),
    ('''
    Write `parseOrder(line string) (Order, error)` for lines like `tea: 2`. Errors (wrapped with the line in `%q`): `parse "<line>": missing ':'`, `parse "<line>": <strconv error>` and `parse "<line>": quantity must be positive`. Handle errors first and return early. Print `%+v` of each order or `error: <err>`.
    ''', '''
    Tulis `parseOrder(line string) (Order, error)` untuk baris seperti `tea: 2`. Error (dibungkus dengan barisnya dalam `%q`): `parse "<baris>": missing ':'`, `parse "<baris>": <error strconv>`, dan `parse "<baris>": quantity must be positive`. Tangani error lebih dulu dan kembali lebih awal. Cetak `%+v` dari setiap pesanan atau `error: <err>`.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    type Order struct {
        Item string
        Qty  int
    }

    func parseOrder(line string) (Order, error) {
        @TODO@
        return Order{Item: line}, nil
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            o, err := parseOrder(sc.Text())
            if err != nil {
                fmt.Println("error:", err)
                continue
            }
            fmt.Printf("%+v\\n", o)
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

    type Order struct {
        Item string
        Qty  int
    }

    func parseOrder(line string) (Order, error) {
        item, qtyText, ok := strings.Cut(line, ":")
        if !ok {
            return Order{}, fmt.Errorf("parse %q: missing ':'", line)
        }
        qty, err := strconv.Atoi(strings.TrimSpace(qtyText))
        if err != nil {
            return Order{}, fmt.Errorf("parse %q: %w", line, err)
        }
        if qty <= 0 {
            return Order{}, fmt.Errorf("parse %q: quantity must be positive", line)
        }
        return Order{Item: strings.TrimSpace(item), Qty: qty}, nil
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            o, err := parseOrder(sc.Text())
            if err != nil {
                fmt.Println("error:", err)
                continue
            }
            fmt.Printf("%+v\\n", o)
        }
    }
    '''),
    [('tea: 2\n', '{Item:tea Qty:2}\n'), ('cake\nrice: x\n', 'error: parse "cake": missing \':\'\nerror: parse "rice: x": strconv.Atoi: parsing "x": invalid syntax\n'), ('milk: 0\n  coffee :3\n', 'error: parse "milk: 0": quantity must be positive\n{Item:coffee Qty:3}\n')],
    ('''
    **Theory.** Go code handles each failure right after the call that can fail and returns early, so the successful path reads straight down the left margin. Wrapping with `%w` adds context without hiding the cause.

    **Practice.** `strings.Cut` splits at the first `:` and reports whether it was present; `strings.TrimSpace` cleans both parts. Return the zero `Order{}` alongside every error.
    ''', '''
    **Teori.** Kode Go menangani setiap kegagalan tepat setelah pemanggilan yang bisa gagal dan kembali lebih awal, sehingga jalur sukses terbaca lurus di tepi kiri. Membungkus dengan `%w` menambah konteks tanpa menyembunyikan penyebabnya.

    **Praktik.** `strings.Cut` memecah di `:` pertama dan melaporkan apakah ada; `strings.TrimSpace` membersihkan kedua bagian. Kembalikan `Order{}` bernilai nol bersama setiap error.
    ''')),
  T(('Zero value that works', 'Nilai nol yang langsung bekerja'),
    ('''
    Implement `type Tally struct` whose zero value is ready to use (create the map on first `Add`), with `Add(word string)` and `Top(n int) []string` returning up to `n` words as `word:count`, most frequent first and A to Z on ties. Read words from the input and print `Top(3)` joined by spaces.
    ''', '''
    Implementasikan `type Tally struct` yang nilai nolnya siap dipakai (buat map-nya saat `Add` pertama), dengan `Add(word string)` dan `Top(n int) []string` yang mengembalikan paling banyak `n` kata sebagai `kata:jumlah`, dari yang paling sering dan A sampai Z jika seri. Baca kata dari input lalu cetak `Top(3)` digabung spasi.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
    )

    type Tally struct {
        @TODO@
    }

    func (t *Tally) Add(word string) {}

    func (t *Tally) Top(n int) []string { return nil }

    func main() {
        var t Tally
        sc := bufio.NewScanner(os.Stdin)
        sc.Split(bufio.ScanWords)
        for sc.Scan() {
            t.Add(sc.Text())
        }
        fmt.Println(strings.Join(t.Top(3), " "))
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

    type Tally struct {
        counts map[string]int
    }

    func (t *Tally) Add(word string) {
        if t.counts == nil {
            t.counts = map[string]int{}
        }
        t.counts[word]++
    }

    func (t *Tally) Top(n int) []string {
        words := slices.Collect(maps.Keys(t.counts))
        slices.SortFunc(words, func(a, b string) int {
            return cmp.Or(cmp.Compare(t.counts[b], t.counts[a]), cmp.Compare(a, b))
        })
        out := make([]string, 0, n)
        for _, w := range words[:min(n, len(words))] {
            out = append(out, fmt.Sprintf("%s:%d", w, t.counts[w]))
        }
        return out
    }

    func main() {
        var t Tally
        sc := bufio.NewScanner(os.Stdin)
        sc.Split(bufio.ScanWords)
        for sc.Scan() {
            t.Add(sc.Text())
        }
        fmt.Println(strings.Join(t.Top(3), " "))
    }
    '''),
    [('go is fun and go is fast\n', 'go:2 is:2 and:1\n'), ('b a\n', 'a:1 b:1\n'), ('', '\n')],
    ('''
    **Theory.** A type whose zero value works needs no constructor: `var t Tally` is ready. Reading from a nil map is allowed (it returns zero values), so only `Add`, which writes, must create the map.

    **Practice.** `maps.Keys` on a nil map yields nothing, so `Top` works on an empty tally too. Cap the slice with `min(n, len(words))` to avoid slicing past the end.
    ''', '''
    **Teori.** Tipe yang nilai nolnya bekerja tidak butuh konstruktor: `var t Tally` sudah siap. Membaca dari map nil diizinkan (ia mengembalikan nilai nol), jadi hanya `Add`, yang menulis, yang harus membuat map-nya.

    **Praktik.** `maps.Keys` pada map nil tidak menghasilkan apa pun, sehingga `Top` juga bekerja pada tally kosong. Batasi slice dengan `min(n, len(words))` agar tidak memotong melewati ujung.
    ''')),
])
