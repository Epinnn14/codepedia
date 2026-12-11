---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Struct dan struct literal, method dengan receiver nilai dan pointer, fungsi konstruktor, field yang tidak diekspor, embedding alih-alih pewarisan, dan interface Stringer.
---

## Struct

Go tidak punya class. `struct` mengelompokkan field bernama; method dilekatkan pada tipe secara terpisah. Struct literal bisa menyebut nama field (`User{Name: "Ana"}`), dan field yang tidak disebut mendapat nilai nolnya. Struct adalah nilai: memberikannya menyalin semua field-nya.

<!-- diagram: class-instances -->

```go run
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
	fmt.Printf("%+v\n", u)
	u.Email = "ana@example.com"
	fmt.Println(u.Name, u.Email != "")
}
```
```output
{3 4} {10 4}
{Name:Ana Email: Age:31}
Ana true
```

## Method dan receiver

Method adalah fungsi dengan **receiver**: `func (p Point) Dist() float64`. Dengan receiver nilai, method menerima salinan; dengan **receiver pointer** (`func (a *Account) Deposit(n int)`), ia bisa mengubah aslinya. Go mengambil alamatnya untukmu ketika kamu memanggil method pointer pada sebuah variabel. Pegangan umum: jika ada method yang butuh receiver pointer, beri semua method tipe itu receiver pointer.

```go run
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
```
```output
5
Nina 75000
balance cannot be negative
```

- **Fungsi konstruktor** bernama `NewThing` adalah konvensi ketika pembuatan sebuah nilai butuh validasi atau persiapan; sering kali ia mengembalikan pointer.
- Field berhuruf kecil (`balance`) **tidak diekspor**: paket lain tidak bisa menyentuhnya, sehingga method yang menjaga aturannya. Di dalam paket yang sama (seperti di sini) field itu tetap terlihat.

## Embedding alih-alih pewarisan

Tidak ada `extends`. Sebuah struct bisa **menyematkan** (embed) tipe lain; field dan method tipe yang disematkan **dinaikkan** dan bisa dipakai seolah-olah dideklarasikan di struct luar. Ini komposisi, bukan pewarisan: tipe luar *memiliki* tipe dalam.

```go run
package main

import "fmt"

type Contact struct {
	Email string
}

func (c Contact) Notify(msg string) string {
	return "mail to " + c.Email + ": " + msg
}

type Customer struct {
	Name    string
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
```
```output
ana@example.com
mail to ana@example.com: order shipped
mail to sales@maju.id: new order
```

## Mencetak tipemu: Stringer

Jika sebuah tipe punya method `String() string`, `fmt` memakainya setiap kali nilainya dicetak. Inilah `toString` milik Go; ia bekerja berkat sebuah interface (`fmt.Stringer`), yang dibahas di pelajaran berikutnya.

```go run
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
	fmt.Printf("%v and %d\n", Money(500), Money(500))
}
```
```output
[30.0°C 37.0°C] Rp15000
Rp500 and 500
```

Method bisa dideklarasikan pada tipe apa pun yang kamu definisikan, bukan hanya struct: di sini pada `float64` dan `int`. `%d` tetap mencetak angka mentahnya.

<!-- quiz -->
1. Apa yang dilakukan `q := p` ketika `p` adalah struct?
   - [ ] Kedua nama berbagi satu struct
   - [x] Menyalin semua field
   - [ ] Error kompilasi
   > Struct adalah nilai.
2. Kapan method butuh receiver pointer?
   - [x] Ketika ia mengubah receiver-nya
   - [ ] Tidak pernah
   - [ ] Hanya untuk method yang diekspor
   > Receiver nilai bekerja pada salinan.
3. Bagaimana Go memakai ulang field dan method tipe lain?
   - [ ] `extends`
   - [x] Menyematkan tipe itu di sebuah struct
   - [ ] Menyalin kodenya
   > Anggota yang disematkan dinaikkan.
4. Apa yang membuat `fmt.Println(x)` memakai teks buatanmu untuk `x`?
   - [x] Method `String() string`
   - [ ] Tag `print`
   - [ ] Field yang diekspor
   > Itu memenuhi `fmt.Stringer`.
<!-- /quiz -->
