import sys; sys.path.insert(0, 'tools/content')
from gen import *
from goutil import G
L = 'go'

exam(L, 'errors', [
  Q(('What does `errors.Is(err, fs.ErrNotExist)` check?', 'Apa yang diperiksa `errors.Is(err, fs.ErrNotExist)`?'),
    [('Whether the message contains "not exist"', 'Apakah pesannya mengandung "not exist"'), ('Whether err is or wraps that sentinel error', 'Apakah err adalah atau membungkus error sentinel itu'), ('Whether err is nil', 'Apakah err bernilai nil')], 1,
    ('It follows `%w` wrapping.', 'Ia menelusuri pembungkusan `%w`.')),
  Q(('What turns a value into an `error`?', 'Apa yang membuat sebuah nilai menjadi `error`?'),
    [('An `Error() string` method', 'Method `Error() string`'), ('Embedding `error`', 'Menyematkan `error`'), ('The name ending in Error', 'Namanya berakhiran Error')], 0,
    ('`error` is a one-method interface.', '`error` adalah interface dengan satu method.')),
  Q(('Where does `recover()` work?', 'Di mana `recover()` bekerja?'),
    [('Anywhere', 'Di mana saja'), ('Inside a deferred function during a panic', 'Di dalam fungsi yang di-defer selama panic'), ('Only in main', 'Hanya di main')], 1,
    ('Elsewhere it returns nil.', 'Di tempat lain ia mengembalikan nil.')),
], [
  T(('Parse a date', 'Mengurai tanggal'),
    ('''
    Write `parseDate(s string) (y, m, d int, err error)` for `YYYY-MM-DD` text. Return errors `bad format`, `bad month` (not 1 to 12) or `bad day` (not valid for the month, with February 29 only in leap years). Print `ok y/m/d` or `error: <msg>` for each line.
    ''', '''
    Tulis `parseDate(s string) (y, m, d int, err error)` untuk teks `YYYY-MM-DD`. Kembalikan error `bad format`, `bad month` (bukan 1 sampai 12), atau `bad day` (tidak sah untuk bulan itu, dengan 29 Februari hanya di tahun kabisat). Cetak `ok y/m/d` atau `error: <pesan>` untuk setiap baris.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    func parseDate(s string) (y, m, d int, err error) {
        @TODO@
        return
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            y, m, d, err := parseDate(sc.Text())
            if err != nil {
                fmt.Println("error:", err)
                continue
            }
            fmt.Printf("ok %d/%d/%d\\n", y, m, d)
        }
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "errors"
        "fmt"
        "os"
    )

    func parseDate(s string) (y, m, d int, err error) {
        var rest string
        if n, _ := fmt.Sscanf(s, "%4d-%2d-%2d%s", &y, &m, &d, &rest); n != 3 || len(s) != 10 {
            return 0, 0, 0, errors.New("bad format")
        }
        if m < 1 || m > 12 {
            return 0, 0, 0, errors.New("bad month")
        }
        leap := y%4 == 0 && (y%100 != 0 || y%400 == 0)
        days := []int{31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}[m-1]
        if m == 2 && leap {
            days = 29
        }
        if d < 1 || d > days {
            return 0, 0, 0, errors.New("bad day")
        }
        return y, m, d, nil
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            y, m, d, err := parseDate(sc.Text())
            if err != nil {
                fmt.Println("error:", err)
                continue
            }
            fmt.Printf("ok %d/%d/%d\\n", y, m, d)
        }
    }
    '''),
    [('2026-08-17\n', 'ok 2026/8/17\n'), ('2024-02-29\n2026-02-29\n2026-13-01\n', 'ok 2024/2/29\nerror: bad day\nerror: bad month\n'), ('17/08/2026\n1900-02-29\n2000-02-29\n', 'error: bad format\nerror: bad day\nok 2000/2/29\n')],
    ('''
    **Theory.** Returning an `error` as the last result makes failure part of the signature; the caller handles it right away. Each check returns at the first problem, so later checks can assume the earlier ones passed.

    **Practice.** `fmt.Sscanf` with `%4d-%2d-%2d` reads the three numbers and reports how many it matched; checking the length rejects extra text. Leap years: divisible by 4, except centuries not divisible by 400.
    ''', '''
    **Teori.** Mengembalikan `error` sebagai hasil terakhir menjadikan kegagalan bagian dari signature; pemanggil langsung menanganinya. Setiap pemeriksaan kembali di masalah pertama, sehingga pemeriksaan berikutnya bisa menganggap yang sebelumnya sudah lolos.

    **Praktik.** `fmt.Sscanf` dengan `%4d-%2d-%2d` membaca ketiga angka dan melaporkan berapa yang cocok; memeriksa panjangnya menolak teks tambahan. Tahun kabisat: habis dibagi 4, kecuali tahun abad yang tidak habis dibagi 400.
    ''')),
  T(('Stock errors', 'Error stok'),
    ('''
    Define `type StockError struct { Item string; Left int }` with `Error()` returning `only <Left> left`, and a sentinel `ErrUnknown = errors.New("unknown item")`. `take` returns them (wrap the sentinel with `fmt.Errorf("take %s: %w", item, ErrUnknown)`). The first line is `item=qty` pairs, then `item n` lines. Print `took n item`, `stock error (item): msg` via `errors.As`, or `unknown: msg` via `errors.Is`.
    ''', '''
    Definisikan `type StockError struct { Item string; Left int }` dengan `Error()` yang mengembalikan `only <Left> left`, serta sentinel `ErrUnknown = errors.New("unknown item")`. `take` mengembalikan keduanya (bungkus sentinel dengan `fmt.Errorf("take %s: %w", item, ErrUnknown)`). Baris pertama berisi pasangan `item=jumlah`, lalu baris `item n`. Cetak `took n item`, `stock error (item): pesan` lewat `errors.As`, atau `unknown: pesan` lewat `errors.Is`.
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

    func take(stock map[string]int, item string, n int) error {
        @TODO@
        return nil
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        stock := map[string]int{}
        for _, pair := range strings.Fields(sc.Text()) {
            k, v, _ := strings.Cut(pair, "=")
            stock[k], _ = strconv.Atoi(v)
        }
        for sc.Scan() {
            item, nText, _ := strings.Cut(sc.Text(), " ")
            n, _ := strconv.Atoi(nText)
            if err := take(stock, item, n); err != nil {
                fmt.Println(err)
                continue
            }
            fmt.Printf("took %d %s\\n", n, item)
        }
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "errors"
        "fmt"
        "os"
        "strconv"
        "strings"
    )

    type StockError struct {
        Item string
        Left int
    }

    func (e *StockError) Error() string { return fmt.Sprintf("only %d left", e.Left) }

    var ErrUnknown = errors.New("unknown item")

    func take(stock map[string]int, item string, n int) error {
        have, ok := stock[item]
        if !ok {
            return fmt.Errorf("take %s: %w", item, ErrUnknown)
        }
        if have < n {
            return &StockError{Item: item, Left: have}
        }
        stock[item] = have - n
        return nil
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        stock := map[string]int{}
        for _, pair := range strings.Fields(sc.Text()) {
            k, v, _ := strings.Cut(pair, "=")
            stock[k], _ = strconv.Atoi(v)
        }
        for sc.Scan() {
            item, nText, _ := strings.Cut(sc.Text(), " ")
            n, _ := strconv.Atoi(nText)
            err := take(stock, item, n)
            var se *StockError
            switch {
            case err == nil:
                fmt.Printf("took %d %s\\n", n, item)
            case errors.As(err, &se):
                fmt.Printf("stock error (%s): %v\\n", se.Item, err)
            case errors.Is(err, ErrUnknown):
                fmt.Println("unknown:", err)
            }
        }
    }
    '''),
    [('tea=5 cake=1\ntea 3\ntea 3\n', 'took 3 tea\nstock error (tea): only 2 left\n'), ('rice=2\nmilk 1\nrice 2\n', 'unknown: take milk: unknown item\ntook 2 rice\n'), ('a=0\na 1\n', 'stock error (a): only 0 left\n')],
    ('''
    **Theory.** A custom error type carries data (`Item`, `Left`); `errors.As` finds it and fills `se`. A sentinel wrapped with `%w` keeps its identity, so `errors.Is` still recognises it under the added context.

    **Practice.** Use the comma-ok lookup to tell a missing item from a stock of 0. Change the map only after both checks pass.
    ''', '''
    **Teori.** Tipe error buatan sendiri membawa data (`Item`, `Left`); `errors.As` menemukannya dan mengisi `se`. Sentinel yang dibungkus dengan `%w` mempertahankan identitasnya, sehingga `errors.Is` tetap mengenalinya di balik konteks tambahan.

    **Praktik.** Pakai lookup comma-ok untuk membedakan item yang tidak ada dari stok 0. Ubah map hanya setelah kedua pemeriksaan lolos.
    ''')),
])

