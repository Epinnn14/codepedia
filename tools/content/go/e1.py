import sys; sys.path.insert(0, 'tools/content')
from gen import *
from goutil import G
L = 'go'

exam(L, 'intro', [
  Q(('Which line must every runnable Go program contain?', 'Baris mana yang wajib ada di setiap program Go yang bisa dijalankan?'),
    [('`package main` and `func main()`', '`package main` dan `func main()`'), ('`import "os"`', '`import "os"`'), ('`#include`', '`#include`')], 0,
    ('Execution starts at main in package main.', 'Eksekusi dimulai di main dalam paket main.')),
  Q(('What does Go do with an unused local variable?', 'Apa yang dilakukan Go terhadap variabel lokal yang tidak dipakai?'),
    [('Ignores it', 'Mengabaikannya'), ('Refuses to compile', 'Menolak mengompilasi'), ('Prints a warning at run time', 'Mencetak peringatan saat berjalan')], 1,
    ('Use it or assign it to `_`.', 'Pakai atau berikan ke `_`.')),
  Q(('What is printed before a panic?', 'Apa yang tercetak sebelum panic?'),
    [('Nothing, output is discarded', 'Tidak ada, output dibuang'), ('Everything printed up to that point', 'Semua yang sudah dicetak sampai titik itu'), ('Only errors', 'Hanya error')], 1,
    ('The panic message follows the earlier output.', 'Pesan panic menyusul output sebelumnya.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to Go.` and `<name> has <n> letters.` where `n` counts characters (runes), not bytes.
    ''', '''
    Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Go.`, dan `<nama> has <n> letters.` dengan `n` menghitung karakter (rune), bukan byte.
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
        sc.Scan()
        name := sc.Text()
        @TODO@
        fmt.Println(name)
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "unicode/utf8"
    )

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        name := sc.Text()
        fmt.Printf("Hello, %s!\\n", name)
        fmt.Println("Welcome to Go.")
        fmt.Printf("%s has %d letters.\\n", name, utf8.RuneCountInString(name))
    }
    '''),
    [('Sari\n', 'Hello, Sari!\nWelcome to Go.\nSari has 4 letters.\n'), ('Budi Santoso\n', 'Hello, Budi Santoso!\nWelcome to Go.\nBudi Santoso has 12 letters.\n'), ('Zoë\n', 'Hello, Zoë!\nWelcome to Go.\nZoë has 3 letters.\n')],
    ('''
    **Theory.** `bufio.Scanner` reads standard input line by line; `Text()` gives the line without its newline. `len` would count bytes, so `ë` would count twice; `utf8.RuneCountInString` counts characters.

    **Practice.** `Printf` needs an explicit `\\n`. Every import must be used: adding `unicode/utf8` is right only because the solution calls it.
    ''', '''
    **Teori.** `bufio.Scanner` membaca standard input baris demi baris; `Text()` memberikan barisnya tanpa karakter baris baru. `len` menghitung byte, sehingga `ë` terhitung dua kali; `utf8.RuneCountInString` menghitung karakter.

    **Praktik.** `Printf` butuh `\\n` yang eksplisit. Setiap import harus dipakai: menambahkan `unicode/utf8` benar hanya karena solusinya memanggilnya.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (characters + 2) times, then `+`; the line `| <name> |`; and the first line again. Count characters as runes.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (jumlah karakter + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi. Hitung karakter sebagai rune.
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
        sc.Scan()
        name := sc.Text()
        @TODO@
        fmt.Println(name)
    }
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
        "strings"
        "unicode/utf8"
    )

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        sc.Scan()
        name := sc.Text()
        border := "+" + strings.Repeat("-", utf8.RuneCountInString(name)+2) + "+"
        fmt.Println(border)
        fmt.Println("| " + name + " |")
        fmt.Println(border)
    }
    '''),
    [('Sari\n', '+------+\n| Sari |\n+------+\n'), ('Go\n', '+----+\n| Go |\n+----+\n'), ('Zoë A\n', '+-------+\n| Zoë A |\n+-------+\n')],
    ('''
    **Theory.** `strings.Repeat` builds the border and `+` joins strings. The width must count characters, not bytes, which is why `utf8.RuneCountInString` is used instead of `len`.

    **Practice.** Compute the border once and print it twice. Each import you add must be used, or the program will not compile.
    ''', '''
    **Teori.** `strings.Repeat` membangun garis tepi dan `+` menggabungkan string. Lebarnya harus menghitung karakter, bukan byte, itulah sebabnya dipakai `utf8.RuneCountInString` alih-alih `len`.

    **Praktik.** Hitung garis tepinya sekali lalu cetak dua kali. Setiap import yang kamu tambahkan harus dipakai, kalau tidak program tidak akan terkompilasi.
    ''')),
])

exam(L, 'variables', [
  Q(('What is the zero value of a `string`?', 'Apa nilai nol dari `string`?'),
    [('`nil`', '`nil`'), ('`""`', '`""`'), ('`"0"`', '`"0"`')], 1,
    ('Every type has a usable zero value.', 'Setiap tipe punya nilai nol yang bisa dipakai.')),
  Q(('Which converts the int `n` to a float64?', 'Mana yang mengonversi int `n` menjadi float64?'),
    [('`n.(float64)`', '`n.(float64)`'), ('`float64(n)`', '`float64(n)`'), ('`(float64) n`', '`(float64) n`')], 1,
    ('Conversions are written `T(value)`.', 'Konversi ditulis `T(nilai)`.')),
  Q(('What does `strconv.Atoi("12px")` return?', 'Apa yang dikembalikan `strconv.Atoi("12px")`?'),
    [('12, nil', '12, nil'), ('0 and a non-nil error', '0 dan error yang bukan nil'), ('A panic', 'Panic')], 1,
    ('Check the error before using the number.', 'Periksa error-nya sebelum memakai angkanya.')),
], [
  T(('Safe numbers', 'Angka yang aman'),
    ('''
    For each input line print `<n> doubled is <2n>` when the line is a whole number (use `strconv.Atoi`), otherwise `"<text>" is not a number` (the text in double quotes, as `%q` prints it).
    ''', '''
    Untuk setiap baris input cetak `<n> doubled is <2n>` jika barisnya bilangan bulat (pakai `strconv.Atoi`), selain itu `"<teks>" is not a number` (teksnya dalam tanda kutip ganda, seperti yang dicetak `%q`).
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    func describe(line string) string {
        @TODO@
        return line
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(describe(sc.Text()))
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
    )

    func describe(line string) string {
        n, err := strconv.Atoi(line)
        if err != nil {
            return fmt.Sprintf("%q is not a number", line)
        }
        return fmt.Sprintf("%d doubled is %d", n, n*2)
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(describe(sc.Text()))
        }
    }
    '''),
    [('21\n', '21 doubled is 42\n'), ('abc\n-4\n', '"abc" is not a number\n-4 doubled is -8\n'), ('3.5\n\nx\n', '"3.5" is not a number\n"" is not a number\n"x" is not a number\n')],
    ('''
    **Theory.** Conversions from text can fail, so `strconv.Atoi` returns `(int, error)`. Go never guesses: `"3.5"` is not an `int`, and an empty line is not a number either.

    **Practice.** Check `err != nil` first and return early; the happy path stays at the left. `%q` quotes the text and escapes anything unusual.
    ''', '''
    **Teori.** Konversi dari teks bisa gagal, jadi `strconv.Atoi` mengembalikan `(int, error)`. Go tidak pernah menebak: `"3.5"` bukan `int`, dan baris kosong juga bukan angka.

    **Praktik.** Periksa `err != nil` lebih dulu dan kembali lebih awal; jalur normal tetap di kiri. `%q` memberi tanda kutip pada teks dan meng-escape apa pun yang tidak biasa.
    ''')),
  T(('Unit sizes', 'Ukuran satuan'),
    ('''
    Define constants `KB`, `MB` and `GB` with `iota` (1024, 1024², 1024³). For each input line holding a number of bytes, print it in the largest unit it reaches as `<value with 1 decimal> <unit>`, or `<n> B` below 1 KB.
    ''', '''
    Definisikan konstanta `KB`, `MB`, dan `GB` dengan `iota` (1024, 1024², 1024³). Untuk setiap baris input yang berisi jumlah byte, cetak dalam satuan terbesar yang dicapainya sebagai `<nilai dengan 1 desimal> <satuan>`, atau `<n> B` di bawah 1 KB.
    '''),
    G('''
    package main

    import "fmt"

    func human(n int64) string {
        @TODO@
        return fmt.Sprintf("%d B", n)
    }

    func main() {
        for {
            var n int64
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            fmt.Println(human(n))
        }
    }
    '''),
    G('''
    package main

    import "fmt"

    const (
        KB = 1 << (10 * (iota + 1))
        MB
        GB
    )

    func human(n int64) string {
        switch {
        case n >= GB:
            return fmt.Sprintf("%.1f GB", float64(n)/GB)
        case n >= MB:
            return fmt.Sprintf("%.1f MB", float64(n)/MB)
        case n >= KB:
            return fmt.Sprintf("%.1f KB", float64(n)/KB)
        }
        return fmt.Sprintf("%d B", n)
    }

    func main() {
        for {
            var n int64
            if _, err := fmt.Scan(&n); err != nil {
                break
            }
            fmt.Println(human(n))
        }
    }
    '''),
    [('512\n', '512 B\n'), ('1536\n1048576\n', '1.5 KB\n1.0 MB\n'), ('3221225472\n1023\n', '3.0 GB\n1023 B\n')],
    ('''
    **Theory.** `iota` counts 0, 1, 2 in a `const` block, and each line repeats the previous expression, so `1 << (10 * (iota + 1))` yields 1024, 1024² and 1024³. Untyped constants mix freely with `int64` and `float64`.

    **Practice.** Convert to `float64` before dividing, or integer division drops the fraction. Check the largest unit first so each value lands in exactly one case.
    ''', '''
    **Teori.** `iota` menghitung 0, 1, 2 di blok `const`, dan setiap baris mengulang ekspresi sebelumnya, sehingga `1 << (10 * (iota + 1))` menghasilkan 1024, 1024², dan 1024³. Konstanta tanpa tipe bisa bercampur bebas dengan `int64` dan `float64`.

    **Praktik.** Konversi ke `float64` sebelum membagi, kalau tidak pembagian bilangan bulat membuang pecahannya. Periksa satuan terbesar lebih dulu agar setiap nilai masuk tepat ke satu case.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 / 2` for ints?', 'Berapa `-7 / 2` untuk int?'),
    [('-4', '-4'), ('-3', '-3'), ('-3.5', '-3,5')], 1,
    ('Integer division truncates toward zero.', 'Pembagian bilangan bulat dipotong ke arah nol.')),
  Q(('Is `x := y++` valid Go?', 'Apakah `x := y++` Go yang sah?'),
    [('Yes', 'Ya'), ('No, `++` is a statement', 'Tidak, `++` adalah pernyataan'), ('Only for floats', 'Hanya untuk float')], 1,
    ('Write `y++` on its own line.', 'Tulis `y++` di barisnya sendiri.')),
  Q(('What does `perm & Write != 0` check?', 'Apa yang diperiksa `perm & Write != 0`?'),
    [('Whether the Write bit is set', 'Apakah bit Write menyala'), ('Whether perm equals Write', 'Apakah perm sama dengan Write'), ('Nothing useful', 'Tidak ada yang berguna')], 0,
    ('`&` keeps only the bits set in both.', '`&` hanya menyisakan bit yang menyala di keduanya.')),
], [
  T(('Change in coins', 'Uang kembalian dalam koin'),
    ('''
    Read an amount of rupiah. Using as many 1000 coins as possible, then 500, then 100, print one line per coin type used as `<coin> x <count>`, largest first, then `rest <r>` (always printed).
    ''', '''
    Baca jumlah rupiah. Dengan memakai koin 1000 sebanyak mungkin, lalu 500, lalu 100, cetak satu baris per jenis koin yang dipakai sebagai `<koin> x <jumlah>`, dari yang terbesar, lalu `rest <r>` (selalu dicetak).
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        var amount int
        fmt.Scan(&amount)
        coins := []int{1000, 500, 100}
        @TODO@
        _ = coins
        fmt.Println("rest", amount)
    }
    '''),
    G('''
    package main

    import "fmt"

    func main() {
        var amount int
        fmt.Scan(&amount)
        coins := []int{1000, 500, 100}
        for _, c := range coins {
            if n := amount / c; n > 0 {
                fmt.Printf("%d x %d\\n", c, n)
            }
            amount %= c
        }
        fmt.Println("rest", amount)
    }
    '''),
    [('2750\n', '1000 x 2\n500 x 1\n100 x 2\nrest 50\n'), ('99\n', 'rest 99\n'), ('600\n', '500 x 1\n100 x 1\nrest 0\n')],
    ('''
    **Theory.** With integers, `/` is whole-number division and `%` the remainder: exactly the two numbers a change machine needs. `%=` updates the amount in place.

    **Practice.** The `if n := …; n > 0` form keeps `n` local to the check. The starter's `_ = coins` only exists so it compiles; remove it once you use `coins`.
    ''', '''
    **Teori.** Dengan bilangan bulat, `/` adalah pembagian bulat dan `%` sisanya: tepat dua angka yang dibutuhkan mesin kembalian. `%=` memperbarui jumlahnya di tempat.

    **Praktik.** Bentuk `if n := …; n > 0` menjaga `n` tetap lokal di pemeriksaan itu. `_ = coins` di kode awal hanya ada agar terkompilasi; hapus begitu kamu memakai `coins`.
    ''')),
  T(('Permissions', 'Izin akses'),
    ('''
    Define flags `Read = 1`, `Write = 2`, `Exec = 4` with `iota`. Each input line is a permission number (0 to 7) followed by an action (`add` or `remove`) and a flag name (`read`, `write`, `exec`). Apply the action and print the result as `rwx` letters with `-` for missing flags, for example `r-x`.
    ''', '''
    Definisikan flag `Read = 1`, `Write = 2`, `Exec = 4` dengan `iota`. Setiap baris input berisi angka izin (0 sampai 7) diikuti aksi (`add` atau `remove`) dan nama flag (`read`, `write`, `exec`). Terapkan aksinya lalu cetak hasilnya sebagai huruf `rwx` dengan `-` untuk flag yang tidak ada, misalnya `r-x`.
    '''),
    G('''
    package main

    import "fmt"

    func apply(perm int, action, flag string) int {
        @TODO@
        return perm
    }

    func show(perm int) string {
        return fmt.Sprint(perm)
    }

    func main() {
        for {
            var perm int
            var action, flag string
            if _, err := fmt.Scan(&perm, &action, &flag); err != nil {
                break
            }
            fmt.Println(show(apply(perm, action, flag)))
        }
    }
    '''),
    G('''
    package main

    import "fmt"

    const (
        Read = 1 << iota
        Write
        Exec
    )

    var flags = map[string]int{"read": Read, "write": Write, "exec": Exec}

    func apply(perm int, action, flag string) int {
        if action == "add" {
            return perm | flags[flag]
        }
        return perm &^ flags[flag]
    }

    func show(perm int) string {
        out := []byte("---")
        if perm&Read != 0 {
            out[0] = 'r'
        }
        if perm&Write != 0 {
            out[1] = 'w'
        }
        if perm&Exec != 0 {
            out[2] = 'x'
        }
        return string(out)
    }

    func main() {
        for {
            var perm int
            var action, flag string
            if _, err := fmt.Scan(&perm, &action, &flag); err != nil {
                break
            }
            fmt.Println(show(apply(perm, action, flag)))
        }
    }
    '''),
    [('5 add write\n', 'rwx\n'), ('7 remove exec\n0 add read\n', 'rw-\nr--\n'), ('4 remove write\n2 add write\n', '--x\n-w-\n')],
    ('''
    **Theory.** Each permission is one bit: `|` sets a bit, `&^` (and not) clears it, and `perm&Flag != 0` tests it. `1 << iota` gives the powers of two 1, 2, 4.

    **Practice.** A map from names to flags keeps `apply` short. Build the text in a byte slice that starts as `---` and fill in letters; removing a flag that is not set changes nothing.
    ''', '''
    **Teori.** Setiap izin adalah satu bit: `|` menyalakan bit, `&^` (and not) mematikannya, dan `perm&Flag != 0` mengujinya. `1 << iota` menghasilkan pangkat dua 1, 2, 4.

    **Praktik.** Map dari nama ke flag menjaga `apply` tetap pendek. Bangun teksnya dalam slice byte yang diawali `---` lalu isi hurufnya; menghapus flag yang tidak menyala tidak mengubah apa pun.
    ''')),
])

exam(L, 'strings', [
  Q(('What does `len("héllo")` return?', 'Berapa `len("héllo")`?'),
    [('5', '5'), ('6', '6'), ('4', '4')], 1,
    ('`é` takes two bytes in UTF-8.', '`é` memakai dua byte di UTF-8.')),
  Q(('What does `strings.Fields("  a  b ")` return?', 'Apa hasil `strings.Fields("  a  b ")`?'),
    [('`[a b]`', '`[a b]`'), ('`["" "" a "" b ""]`', '`["" "" a "" b ""]`'), ('`[a  b]`', '`[a  b]`')], 0,
    ('It splits on any run of whitespace.', 'Ia memecah di setiap rangkaian spasi.')),
  Q(('Which is efficient for building a long string in a loop?', 'Mana yang efisien untuk membangun string panjang di dalam loop?'),
    [('`s += piece`', '`s += piece`'), ('`strings.Builder`', '`strings.Builder`'), ('`fmt.Println`', '`fmt.Println`')], 1,
    ('It avoids copying on every append.', 'Ia menghindari penyalinan di setiap penambahan.')),
], [
  T(('Title case', 'Huruf awal kapital'),
    ('''
    For each line, print it in title case: words are separated by any whitespace; each word gets an upper-case first letter and a lower-case rest; words are joined by single spaces. Work with runes so letters like `é` are handled.
    ''', '''
    Untuk setiap baris, cetak dalam bentuk huruf awal kapital: kata-kata dipisah spasi apa pun; setiap kata mendapat huruf pertama kapital dan sisanya huruf kecil; kata digabung dengan satu spasi. Bekerjalah dengan rune agar huruf seperti `é` tertangani.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    func titleCase(s string) string {
        @TODO@
        return s
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(titleCase(sc.Text()))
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
        "unicode"
    )

    func titleCase(s string) string {
        words := strings.Fields(s)
        for i, w := range words {
            r := []rune(strings.ToLower(w))
            r[0] = unicode.ToUpper(r[0])
            words[i] = string(r)
        }
        return strings.Join(words, " ")
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            fmt.Println(titleCase(sc.Text()))
        }
    }
    '''),
    [('nasi goreng spesial\n', 'Nasi Goreng Spesial\n'), ('  hELLO   wORLD  \n', 'Hello World\n'), ('éclair au chocolat\nGO\n', 'Éclair Au Chocolat\nGo\n')],
    ('''
    **Theory.** A string is bytes; changing the first *character* safely means converting to `[]rune`, editing, and converting back. `strings.Fields` never returns empty words, so `r[0]` always exists.

    **Practice.** Lower-case the whole word first, then upper-case the first rune with `unicode.ToUpper`. Assigning to `words[i]` (not to the loop variable) updates the slice.
    ''', '''
    **Teori.** String adalah byte; mengubah *karakter* pertama dengan aman berarti mengonversi ke `[]rune`, mengubahnya, lalu mengonversi kembali. `strings.Fields` tidak pernah mengembalikan kata kosong, jadi `r[0]` selalu ada.

    **Praktik.** Ubah seluruh kata ke huruf kecil lebih dulu, lalu ubah rune pertama ke huruf kapital dengan `unicode.ToUpper`. Memberi nilai ke `words[i]` (bukan ke variabel loop) memperbarui slice-nya.
    ''')),
  T(('Palindromes', 'Palindrom'),
    ('''
    For each line, ignore everything that is not a letter or digit and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`. Lines with no letters or digits count as `yes`.
    ''', '''
    Untuk setiap baris, abaikan semua yang bukan huruf atau angka dan abaikan huruf besar kecil. Cetak `yes` jika yang tersisa terbaca sama dari belakang, selain itu `no`. Baris tanpa huruf atau angka dihitung `yes`.
    '''),
    G('''
    package main

    import (
        "bufio"
        "fmt"
        "os"
    )

    func isPalindrome(s string) bool {
        @TODO@
        return false
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            if isPalindrome(sc.Text()) {
                fmt.Println("yes")
            } else {
                fmt.Println("no")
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
        "unicode"
    )

    func isPalindrome(s string) bool {
        var r []rune
        for _, c := range s {
            if unicode.IsLetter(c) || unicode.IsDigit(c) {
                r = append(r, unicode.ToLower(c))
            }
        }
        for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
            if r[i] != r[j] {
                return false
            }
        }
        return true
    }

    func main() {
        sc := bufio.NewScanner(os.Stdin)
        for sc.Scan() {
            if isPalindrome(sc.Text()) {
                fmt.Println("yes")
            } else {
                fmt.Println("no")
            }
        }
    }
    '''),
    [('Kasur ini rusak\n', 'yes\n'), ('A man, a plan, a canal: Panama!\nhello\n', 'yes\nno\n'), ('?!\nÉté\n', 'yes\nyes\n')],
    ('''
    **Theory.** Ranging over a string yields runes, so accented letters stay whole. `unicode.IsLetter`, `IsDigit` and `ToLower` work for every script, not just ASCII.

    **Practice.** Keep only the relevant runes, then compare from both ends toward the middle with two indexes. Go's `for` allows two variables updated together: `i, j = i+1, j-1`.
    ''', '''
    **Teori.** Range atas string menghasilkan rune, sehingga huruf beraksen tetap utuh. `unicode.IsLetter`, `IsDigit`, dan `ToLower` bekerja untuk setiap aksara, bukan hanya ASCII.

    **Praktik.** Simpan hanya rune yang relevan, lalu bandingkan dari kedua ujung menuju tengah dengan dua indeks. `for` di Go mengizinkan dua variabel diperbarui bersama: `i, j = i+1, j-1`.
    ''')),
])
