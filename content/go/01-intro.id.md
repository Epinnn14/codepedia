---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa Go dibuat, bentuk setiap program Go, fmt.Println, cara compiler memperlakukan nama yang tidak dipakai, serta membaca error kompilasi dan panic.
---

## Apa itu Go

Go adalah bahasa terkompilasi dengan tipe statis yang dibuat di Google untuk membangun server, alat command-line, dan infrastruktur (Docker, Kubernetes, dan Terraform ditulis dengannya). Bahasa ini sengaja dibuat kecil: sedikit kata kunci, satu jenis perulangan, satu gaya format resmi, kompilasi cepat, garbage collection, dan konkurensi ringan yang menjadi bagian dari bahasanya.

Di halaman ini programmu dikompilasi oleh toolchain Go sungguhan yang dibangun untuk WebAssembly lalu dijalankan di browsermu. Waktu di dalam program berjalan di jam virtual, sehingga `time.Sleep` selesai seketika tetapi program tetap melihat durasi yang benar.

<!-- diagram: how-code-runs -->

## Program pertamamu

Setiap program Go dimulai di `package main`, di fungsi bernama `main`. Paket lain dibawa masuk dengan `import`; `fmt` memformat dan mencetak teks. `fmt.Println` mencetak argumennya dipisah spasi lalu mengakhiri baris.

```go run
package main

import "fmt"

func main() {
	fmt.Println("hello what can we build now?")
	fmt.Println("two", "values", 42, true)
}
```
```output
hello what can we build now?
two values 42 true
```

Nama yang diawali huruf kapital (`Println`) **diekspor** dari paketnya; nama berhuruf kecil bersifat privat bagi paket itu. Tidak ada titik koma di akhir baris: compiler menyisipkannya, itulah juga sebabnya `{` pembuka harus tetap di baris yang sama dengan `func main()`.

## Ketat terhadap nama yang tidak dipakai

Go menolak mengompilasi program yang mengimpor paket yang tidak dipakai atau mendeklarasikan variabel lokal yang tidak pernah dibaca. Awalnya terasa ketat, tetapi ini menjaga kode bebas dari sisa-sisa.

```go run
package main

import (
	"fmt"
	"strings"
)

func main() {
	total := 10
	fmt.Println("hello")
}
```
```output
main.go:5:2: "strings" imported and not used
main.go:9:2: declared and not used: total
```

Pesannya berbunyi `main.go:5:2: "strings" imported and not used`: file, baris, kolom, masalahnya. Hapus import itu dan pakai atau hapus `total`, maka kodenya terkompilasi.

## Komentar

Komentar `//` berlaku sampai akhir baris; `/* … */` bisa mencakup beberapa baris. Komentar tepat di atas sebuah deklarasi mendokumentasikannya, dan `go doc` menampilkannya.

## Error saat berjalan: panic

Beberapa kesalahan hanya bisa ditemukan ketika program berjalan, seperti membaca melewati ujung sebuah daftar. Go lalu **panic**: ia berhenti dan mencetak pesan serta baris (`main.go:9`) tempat kejadiannya. Output yang tercetak sebelum panic tetap ada.

```go run
package main

import "fmt"

// main prints the first three scores.
func main() {
	scores := []int{90, 85}
	fmt.Println("start")
	fmt.Println(scores[0], scores[1], scores[2]) /* only two exist */
}
```
```output
start
panic: runtime error: index out of range [2] with length 2

goroutine 1 [running]:
main.main()
	/work/main.go:9 +0x1f
```

## Menjalankan Go di komputermu

Pasang Go dari go.dev, lalu di sebuah folder kosong:

- `go mod init example.com/hello` membuat modul (sebuah proyek),
- simpan program sebagai `main.go` lalu jalankan `go run .`,
- `go build` menghasilkan satu file executable yang bisa kamu salin ke mesin lain,
- `gofmt -w .` (atau editormu saat menyimpan) memformat kode dengan satu cara standar.

<!-- quiz -->
1. Di mana setiap program Go mulai berjalan?
   - [ ] Di baris pertama file
   - [x] Di `func main()` dari `package main`
   - [ ] Di `init.go`
   > `main` di paket `main` adalah titik masuk.
2. Apa yang terjadi jika kamu mengimpor paket dan tidak pernah memakainya?
   - [ ] Peringatan
   - [x] Error kompilasi
   - [ ] Tidak ada
   > Import dan variabel lokal yang tidak dipakai adalah error di Go.
3. Mengapa `fmt.Println` ditulis dengan P kapital?
   - [ ] Hanya gaya
   - [x] Nama berhuruf kapital diekspor dari paketnya
   - [ ] Itu konstanta
   > Nama berhuruf kecil tetap privat bagi paketnya.
4. Apa itu panic?
   - [ ] Error kompilasi
   - [x] Kegagalan saat berjalan yang menghentikan program
   - [ ] Peringatan dari gofmt
   > Output yang tercetak sebelumnya tetap terlihat.
<!-- /quiz -->