exam(L, 'modules', [
  Q(('Which file lists a module’s path and dependencies?', 'File mana yang mendaftar path dan dependensi sebuah modul?'),
    [('`go.mod`', '`go.mod`'), ('`package.json`', '`package.json`'), ('`main.go`', '`main.go`')], 0,
    ('`go.sum` stores checksums.', '`go.sum` menyimpan checksum.')),
  Q(('Is `cart.total` (lower-case) usable from package main?', 'Apakah `cart.total` (huruf kecil) bisa dipakai dari paket main?'),
    [('Yes', 'Ya'), ('No, it is unexported', 'Tidak, ia tidak diekspor'), ('Only with import _', 'Hanya dengan import _')], 1,
    ('Capitalise names to export them.', 'Awali dengan huruf kapital untuk mengekspor.')),
  Q(('What does `time.Format("02 Jan 2006")` use as its layout?', 'Apa yang dipakai `time.Format("02 Jan 2006")` sebagai tata letak?'),
    [('Codes like %d %b %Y', 'Kode seperti %d %b %Y'), ('The reference date Mon Jan 2 15:04:05 2006', 'Tanggal acuan Mon Jan 2 15:04:05 2006'), ('A regular expression', 'Regular expression')], 1,
    ('Write how the reference date should look.', 'Tulis bagaimana tanggal acuan itu seharusnya terlihat.')),
], [
  T(('Due dates', 'Tanggal jatuh tempo'),
    ('''
    Each line is `YYYY-MM-DD days`. Use the `time` package: parse the date with `time.Parse("2006-01-02", …)`, add the days with `AddDate`, and print `<due as 02 Jan 2006> (<weekday>)`. Print `invalid date` if parsing fails.
    ''', '''
    Setiap baris berisi `YYYY-MM-DD hari`. Pakai paket `time`: urai tanggalnya dengan `time.Parse("2006-01-02", …)`, tambahkan harinya dengan `AddDate`, lalu cetak `<jatuh tempo sebagai 02 Jan 2006> (<hari>)`. Cetak `invalid date` jika penguraian gagal.
    '''),
    G('''
    package main

    import "fmt"

    func due(date string, days int) string {
        @TODO@
        return date
    }

    func main() {
        for {
            var date string
            var days int
            if _, err := fmt.Scan(&date, &days); err != nil {
                break
            }
            fmt.Println(due(date, days))
        }
    }
    '''),
    G('''
    package main

    import (
        "fmt"
        "time"
    )

    func due(date string, days int) string {
        t, err := time.Parse("2006-01-02", date)
        if err != nil {
            return "invalid date"
        }
        d := t.AddDate(0, 0, days)
        return fmt.Sprintf("%s (%s)", d.Format("02 Jan 2006"), d.Weekday())
    }

    func main() {
        for {
            var date string
            var days int
            if _, err := fmt.Scan(&date, &days); err != nil {
                break
            }
            fmt.Println(due(date, days))
        }
    }
    '''),
    [('2026-08-17 30\n', '16 Sep 2026 (Wednesday)\n'), ('2026-12-25 7\n2024-02-28 1\n', '01 Jan 2027 (Friday)\n29 Feb 2024 (Thursday)\n'), ('2026-02-30 1\n', 'invalid date\n')],
    ('''
    **Theory.** The standard library's `time` package handles calendars, leap years and month lengths; layouts are written with the reference date `2006-01-02`. `time.Parse` returns an error for impossible dates such as 30 February.

    **Practice.** `AddDate(0, 0, days)` moves across months and years correctly. `Weekday()` prints its English name through its `String` method.
    ''', '''
    **Teori.** Paket `time` dari pustaka standar menangani kalender, tahun kabisat, dan panjang bulan; tata letak ditulis dengan tanggal acuan `2006-01-02`. `time.Parse` mengembalikan error untuk tanggal yang mustahil seperti 30 Februari.

    **Praktik.** `AddDate(0, 0, days)` berpindah antarbulan dan antartahun dengan benar. `Weekday()` mencetak nama bahasa Inggrisnya lewat method `String`.
    ''')),
  T(('Path tools', 'Alat path'),
    ('''
    Each line is a file path. Print `<dir> | <base> | <ext>` using `path.Dir`, `path.Base` and `path.Ext` (forward slashes), and `.` style results as those functions return them. Then print `<base without extension>` on a second line.
    ''', '''
    Setiap baris adalah path file. Cetak `<dir> | <base> | <ext>` dengan `path.Dir`, `path.Base`, dan `path.Ext` (garis miring maju), dan hasil bergaya `.` apa adanya seperti yang dikembalikan fungsi-fungsi itu. Lalu cetak `<base tanpa ekstensi>` di baris kedua.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    func describe(p string) (string, string) {
        @TODO@
        return p, p
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            a, b := describe(sc.Text())
            fmt.Println(a)
            fmt.Println(b)
        }
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "path"
        "strings"
    )

    func describe(p string) (string, string) {
        base := path.Base(p)
        ext := path.Ext(p)
        return fmt.Sprintf("%s | %s | %s", path.Dir(p), base, ext), strings.TrimSuffix(base, ext)
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            a, b := describe(sc.Text())
            fmt.Println(a)
            fmt.Println(b)
        }
    }
    '''),
    [('data/2026/report.csv\n', 'data/2026 | report.csv | .csv\nreport\n'), ('photo.jpg\n', '. | photo.jpg | .jpg\nphoto\n'), ('/etc/hosts\narchive.tar.gz\n', '/etc | hosts | \nhosts\n. | archive.tar.gz | .gz\narchive.tar\n')],
    ('''
    **Theory.** `path` (slash-separated paths, as in URLs) and `path/filepath` (the operating system's separator) save you from splitting strings by hand and handle edge cases such as a file with no directory.

    **Practice.** `path.Ext` returns only the last extension (`.gz`), or `""` when there is none. `strings.TrimSuffix` removes it from the base name.
    ''', '''
    **Teori.** `path` (path dengan garis miring, seperti di URL) dan `path/filepath` (pemisah milik sistem operasi) menghindarkanmu dari memecah string dengan tangan dan menangani kasus tepian seperti file tanpa direktori.

    **Praktik.** `path.Ext` hanya mengembalikan ekstensi terakhir (`.gz`), atau `""` jika tidak ada. `strings.TrimSuffix` membuangnya dari nama base.
    ''')),
])

