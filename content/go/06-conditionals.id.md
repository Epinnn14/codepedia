---
title: Percabangan
level: beginner
minutes: 20
summary: if dengan pernyataan pendek, else if, switch tanpa fallthrough, switch true untuk rentang, dan memeriksa error dengan if.
---

## if dan else

Kondisinya tidak butuh tanda kurung tetapi kurung kurawal wajib, dan `else` harus berada di baris yang sama dengan kurung kurawal penutup. Kondisinya harus berupa `bool`.

```go run
package main

import "fmt"

func grade(score int) string {
	if score >= 85 {
		return "A"
	} else if score >= 70 {
		return "B"
	} else if score >= 55 {
		return "C"
	}
	return "D"
}

func main() {
	for _, s := range []int{92, 70, 54} {
		fmt.Println(s, grade(s))
	}
}
```
```output
92 A
70 B
54 D
```

## if dengan pernyataan pendek

`if v := hitung(); v > 10 { … }` menjalankan sebuah pernyataan lebih dulu; `v` hanya ada di dalam `if` dan cabang `else`-nya. Begitulah kode Go memeriksa error: panggil, lalu uji error-nya, dalam satu baris, tanpa variabelnya bocor ke bagian fungsi lainnya.

```go run
package main

import (
	"fmt"
	"strconv"
)

func main() {
	for _, text := range []string{"17", "4x", "250"} {
		if n, err := strconv.Atoi(text); err != nil {
			fmt.Println(text, "is not a number")
		} else if n > 100 {
			fmt.Println(n, "is too big")
		} else {
			fmt.Println(n, "is fine")
		}
	}
}
```
```output
17 is fine
4x is not a number
250 is too big
```

## switch

`switch` membandingkan sebuah nilai dengan case dari atas ke bawah. Tidak seperti C atau Java, setiap case **berhenti dengan sendirinya**: tidak ada `break` yang bisa terlupa. Sebuah case bisa mendaftar beberapa nilai, dan `fallthrough` sengaja melanjutkan ke case berikutnya (jarang dibutuhkan).

```go run
package main

import "fmt"

func kind(day string) string {
	switch day {
	case "Saturday", "Sunday":
		return "weekend"
	case "Friday":
		return "almost weekend"
	default:
		return "weekday"
	}
}

func main() {
	for _, d := range []string{"Monday", "Friday", "Sunday"} {
		fmt.Println(d, kind(d))
	}
}
```
```output
Monday weekday
Friday almost weekend
Sunday weekend
```

## switch tanpa nilai

`switch { case kondisi: … }` memeriksa setiap kondisi bergiliran; ia lebih mudah dibaca daripada rangkaian `if`/`else if` yang panjang untuk rentang. Seperti `if`, sebuah `switch` bisa diawali pernyataan pendek.

```go run
package main

import "fmt"

func bmiClass(weight, height float64) string {
	switch bmi := weight / (height * height); {
	case bmi < 18.5:
		return fmt.Sprintf("%.1f underweight", bmi)
	case bmi < 25:
		return fmt.Sprintf("%.1f normal", bmi)
	case bmi < 30:
		return fmt.Sprintf("%.1f overweight", bmi)
	default:
		return fmt.Sprintf("%.1f obese", bmi)
	}
}

func main() {
	fmt.Println(bmiClass(50, 1.70))
	fmt.Println(bmiClass(65, 1.70))
	fmt.Println(bmiClass(95, 1.70))
}
```
```output
17.3 underweight
22.5 normal
32.9 obese
```

## Guard clause

Gaya Go lebih suka menangani kasus khusus lebih dulu dan kembali lebih awal, agar jalur normal tetap tanpa indentasi di sebelah kiri. Kamu akan melihat `if err != nil { return … }` di mana-mana.

```go run
package main

import (
	"errors"
	"fmt"
)

func withdraw(balance, amount int) (int, error) {
	if amount <= 0 {
		return balance, errors.New("amount must be positive")
	}
	if amount > balance {
		return balance, fmt.Errorf("only %d available", balance)
	}
	return balance - amount, nil
}

func main() {
	for _, amt := range []int{30, -5, 500} {
		left, err := withdraw(100, amt)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Println("left:", left)
	}
}
```
```output
left: 70
error: amount must be positive
error: only 100 available
```

<!-- quiz -->
1. Di mana `v` ada pada `if v := f(); v > 0 { … } else { … }`?
   - [ ] Di seluruh fungsi
   - [x] Hanya di blok if dan else
   - [ ] Hanya di blok if
   > Variabel pernyataan pendek bercakupan di rangkaian if/else.
2. Apakah case `switch` di Go jatuh ke case berikutnya?
   - [ ] Ya, kecuali kamu menulis break
   - [x] Tidak, hanya dengan `fallthrough`
   - [ ] Hanya untuk string
   > Setiap case berakhir dengan sendirinya.
3. Bagaimana mencocokkan dua nilai dalam satu case?
   - [ ] `case "a" || "b":`
   - [x] `case "a", "b":`
   - [ ] Dua case tanpa isi
   > Daftar nilainya dipisah koma.
4. Apa yang idiomatik setelah pemanggilan yang mengembalikan error?
   - [x] `if err != nil { return … }`
   - [ ] Abaikan
   - [ ] `try { … }`
   > Tangani kegagalannya lebih dulu, lalu lanjutkan jalur normal.
<!-- /quiz -->
