---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: var dan :=, nilai nol, tipe-tipe dasar, konstanta dan iota, konversi eksplisit, serta strconv untuk mengubah teks menjadi angka.
---

## Mendeklarasikan variabel

`var nama tipe = nilai` mendeklarasikan variabel. Di dalam fungsi, bentuk pendek `nama := nilai` lebih umum: tipenya disimpulkan dari nilainya. Variabel yang dideklarasikan tanpa nilai mendapat **nilai nol** dari tipenya: `0`, `""`, `false`, atau `nil` untuk pointer, slice, map, dan sejenisnya. Tidak ada keadaan "belum diinisialisasi".

```go run
package main

import "fmt"

func main() {
	var city string = "Bandung"
	count := 3 // inferred int
	var price float64
	var ok bool
	var name string
	count = count + 1
	fmt.Println(city, count, price, ok, len(name))
	a, b := 1, 2
	a, b = b, a // swap
	fmt.Println(a, b)
}
```
```output
Bandung 4 0 false 0
2 1
```

## Tipe-tipe dasar

| Tipe | Isi |
| --- | --- |
| `int`, `int8` … `int64` | bilangan bulat bertanda (`int` 64 bit di mesin modern) |
| `uint`, `uint8` (`byte`) … `uint64` | bilangan bulat tanpa tanda |
| `float64`, `float32` | bilangan dengan pecahan |
| `string` | teks, sebagai byte UTF-8 |
| `rune` | satu code point Unicode (sebuah `int32`) |
| `bool` | `true` atau `false` |

`%T` di `fmt.Printf` mencetak tipe sebuah nilai, dan `%v` nilainya.

```go run
package main

import "fmt"

func main() {
	age := 25
	price := 4.5
	initial := 'S'
	var small int8 = 127
	fmt.Printf("%v %T\n", age, age)
	fmt.Printf("%v %T\n", price, price)
	fmt.Printf("%v %c %T\n", initial, initial, initial)
	small++
	fmt.Println(small) // wraps around
}
```
```output
25 int
4.5 float64
83 S int32
-128
```

`int8` menampung -128 sampai 127; menambah satu pada 127 diam-diam berputar menjadi -128. Pilih `int` kecuali ada alasan untuk ukuran tetap.

## Konstanta dan iota

Nilai `const` ditetapkan saat kompilasi. Konstanta tanpa tipe seperti `const Pi = 3.14159` cocok di mana pun ia dipakai. Di dalam blok `const`, `iota` menghitung 0, 1, 2 …, cara yang biasa untuk membuat enumerasi.

```go run
package main

import "fmt"

type Weekday int

const (
	Sunday Weekday = iota
	Monday
	Tuesday
)

const (
	KB = 1 << (10 * (iota + 1))
	MB
	GB
)

func main() {
	const taxRate = 0.11
	fmt.Println(Sunday, Monday, Tuesday)
	fmt.Println(KB, MB, GB)
	fmt.Println(150000 * taxRate)
}
```
```output
0 1 2
1024 1048576 1073741824
16500
```

## Konversi

Go tidak pernah mengonversi antartipe secara diam-diam, bahkan dari `int` ke `float64`. Tulis konversinya sebagai `T(nilai)`. Mengonversi float menjadi bilangan bulat memotong pecahannya.

```go run
package main

import "fmt"

func main() {
	items := 3
	price := 12500.0
	total := price * float64(items)
	f := 7.9
	fmt.Println(total, int(f), float64(7)/2)
}
```
```output
37500 7 3.5
```

Lupa menulis konversi adalah error kompilasi yang menyebut kedua tipenya:

```go run
package main

import "fmt"

func main() {
	items := 3
	price := 12500.0
	fmt.Println(price * items)
}
```
```output
main.go:8:14: invalid operation: price * items (mismatched types float64 and int)
```

## Teks menjadi angka: strconv

Mengonversi `string` menjadi angka bisa gagal, jadi `strconv.Atoi` dan `strconv.ParseFloat` mengembalikan **dua** nilai: angkanya dan sebuah `error`. Periksa error-nya sebelum memakai angkanya; pelajaran 13 membahas error secara mendalam.

```go run
package main

import (
	"fmt"
	"strconv"
)

func main() {
	n, err := strconv.Atoi("42")
	fmt.Println(n+1, err)

	_, err = strconv.Atoi("4x2")
	fmt.Println(err)

	x, _ := strconv.ParseFloat("3.5", 64)
	s := strconv.Itoa(99) + "!"
	fmt.Println(x*2, s, fmt.Sprint(12.5))
}
```
```output
43 <nil>
strconv.Atoi: parsing "4x2": invalid syntax
7 99! 12.5
```

Identifier kosong `_` membuang nilai yang tidak kamu butuhkan, sehingga aturan "variabel tidak dipakai" tetap terpenuhi.

<!-- quiz -->
1. Nilai apa yang disimpan `var n int` sebelum ada penugasan?
   - [ ] Tidak ada, belum diinisialisasi
   - [x] `0`, nilai nol
   - [ ] `nil`
   > Setiap tipe punya nilai nol.
2. Mana yang terkompilasi: `price * items` dengan `price float64` dan `items int`?
   - [ ] Apa adanya
   - [x] `price * float64(items)`
   - [ ] Keduanya tidak
   > Go tidak punya konversi angka implisit.
3. Apa yang dikembalikan `strconv.Atoi`?
   - [ ] Sebuah int
   - [x] Sebuah int dan sebuah error
   - [ ] Sebuah string
   > Periksa error-nya sebelum memercayai angkanya.
4. Apa yang dilakukan `iota` di blok `const`?
   - [x] Menghitung 0, 1, 2 … untuk setiap konstanta
   - [ ] Menghasilkan angka acak
   - [ ] Menandai konstanta sebagai privat
   > Setiap baris blok mengulang ekspresi terakhir dengan iota berikutnya.
<!-- /quiz -->