exam(L, 'files', [
  Q(('Why write `defer f.Close()` after opening?', 'Mengapa menulis `defer f.Close()` setelah membuka file?'),
    [('To open it', 'Untuk membukanya'), ('To close it on every return path', 'Untuk menutupnya di setiap jalur kembali'), ('It is optional style', 'Hanya gaya opsional')], 1,
    ('Deferred calls run however the function returns.', 'Pemanggilan yang di-defer berjalan apa pun cara fungsi kembali.')),
  Q(('Which fields does `json.Marshal` include?', 'Field mana yang disertakan `json.Marshal`?'),
    [('All', 'Semua'), ('Exported ones', 'Yang diekspor'), ('Tagged ones only', 'Hanya yang bertag')], 1,
    ('Lower-case fields are skipped.', 'Field berhuruf kecil dilewati.')),
  Q(('Why use `encoding/csv` instead of `strings.Split`?', 'Mengapa memakai `encoding/csv` alih-alih `strings.Split`?'),
    [('It is shorter', 'Lebih pendek'), ('It handles quoted fields containing commas', 'Ia menangani field berkutip yang berisi koma'), ('It sorts rows', 'Ia mengurutkan baris')], 1,
    ('Real CSV has quoting rules.', 'CSV sungguhan punya aturan kutipan.')),
], [
  T(('Validate JSON records', 'Memvalidasi record JSON'),
    ('''
    The input is a JSON array of objects with `name` and `score`. Decode it into `[]Entry` (use `*int` for score so a missing score is `nil`). Print `<name>: <score>` for entries with a non-empty name and a score from 0 to 100, then `<k> valid, <r> rejected`. On a decoding error print `invalid input`.
    ''', '''
    Input berupa array JSON berisi objek dengan `name` dan `score`. Decode menjadi `[]Entry` (pakai `*int` untuk score agar score yang tidak ada bernilai `nil`). Cetak `<name>: <score>` untuk entri dengan nama tidak kosong dan score 0 sampai 100, lalu `<k> valid, <r> rejected`. Jika decode gagal, cetak `invalid input`.
    '''),
    G('''
    package main

    import (
        "encoding/json"
        "fmt"
        "io"
        "os"
    )

    type Entry struct {
        @TODO@
    }

    func main() {
        data, _ := io.ReadAll(os.Stdin)
        var entries []Entry
        if err := json.Unmarshal(data, &entries); err != nil {
            fmt.Println("invalid input")
            return
        }
        fmt.Println(len(entries), "valid, 0 rejected")
    }
    '''),
    G('''
    package main

    import (
        "encoding/json"
        "fmt"
        "io"
        "os"
    )

    type Entry struct {
        Name  string `json:"name"`
        Score *int   `json:"score"`
    }

    func main() {
        data, _ := io.ReadAll(os.Stdin)
        var entries []Entry
        if err := json.Unmarshal(data, &entries); err != nil {
            fmt.Println("invalid input")
            return
        }
        valid := 0
        for _, e := range entries {
            if e.Name == "" || e.Score == nil || *e.Score < 0 || *e.Score > 100 {
                continue
            }
            fmt.Printf("%s: %d\\n", e.Name, *e.Score)
            valid++
        }
        fmt.Printf("%d valid, %d rejected\\n", valid, len(entries)-valid)
    }
    '''),
    [('[{"name":"Ana","score":90},{"name":"Budi"},{"name":"Cici","score":101}]\n', 'Ana: 90\n1 valid, 2 rejected\n'),
     ('{"name":"Ana"}\n', 'invalid input\n'), ('[{"name":"","score":5},{"name":"X","score":0}]\n', 'X: 0\n1 valid, 1 rejected\n')],
    ('''
    **Theory.** `json.Unmarshal` checks types: an object where an array is expected is an error. A plain `int` cannot tell "missing" from 0, but a `*int` stays `nil` when the key is absent.

    **Practice.** Struct tags map JSON keys to exported fields. `io.ReadAll(os.Stdin)` reads the whole input. Dereference with `*e.Score` only after checking for `nil`.
    ''', '''
    **Teori.** `json.Unmarshal` memeriksa tipe: objek di tempat yang mengharapkan array adalah error. `int` biasa tidak bisa membedakan "tidak ada" dari 0, tetapi `*int` tetap `nil` ketika kuncinya tidak ada.

    **Praktik.** Struct tag memetakan kunci JSON ke field yang diekspor. `io.ReadAll(os.Stdin)` membaca seluruh input. Dereferensi dengan `*e.Score` hanya setelah memeriksa `nil`.
    ''')),
  T(('CSV totals', 'Total CSV'),
    ('''
    The input is CSV with the header `item,qty,price`; items may be quoted and contain commas. Skip rows whose qty or price is not a whole number, printing `skip line <n>` (1-based input line). Then print `item,total` rows as CSV (using `csv.Writer`, so commas are quoted), sorted by total descending.
    ''', '''
    Input berupa CSV dengan header `item,qty,price`; item boleh berkutip dan berisi koma. Lewati baris yang qty atau price-nya bukan bilangan bulat, sambil mencetak `skip line <n>` (nomor baris input mulai 1). Lalu cetak baris `item,total` sebagai CSV (dengan `csv.Writer`, agar koma dikutip), diurutkan menurut total menurun.
    '''),
    G('''
    package main

    import (
        "encoding/csv"
        "fmt"
        "os"
    )

    func main() {
        r := csv.NewReader(os.Stdin)
        records, err := r.ReadAll()
        if err != nil {
            fmt.Println(err)
            return
        }
        @TODO@
        fmt.Println(len(records))
    }
    '''),
    G('''
    package main

    import (
        "cmp"
        "encoding/csv"
        "fmt"
        "os"
        "slices"
        "strconv"
    )

    type row struct {
        item  string
        total int
    }

    func main() {
        r := csv.NewReader(os.Stdin)
        records, err := r.ReadAll()
        if err != nil {
            fmt.Println(err)
            return
        }
        var rows []row
        for i, rec := range records[1:] {
            qty, err1 := strconv.Atoi(rec[1])
            price, err2 := strconv.Atoi(rec[2])
            if err1 != nil || err2 != nil {
                fmt.Println("skip line", i+2)
                continue
            }
            rows = append(rows, row{rec[0], qty * price})
        }
        slices.SortStableFunc(rows, func(a, b row) int { return cmp.Compare(b.total, a.total) })
        w := csv.NewWriter(os.Stdout)
        for _, r := range rows {
            w.Write([]string{r.item, strconv.Itoa(r.total)})
        }
        w.Flush()
    }
    '''),
    [('item,qty,price\ntea,2,5000\n"cake, chocolate",1,18000\n', '"cake, chocolate",18000\ntea,10000\n'),
     ('item,qty,price\nrice,x,12000\nsalt,3,1000\n', 'skip line 2\nsalt,3000\n'), ('item,qty,price\n', '')],
    ('''
    **Theory.** `encoding/csv` reads quoted fields correctly and `csv.Writer` quotes fields that need it on the way out, so the output stays valid CSV. `Flush` must be called, because the writer buffers.

    **Practice.** Skip the header with `records[1:]` and add 2 to the index for the human line number. `SortStableFunc` keeps equal totals in input order.
    ''', '''
    **Teori.** `encoding/csv` membaca field berkutip dengan benar dan `csv.Writer` mengutip field yang membutuhkannya saat menulis, sehingga outputnya tetap CSV yang sah. `Flush` wajib dipanggil, karena writer menyimpan data di buffer.

    **Praktik.** Lewati header dengan `records[1:]` dan tambahkan 2 pada indeks untuk nomor baris yang dilihat manusia. `SortStableFunc` menjaga total yang sama tetap sesuai urutan input.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `func Map[T, U any](xs []T, f func(T) U) []U` need from callers?', 'Apa yang dibutuhkan `func Map[T, U any](xs []T, f func(T) U) []U` dari pemanggil?'),
    [('Explicit type arguments always', 'Argumen tipe eksplisit selalu'), ('Usually nothing extra: T and U are inferred', 'Biasanya tidak ada tambahan: T dan U disimpulkan'), ('An interface', 'Sebuah interface')], 1,
    ('Inference works from the arguments.', 'Inferensi bekerja dari argumen.')),
  Q(('What is an `iter.Seq[int]`?', 'Apa itu `iter.Seq[int]`?'),
    [('A slice of ints', 'Slice berisi int'), ('A function that yields ints to a `range` loop', 'Fungsi yang menghasilkan int untuk loop `range`'), ('A channel', 'Sebuah channel')], 1,
    ('Its type is `func(yield func(int) bool)`.', 'Tipenya `func(yield func(int) bool)`.')),
  Q(('What should an iterator do when `yield` returns false?', 'Apa yang harus dilakukan iterator ketika `yield` mengembalikan false?'),
    [('Keep yielding', 'Terus menghasilkan nilai'), ('Stop and return', 'Berhenti dan kembali'), ('Panic', 'Panic')], 1,
    ('The loop used `break`.', 'Loop-nya memakai `break`.')),
], [
  T(('Sales by region', 'Penjualan per wilayah'),
    ('''
    Each line is `region product amount`. Write generic `Filter` and `GroupSum` helpers (or use loops inside them) to keep sales of at least 100 and sum them per region. Print `region total`, highest first and A to Z on ties.
    ''', '''
    Setiap baris berisi `wilayah produk nominal`. Tulis helper generic `Filter` dan `GroupSum` (boleh memakai loop di dalamnya) untuk menyimpan penjualan minimal 100 dan menjumlahkannya per wilayah. Cetak `wilayah total`, dari yang tertinggi dan A sampai Z jika seri.
    '''),
    G('''
    package main

    import "fmt"

    type Sale struct {
        Region, Product string
        Amount          int
    }

    @TODO@

    func main() {
        var sales []Sale
        for {
            var s Sale
            if _, err := fmt.Scan(&s.Region, &s.Product, &s.Amount); err != nil {
                break
            }
            sales = append(sales, s)
        }
        fmt.Print("")
        _ = sales
    }
    '''),
    G('''
    package main

    import (
        "cmp"
        "fmt"
        "maps"
        "slices"
    )

    type Sale struct {
        Region, Product string
        Amount          int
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

    func GroupSum[T any, K comparable](xs []T, key func(T) K, val func(T) int) map[K]int {
        out := map[K]int{}
        for _, x := range xs {
            out[key(x)] += val(x)
        }
        return out
    }

    func main() {
        var sales []Sale
        for {
            var s Sale
            if _, err := fmt.Scan(&s.Region, &s.Product, &s.Amount); err != nil {
                break
            }
            sales = append(sales, s)
        }
        big := Filter(sales, func(s Sale) bool { return s.Amount >= 100 })
        totals := GroupSum(big, func(s Sale) string { return s.Region }, func(s Sale) int { return s.Amount })
        regions := slices.Collect(maps.Keys(totals))
        slices.SortFunc(regions, func(a, b string) int {
            return cmp.Or(cmp.Compare(totals[b], totals[a]), cmp.Compare(a, b))
        })
        for _, r := range regions {
            fmt.Println(r, totals[r])
        }
    }
    '''),
    [('west tea 150\neast cake 90\nwest rice 200\neast tea 300\n', 'west 350\neast 300\n'), ('north a 50\n', ''), ('b x 100\na y 100\n', 'a 100\nb 100\n')],
    ('''
    **Theory.** Generic helpers take functions that pick out what varies (the condition, the key, the value), so the same code filters and groups any data. `K comparable` is required because `K` is used as a map key.

    **Practice.** Filtering first means regions with only small sales never appear. Sort the keys with `cmp.Or` for "total descending, then name".
    ''', '''
    **Teori.** Helper generic menerima fungsi yang memilih bagian yang berbeda-beda (kondisi, kunci, nilai), sehingga kode yang sama bisa menyaring dan mengelompokkan data apa pun. `K comparable` diperlukan karena `K` dipakai sebagai kunci map.

    **Praktik.** Menyaring lebih dulu berarti wilayah yang hanya punya penjualan kecil tidak pernah muncul. Urutkan kuncinya dengan `cmp.Or` untuk "total menurun, lalu nama".
    ''')),
  T(('Lazy primes', 'Bilangan prima yang malas'),
    ('''
    Write `Primes() iter.Seq[int]` yielding 2, 3, 5, 7, … forever, and generic `Drop` and `Take` adapters on `iter.Seq`. The input is `skip take`; print the selected primes separated by spaces, using `slices.Collect` and `fmt.Println`.
    ''', '''
    Tulis `Primes() iter.Seq[int]` yang menghasilkan 2, 3, 5, 7, … tanpa akhir, serta adapter generic `Drop` dan `Take` pada `iter.Seq`. Input berisi `skip take`; cetak bilangan prima yang terpilih dipisah spasi, memakai `slices.Collect` dan `fmt.Println`.
    '''),
    G('''
    package main

    import (
        "fmt"
        "iter"
    )

    func Primes() iter.Seq[int] {
        return func(yield func(int) bool) {
            @TODO@
        }
    }

    func main() {
        var skip, take int
        fmt.Scan(&skip, &take)
        for p := range Primes() {
            fmt.Println(p, skip, take)
            break
        }
    }
    '''),
    G('''
    package main

    import (
        "fmt"
        "iter"
        "slices"
        "strings"
    )

    func Primes() iter.Seq[int] {
        return func(yield func(int) bool) {
            var found []int
            for n := 2; ; n++ {
                isPrime := true
                for _, p := range found {
                    if p*p > n {
                        break
                    }
                    if n%p == 0 {
                        isPrime = false
                        break
                    }
                }
                if isPrime {
                    found = append(found, n)
                    if !yield(n) {
                        return
                    }
                }
            }
        }
    }

    func Drop[V any](seq iter.Seq[V], n int) iter.Seq[V] {
        return func(yield func(V) bool) {
            i := 0
            for v := range seq {
                if i++; i <= n {
                    continue
                }
                if !yield(v) {
                    return
                }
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
                if i++; i == n {
                    return
                }
            }
        }
    }

    func main() {
        var skip, take int
        fmt.Scan(&skip, &take)
        primes := slices.Collect(Take(Drop(Primes(), skip), take))
        fmt.Println(strings.Trim(fmt.Sprint(primes), "[]"))
    }
    '''),
    [('0 5\n', '2 3 5 7 11\n'), ('10 3\n', '31 37 41\n'), ('99 1\n', '541\n')],
    ('''
    **Theory.** An `iter.Seq` produces values only while the consumer keeps asking; when `yield` returns `false` the iterator must return. That is why an endless `for` inside `Primes` is safe.

    **Practice.** Adapters wrap one sequence in another: `Drop` skips the first `n`, `Take` stops after `n`. `slices.Collect` pulls exactly the values needed; `strings.Trim(fmt.Sprint(s), "[]")` prints them space-separated.
    ''', '''
    **Teori.** `iter.Seq` hanya menghasilkan nilai selama pemakainya terus meminta; ketika `yield` mengembalikan `false`, iterator harus kembali. Itulah sebabnya `for` tanpa akhir di dalam `Primes` aman.

    **Praktik.** Adapter membungkus satu barisan di dalam barisan lain: `Drop` melewati `n` yang pertama, `Take` berhenti setelah `n`. `slices.Collect` menarik tepat nilai yang dibutuhkan; `strings.Trim(fmt.Sprint(s), "[]")` mencetaknya dipisah spasi.
    ''')),
])
