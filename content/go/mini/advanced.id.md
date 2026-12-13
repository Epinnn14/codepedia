---
title: Proyek mini: buku kas dengan undo
---

Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku kas dengan undo

Kelola rekening sebuah toko kecil dan jawab perintah, satu per baris (baris kosong diabaikan). Setiap rekening adalah list perubahan bertanda; saldonya adalah jumlah semua perubahan itu.

**Perintah.**

- `open <nama> <jumlah>` membuka rekening dengan perubahan pertama `+jumlah`.
- `deposit <nama> <jumlah>` menambahkan `+jumlah`; `withdraw <nama> <jumlah>` menambahkan `-jumlah`.
- `transfer <dari> <ke> <jumlah>` menambahkan `-jumlah` ke rekening pertama dan `+jumlah` ke rekening kedua.
- `undo` membatalkan perintah terakhir yang mengubah sesuatu dan mencetak `undone <perintah itu>`, kata-katanya digabung dengan satu spasi. Beberapa `undo` berturut-turut mundur lebih jauh.
- `history <nama>` mencetak `<nama>: ` lalu perubahan beserta tandanya, digabung dengan `, `, misalnya `sari: +100, -30, +20`.
- `report` mencetak `<nama> <saldo>` untuk setiap rekening, saldo tertinggi lebih dulu dan saldo yang sama diurutkan menurut abjad, lalu `total <jumlah semua saldo>`. Jika belum ada rekening, cetak `(no accounts)`.

Perintah yang mengubah data (open, deposit, withdraw, transfer) tidak mencetak apa pun. Setelah perintah terakhir, cetak `accounts <banyak rekening>`.

**Error** mencetak satu baris, tidak mengubah apa pun, dan tidak bisa di-undo. Periksa dengan urutan ini:

1. `error: unknown command <kata>`,
2. `error: usage: <perintah dan kata-katanya>` jika banyaknya kata salah, misalnya `usage: transfer <from> <to> <amount>` atau `usage: undo`,
3. `error: bad amount <x>` jika jumlahnya bukan bilangan bulat 1 sampai 999999 yang hanya ditulis dengan angka,
4. `error: account exists <nama>` (open), `error: no account <nama>` (perintah lainnya, nama pertama lebih dulu),
5. `error: same account` jika transfer menyebut rekening yang sama dua kali,
6. `error: insufficient funds <nama>` jika withdraw atau transfer membuat saldo menjadi negatif,
7. `error: nothing to undo`.

Bangun `undo` dari snapshot: sebelum sebuah perintah mengubah apa pun, simpan salinan semua rekening bersama perintahnya, lalu `undo` mengembalikan salinan terakhir. Salinannya harus dalam (salin list-nya juga, bukan hanya map-nya), kalau tidak perubahan berikutnya ikut masuk ke salinan. Pakai alat fungsional bahasamu (map, filter, sum, sort dengan key) untuk `history` dan `report`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

var usage = map[string]string{
	"open":     "open <name> <amount>",
	"deposit":  "deposit <name> <amount>",
	"withdraw": "withdraw <name> <amount>",
	"transfer": "transfer <from> <to> <amount>",
	"undo":     "undo",
	"history":  "history <name>",
	"report":   "report",
}
var size = map[string]int{"open": 2, "deposit": 2, "withdraw": 2, "transfer": 3, "undo": 0, "history": 1, "report": 0}

// amount is a whole number from 1 to 999999, written with digits only.
func amount(text string) (int, error) {
	// tulis kodemu di sini
	return 0, nil
}

type Accounts map[string][]int // name -> signed changes

type Step struct {
	Line   string
	Before Accounts
}

type Ledger struct {
	Accounts Accounts
	Undo     []Step
}

// Snapshot is a deep copy: the slices are copied too, so later changes cannot reach it.
func (l *Ledger) Snapshot() Accounts {
	// tulis kodemu di sini
	return l.Accounts
}

func (l *Ledger) Balance(name string) int {
	// tulis kodemu di sini
	return 0
}

func (l *Ledger) Ranking() []string {
	// tulis kodemu di sini
	return nil
}

// run carries out one command and returns the lines to print, or an error.
func run(l *Ledger, words []string) ([]string, error) {
	// tulis kodemu di sini
	return nil, nil
}

