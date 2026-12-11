---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Mengapa `Deposit` memakai receiver pointer `(a *Account)`?
   - [ ] Pointer lebih cepat
   - [x] Agar ia mengubah rekening pemanggil, bukan salinannya
   - [ ] Diwajibkan untuk method
   > Receiver nilai bekerja pada salinan.
2. Bagaimana Go memakai ulang perilaku antartipe?
   - [ ] Pewarisan dengan extends
   - [x] Embedding dan interface
   - [ ] Makro
   > Komposisi alih-alih pewarisan.
3. Apa konvensi untuk konstruktor?
   - [x] Fungsi bernama `NewThing`
   - [ ] Method bernama `init`
   - [ ] Kata kunci `constructor`
   > Ia bisa memvalidasi dan mengembalikan error.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Implementasikan `type Account struct` dengan saldo yang tidak diekspor dan method `Deposit(n int) error`, `Withdraw(n int) error` (error `amount must be positive` untuk `n <= 0` dan `insufficient funds`), serta `Balance() int`. Input: nama pemilik, lalu baris `d n` / `w n`. Cetak `pemilik: saldo` setelah setiap perintah, atau `error: <pesan>`.

```go starter
package main

import "fmt"

type Account struct {
	Owner string
	// tulis kodemu di sini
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
		fmt.Printf("%s: %d\n", acc.Owner, acc.Balance())
	}
}
```

```go solution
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
		fmt.Printf("%s: %d\n", acc.Owner, acc.Balance())
	}
}
```

```tests
in:
Nina
d 100
w 30
out:
Nina: 100
Nina: 70
---
in:
Budi
w 5
d -1
d 5
w 5
out:
error: insufficient funds
error: amount must be positive
Budi: 5
Budi: 0
---
in:
X
d 0
out:
error: amount must be positive
```

<!-- explain -->
**Teori.** Receiver pointer memungkinkan method mengubah rekening itu sendiri. Field `balance` berhuruf kecil tidak bisa disentuh dari paket lain, sehingga method adalah satu-satunya jalan masuk dan merekalah yang menegakkan aturannya.

**Praktik.** Error sentinel (`ErrAmount`, `ErrFunds`) memungkinkan pemanggil memeriksa dengan `errors.Is`. Validasi nominal sebelum saldo agar pesannya mengikuti urutan yang disebutkan.
<!-- /task -->

<!-- task -->
## Karyawan dan gaji

Definisikan `type Payer interface { Pay() int; Name() string }` dengan tipe `Salaried{name, monthly}` dan `Hourly{name, rate, hours}` dengan jam di atas 160 dibayar 1,5×. Sematkan struct `Person{Name}` di keduanya untuk menyediakan `Name()`. Barisnya `s nama bulanan` atau `h nama tarif jam`; cetak `nama: gaji` per baris dan `total: <jumlah>`.

```go starter
package main

import "fmt"

type Payer interface {
	Pay() int
	Name() string
}

// tulis kodemu di sini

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
```

```go solution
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
		fmt.Printf("%s: %d\n", p.Name(), p.Pay())
		total += p.Pay()
	}
	fmt.Println("total:", total)
}
```

```tests
in:
s Ana 8000000
h Budi 50000 100
out:
Ana: 8000000
Budi: 5000000
total: 13000000
---
in:
h Cici 40000 170
out:
Cici: 7000000
total: 7000000
---
in:
s A 1
s B 2
h C 10 160
out:
A: 1
B: 2
C: 1600
total: 1603
```

<!-- explain -->
**Teori.** Kedua tipe memenuhi `Payer` secara implisit: `Pay` milik mereka sendiri dan `Name` dinaikkan dari `Person` yang disematkan. `[]Payer` menampung keduanya, dan setiap pemanggilan menjalankan method yang tepat.

**Praktik.** Baca nilai `hours` tambahan hanya untuk baris hourly. Hitung lembur dengan `max(0, hours-160)` dan kalikan dengan `3/2` setelah tarif agar pembagian bilangan bulat tidak kehilangan setengahnya.
<!-- /task -->
