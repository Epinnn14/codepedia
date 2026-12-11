---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Paket testing, file _test.go, tes berbasis tabel dengan t.Run, go test, benchmark dan example, go vet, serta debugging dengan log dan Delve.
---

## Tes sudah bawaan

Go menyertakan test runner. Tes berada di samping kodenya dalam file berakhiran `_test.go`; sebuah tes adalah fungsi `func TestXxx(t *testing.T)`. `go test ./...` mengompilasi dan menjalankan semuanya. `t.Errorf` mencatat kegagalan lalu lanjut; `t.Fatalf` menghentikan tes itu.

```go
// slug.go
package slug

import (
	"regexp"
	"strings"
)

var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

func Make(title string) string {
	s := nonAlnum.ReplaceAllString(strings.ToLower(title), "-")
	return strings.Trim(s, "-")
}
```

```go
// slug_test.go
package slug

import "testing"

func TestMake(t *testing.T) {
	tests := []struct {
		name, in, want string
	}{
		{"simple", "Hello World", "hello-world"},
		{"punctuation", "Go 1.26: what's new?", "go-1-26-what-s-new"},
		{"only symbols", "!!!", ""},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := Make(tt.in); got != tt.want {
				t.Errorf("Make(%q) = %q, want %q", tt.in, got, tt.want)
			}
		})
	}
}
```

Gaya **berbasis tabel** ini adalah standar di Go: setiap kasus adalah satu baris data, dan `t.Run` memberi nama pada masing-masing sehingga `go test -run TestMake/punctuation` menjalankan satu kasus saja. Halaman ini tidak bisa menjalankan `go test`, jadi berikut ide yang sama sebagai program biasa yang bisa kamu jalankan:

```go run
package main

import (
	"fmt"
	"regexp"
	"strings"
)

var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

func Make(title string) string {
	return nonAlnum.ReplaceAllString(strings.ToLower(title), "-")
}

func main() {
	tests := []struct{ name, in, want string }{
		{"simple", "Hello World", "hello-world"},
		{"punctuation", "Go 1.26: what's new?", "go-1-26-what-s-new"},
		{"only symbols", "!!!", ""},
	}
	failed := 0
	for _, tt := range tests {
		if got := Make(tt.in); got != tt.want {
			failed++
			fmt.Printf("FAIL %s: Make(%q) = %q, want %q\n", tt.name, tt.in, got, tt.want)
		}
	}
	fmt.Printf("%d of %d passed\n", len(tests)-failed, len(tests))
}
```
```output
FAIL punctuation: Make("Go 1.26: what's new?") = "go-1-26-what-s-new-", want "go-1-26-what-s-new"
FAIL only symbols: Make("!!!") = "-", want ""
1 of 3 passed
```

Dua kasus gagal karena versi ini lupa memangkas tanda strip di ujung; `slug.go` sungguhan di atas menambahkan `strings.Trim(s, "-")`. Menulis kasusnya lebih dulu dan melihatnya gagal adalah cara cepat untuk yakin bahwa sebuah tes memang bisa menangkap bug-nya.

## Lebih banyak dari go test

- `go test -cover` melaporkan pernyataan mana yang dijalankan tes.
- **Benchmark** `func BenchmarkMake(b *testing.B)` dengan `for b.Loop() { … }` mengukur kecepatan: `go test -bench .`.
- **Example** `func ExampleMake()` dengan komentar `// Output:` adalah tes yang juga muncul di dokumentasi.
- **Fuzzing** `func FuzzMake(f *testing.F)` mengumpankan input acak untuk mencari crash.

```go
func BenchmarkMake(b *testing.B) {
	for b.Loop() {
		Make("Go 1.26: what's new?")
	}
}

func ExampleMake() {
	fmt.Println(Make("Hello, World!"))
	// Output: hello-world
}
```

## Merancang agar mudah diuji

Kode mudah diuji ketika inputnya eksplisit. Oper dependensinya ke dalam (sebuah `io.Reader` alih-alih nama file, `now time.Time` alih-alih memanggil `time.Now()` di dalam, interface alih-alih database konkret), sehingga tes bisa memberikan tiruan sederhana.

```go run
package main

import (
	"fmt"
	"time"
)

func Greeting(now time.Time) string {
	switch h := now.Hour(); {
	case h >= 5 && h < 12:
		return "Good morning"
	case h >= 12 && h < 18:
		return "Good afternoon"
	default:
		return "Good evening"
	}
}

func main() {
	for _, h := range []int{7, 12, 23} {
		fake := time.Date(2026, 8, 17, h, 0, 0, 0, time.UTC)
		fmt.Println(h, Greeting(fake))
	}
}
```
```output
7 Good morning
12 Good afternoon
23 Good evening
```

## Debugging

- `fmt.Printf("%+v\n", x)` atau `log.Printf` untuk pemeriksaan cepat; `%#v` mencetak sintaks Go.
- `go vet ./...` menemukan kode yang mencurigakan seperti verb `Printf` yang salah dan lock yang tersalin.
- `go test -race` dan `go run -race` menemukan data race.
- **Delve** (`dlv debug`, atau ekstensi Go di VS Code) memasang breakpoint dan menelusuri kode langkah demi langkah.

<!-- quiz -->
1. Di mana tes Go berada?
   - [ ] Hanya di folder tests terpisah
   - [x] Di file `_test.go` di samping kodenya
   - [ ] Di dalam main.go
   > `go test` menemukannya otomatis.
2. Apa perbedaan `t.Errorf` dan `t.Fatalf`?
   - [ ] Tidak ada
   - [x] Errorf mencatat kegagalan lalu lanjut; Fatalf juga menghentikan tes
   - [ ] Fatalf menjatuhkan program
   > Pakai Fatalf ketika pemeriksaan berikutnya tidak masuk akal.
3. Apa yang dideteksi `go test -race`?
   - [ ] Kode lambat
   - [x] Akses memori bersamaan tanpa sinkronisasi
   - [ ] Import yang tidak dipakai
   > Data race sulit ditemukan dengan cara lain.
4. Mengapa mengoper `now time.Time` ke dalam fungsi?
   - [ ] Lebih cepat
   - [x] Tes bisa memakai waktu tetap
   - [ ] time.Now sudah usang
   > Input yang eksplisit membuat kode mudah diuji.
<!-- /quiz -->