func main() {
	l := &Ledger{Accounts: Accounts{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(l, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("accounts", len(l.Accounts))
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"errors"
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

var usage = map[string]string{
	"open":     "open <name> <amount>",
	"deposit":  "deposit <name> <amount>",
	"withdraw": "withdraw <name> <amount>",
	"transfer": "transfer <from> <to> <amount>",
	"undo":     "undo",
	"history":  "history <name>",
	"report":   "report",
}
var size = map[string]int{"open": 2, "deposit": 2, "withdraw": 2, "transfer": 3, "undo": 0, "history": 1, "report": 0}

// amount is a whole number from 1 to 999999, written with digits only.
func amount(text string) (int, error) {
	digits := len(text) >= 1 && len(text) <= 6 && strings.Trim(text, "0123456789") == ""
	n, _ := strconv.Atoi(text)
	if !digits || n < 1 {
		return 0, fmt.Errorf("bad amount %s", text)
	}
	return n, nil
}

type Accounts map[string][]int // name -> signed changes

type Step struct {
	Line   string
	Before Accounts
}

type Ledger struct {
	Accounts Accounts
	Undo     []Step
}

// Snapshot is a deep copy: the slices are copied too, so later changes cannot reach it.
func (l *Ledger) Snapshot() Accounts {
	out := Accounts{}
	for name, changes := range l.Accounts {
		out[name] = slices.Clone(changes)
	}
	return out
}

func (l *Ledger) Balance(name string) int {
	sum := 0
	for _, c := range l.Accounts[name] {
		sum += c
	}
	return sum
}

func (l *Ledger) need(name string) error {
	if _, ok := l.Accounts[name]; !ok {
		return fmt.Errorf("no account %s", name)
	}
	return nil
}

func (l *Ledger) Ranking() []string {
	names := make([]string, 0, len(l.Accounts))
	for name := range l.Accounts {
		names = append(names, name)
	}
	slices.SortFunc(names, func(x, y string) int {
		return cmp.Or(cmp.Compare(l.Balance(y), l.Balance(x)), cmp.Compare(x, y))
	})
	return names
}

// run carries out one command and returns the lines to print, or an error.
func run(l *Ledger, words []string) ([]string, error) {
	command, args := words[0], words[1:]
	if _, ok := usage[command]; !ok {
		return nil, fmt.Errorf("unknown command %s", command)
	}
	if len(args) != size[command] {
		return nil, fmt.Errorf("usage: %s", usage[command])
	}
	switch command {
	case "undo":
		if len(l.Undo) == 0 {
			return nil, errors.New("nothing to undo")
		}
		last := l.Undo[len(l.Undo)-1]
		l.Undo = l.Undo[:len(l.Undo)-1]
		l.Accounts = last.Before
		return []string{"undone " + last.Line}, nil
	case "history":
		if err := l.need(args[0]); err != nil {
			return nil, err
		}
		parts := []string{}
		for _, c := range l.Accounts[args[0]] {
			parts = append(parts, fmt.Sprintf("%+d", c))
		}
		return []string{args[0] + ": " + strings.Join(parts, ", ")}, nil
	case "report":
		if len(l.Accounts) == 0 {
			return []string{"(no accounts)"}, nil
		}
		lines, total := []string{}, 0
		for _, name := range l.Ranking() {
			lines = append(lines, fmt.Sprintf("%s %d", name, l.Balance(name)))
			total += l.Balance(name)
		}
		return append(lines, fmt.Sprintf("total %d", total)), nil
	}
	a, err := amount(args[len(args)-1])
	if err != nil {
		return nil, err
	}
	before := l.Snapshot()
	switch command {
	case "open":
		if _, ok := l.Accounts[args[0]]; ok {
			return nil, fmt.Errorf("account exists %s", args[0])
		}
		l.Accounts[args[0]] = []int{a}
	case "deposit":
		if err := l.need(args[0]); err != nil {
			return nil, err
		}
		l.Accounts[args[0]] = append(l.Accounts[args[0]], a)
	case "withdraw":
		if err := l.need(args[0]); err != nil {
			return nil, err
		}
		if l.Balance(args[0]) < a {
			return nil, fmt.Errorf("insufficient funds %s", args[0])
		}
		l.Accounts[args[0]] = append(l.Accounts[args[0]], -a)
	case "transfer":
		src, dst := args[0], args[1]
		if err := cmp.Or(l.need(src), l.need(dst)); err != nil {
			return nil, err
		}
		if src == dst {
			return nil, errors.New("same account")
		}
		if l.Balance(src) < a {
			return nil, fmt.Errorf("insufficient funds %s", src)
		}
		l.Accounts[src] = append(l.Accounts[src], -a)
		l.Accounts[dst] = append(l.Accounts[dst], a)
	}
	l.Undo = append(l.Undo, Step{strings.Join(words, " "), before})
	return nil, nil
}

func main() {
	l := &Ledger{Accounts: Accounts{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(l, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("accounts", len(l.Accounts))
}
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

**Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
<!-- /task -->
