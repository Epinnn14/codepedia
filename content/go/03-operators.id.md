---
title: Operator dan ekspresi
level: beginner
minutes: 15
summary: Aritmetika dan pembagian bilangan bulat, overflow, perbandingan, &&, ||, dan !, mengapa Go tidak punya operator ternary, operator bit, dan ++ sebagai pernyataan.
---

## Aritmetika

`+ - * / %` bekerja seperti yang diharapkan, dengan satu aturan yang perlu diingat: membagi dua bilangan bulat menghasilkan bilangan bulat (pecahannya dibuang ke arah nol). Jadikan salah satu sisi float untuk mendapat pecahan. `%` adalah sisa bagi dan mengikuti tanda sisi kiri. Pembagian bilangan bulat dengan konstanta nol tidak terkompilasi; dengan variabel bernilai nol, ia panic.

```go run
package main

import (
	"fmt"
	"math"
)

func main() {
	a, b := 17, 5
	fmt.Println(a+b, a-b, a*b, a/b, a%b)
	fmt.Println(float64(a)/float64(b), -17/5, -17%5)
	fmt.Println(math.Pow(2, 10), math.Sqrt(2), math.MaxInt64)
	fmt.Println(0.1 + 0.2)
}
```
```output
22 12 85 3 2
3.4 -3 -2
1024 1.4142135623730951 9223372036854775807
0.3
```

Baris terakhir mencetak `0.3` karena Go menghitung ekspresi konstan secara tepat saat kompilasi. Dengan variabel, pembulatan floating-point yang biasa muncul, seperti yang ditunjukkan contoh berikutnya.

## Perbandingan dan logika

`== != < <= > >=` membandingkan nilai dengan tipe yang **sama**. `&&` dan `||` hanya menghitung sisi kanan jika perlu, dan hanya bekerja pada `bool`: tidak ada `0` atau `""` yang dianggap "truthy" di Go, sehingga `if count {}` tidak terkompilasi; tulis `if count > 0 {}`.

```go run
package main

import "fmt"

func main() {
	x, y := 0.1, 0.2
	fmt.Println(x+y, x+y == 0.3)

	score := 72
	passed := score >= 70
	fmt.Println(passed, score == 72, score != 70, !passed)
	fmt.Println(score > 0 && score <= 100, score < 0 || score > 100)
	fmt.Println("apple" < "banana", "Zebra" < "apple")
}
```
```output
0.30000000000000004 false
true true true false
true false
true true
```

## Tidak ada operator ternary

Go tidak punya `kondisi ? a : b`. Pakai `if` yang memberi nilai, yang lebih panjang tetapi tidak mungkin disusun bertingkat menjadi sesuatu yang sulit dibaca.

```go run
package main

import "fmt"

func main() {
	items := 1
	label := "items"
	if items == 1 {
		label = "item"
	}
	fmt.Println(items, label)
}
```
```output
1 item
```

## Increment dan penugasan gabungan

`x += 5`, `x *= 2`, `x %= 3`, dan sejenisnya memperbarui variabel. `x++` dan `x--` ada, tetapi keduanya **pernyataan**, bukan ekspresi: `y := x++` tidak terkompilasi, dan tidak ada `++x`.

## Operator bit

`&` (and), `|` (or), `^` (xor), `&^` (and not), `<<` dan `>>` (geser) bekerja pada bilangan bulat. Operator ini umum untuk flag dan izin.

```go run
package main

import "fmt"

const (
	Read  = 1 << iota // 1
	Write             // 2
	Exec              // 4
)

func main() {
	total := 10
	total += 5
	total *= 2
	total++
	fmt.Println(total)

	perm := Read | Write
	fmt.Println(perm, perm&Write != 0, perm&Exec != 0)
	perm &^= Write
	fmt.Printf("%03b\n", perm)
}
```
```output
31
3 true false
001
```

<!-- quiz -->
1. Berapa `7 / 2` jika keduanya `int`?
   - [ ] 3,5
   - [x] 3
   - [ ] 4
   > Pembagian bilangan bulat membuang pecahannya.
2. Apakah `if count { … }` terkompilasi ketika `count` bertipe `int`?
   - [ ] Ya, 0 bernilai false
   - [x] Tidak, kondisi harus `bool`
   - [ ] Hanya di Go 1.22+
   > Tulis `count > 0`.
3. Bagaimana memilih di antara dua nilai di Go?
   - [ ] `cond ? a : b`
   - [x] Pernyataan `if` yang memberi nilai
   - [ ] `a or b`
   > Tidak ada operator ternary.
4. Mana yang merupakan Go yang sah?
   - [ ] `y := x++`
   - [x] `x++`
   - [ ] `++x`
   > `++` adalah pernyataan di barisnya sendiri.
<!-- /quiz -->
