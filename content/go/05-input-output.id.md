---
title: Input dan output
level: beginner
minutes: 20
summary: Verb dan lebar Printf, membaca baris dengan bufio.Scanner, membaca kata dengan fmt.Scan, mengurai angka dengan aman, dan menulis ke standard error.
---

## Mencetak dengan verb format

`fmt.Println` untuk output cepat. `fmt.Printf` menerima string format berisi **verb**: `%d` bilangan bulat, `%f` float (`%.2f` dua desimal), `%s` string, `%q` string berkutip, `%v` nilai apa pun, `%+v` struct beserta nama field-nya, `%t` boolean, `%%` tanda persen. Lebar mengisi nilai: `%8s` rata kanan dalam 8 karakter dan `%-8s` rata kiri. `Printf` tidak menambah baris baru; akhiri format dengan `\n`.

```go run
package main

import "fmt"

type Item struct {
	Name  string
	Price int
}

func main() {
	items := []Item{{"Coffee", 18000}, {"Croissant", 22500}, {"Water", 5000}}
	total := 0
	for _, it := range items {
		fmt.Printf("%-10s%8d\n", it.Name, it.Price)
		total += it.Price
	}
	fmt.Printf("%-10s%8d\n", "Total", total)
	fmt.Printf("%.1f%% tax, %v, %+v\n", 11.0, items[0], items[0])
}
```
```output
Coffee       18000
Croissant    22500
Water         5000
Total        45500
11.0% tax, {Coffee 18000}, {Name:Coffee Price:18000}
```

## Membaca baris: bufio.Scanner

Program membaca standard input (`os.Stdin`); di halaman ini itu adalah kotak di bawah editor. `bufio.Scanner` membacanya satu baris setiap kali: `Scan()` mengembalikan `false` di akhir, dan `Text()` memberikan barisnya tanpa karakter baris baru. Loop ini adalah cara standar memproses input sepanjang apa pun.

```go run stdin="hello world\n\nGo is  fun\n"
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	scanner := bufio.NewScanner(os.Stdin)
	lineNo := 0
	for scanner.Scan() {
		lineNo++
		line := scanner.Text()
		fmt.Printf("%d: %s (%d words)\n", lineNo, strings.ToUpper(line), len(strings.Fields(line)))
	}
}
```
```output
1: HELLO WORLD (2 words)
2:  (0 words)
3: GO IS  FUN (3 words)
```

## Membaca kata dan angka: fmt.Scan

`fmt.Scan(&a, &b)` membaca nilai yang dipisah spasi langsung ke dalam variabel bertipe tepat. `&` mengoper alamat variabel agar `Scan` bisa mengisinya (pointer dibahas di pelajaran 17). Ia mengembalikan berapa nilai yang dibaca dan sebuah error, misalnya di akhir input atau ketika teksnya bukan angka.

```go run stdin="Sari 24\n4 8 15\n16 23\n"
package main

import "fmt"

func main() {
	var name string
	var age int
	fmt.Scan(&name, &age)
	fmt.Printf("Hi %s, next year you will be %d\n", name, age+1)

	sum, count := 0, 0
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		sum += n
		count++
	}
	fmt.Println(count, "numbers, sum", sum)
}
```
```output
Hi Sari, next year you will be 25
5 numbers, sum 66
```

Loop `for { … }` berjalan sampai `break`; `fmt.Scan` menghentikannya dengan error di akhir input. `fmt.Scan` praktis untuk angka; untuk baris utuh, utamakan `bufio.Scanner`.

## Mengurai baris dengan aman

Pola yang umum menggabungkan keduanya: pindai baris, pecah dengan `strings.Fields`, lalu konversi setiap field dengan `strconv`, sambil memeriksa setiap error. Input yang salah lalu menghasilkan pesan yang jelas, bukan hasil yang keliru.

```go run stdin="Sari 85 92 78\nBudi 70 x\nCici 100\n"
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fields := strings.Fields(sc.Text())
		if len(fields) == 0 {
			continue
		}
		name, total := fields[0], 0
		ok := true
		for _, f := range fields[1:] {
			n, err := strconv.Atoi(f)
			if err != nil {
				fmt.Fprintf(os.Stderr, "skipping %s: %q is not a score\n", name, f)
				ok = false
				break
			}
			total += n
		}
		if ok {
			fmt.Printf("%s: %.1f\n", name, float64(total)/float64(len(fields)-1))
		}
	}
}
```
```output
Sari: 85.0
Cici: 100.0
skipping Budi: "x" is not a score
```

`fmt.Fprintf(os.Stderr, …)` menulis ke **standard error**, aliran untuk pesan diagnostik. Di terminal kedua aliran muncul bersama; ketika output dialihkan ke file, error tetap sampai ke layar. Di sini error ditampilkan setelah output normal.

<!-- quiz -->
1. Verb mana yang mencetak float dengan dua desimal?
   - [ ] `%2f`
   - [x] `%.2f`
   - [ ] `%d`
   > Angka setelah titik adalah presisinya.
2. Kapan `scanner.Scan()` mengembalikan `false`?
   - [ ] Di baris kosong
   - [x] Di akhir input (atau saat error)
   - [ ] Setelah 100 baris
   > Baris kosong dikembalikan sebagai `""`.
3. Mengapa `fmt.Scan(&n)` butuh `&`?
   - [ ] Itu salah ketik
   - [x] Scan butuh alamat variabel untuk menyimpan nilainya
   - [ ] Untuk mengubah n menjadi string
   > Go mengoper salinan; pointer memungkinkan fungsi menulis balik.
4. Ke mana pesan diagnostik sebaiknya dikirim?
   - [ ] `os.Stdout`
   - [x] `os.Stderr`
   - [ ] Komentar
   > Standard error tetap terlihat ketika output dialihkan.
<!-- /quiz -->
