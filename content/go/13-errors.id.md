---
title: Error dan exception
level: intermediate
minutes: 25
summary: Error sebagai nilai biasa, errors.New dan fmt.Errorf, membungkus dengan %w, errors.Is dan errors.As, tipe error buatan sendiri, serta panic dan recover untuk hal yang benar-benar luar biasa.
---

## Error adalah nilai

Go tidak punya exception untuk kegagalan biasa. Fungsi yang bisa gagal mengembalikan `error` sebagai hasil terakhirnya; `nil` berarti berhasil. Pemanggil langsung memeriksanya. Ini membuat setiap titik kegagalan terlihat di kode, dengan harga baris-baris `if err != nil` yang sudah akrab.

<!-- diagram: exception-flow -->

```go run
package main

import (
	"errors"
	"fmt"
	"strconv"
)

func parseAge(text string) (int, error) {
	n, err := strconv.Atoi(text)
	if err != nil {
		return 0, fmt.Errorf("age %q: %w", text, err)
	}
	if n < 0 || n > 150 {
		return 0, errors.New("age out of range")
	}
	return n, nil
}

func main() {
	for _, t := range []string{"42", "abc", "200"} {
		age, err := parseAge(t)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Println("age", age)
	}
}
```
```output
age 42
error: age "abc": strconv.Atoi: parsing "abc": invalid syntax
error: age out of range
```

## Membungkus, errors.Is, dan errors.As

`fmt.Errorf("konteks: %w", err)` **membungkus** sebuah error: pesannya mendapat konteks sementara error aslinya tetap di dalam. `errors.Is(err, target)` menelusuri pembungkusnya untuk mencari nilai error tertentu (sebuah **sentinel** seperti `fs.ErrNotExist`), dan `errors.As(err, &target)` mencari error bertipe tertentu lalu mengisi `target` dengannya.

```go run
package main

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
)

var ErrEmpty = errors.New("config is empty")

func loadConfig(path string) ([]byte, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return nil, fmt.Errorf("load config: %w", err)
	}
	if len(data) == 0 {
		return nil, ErrEmpty
	}
	return data, nil
}

func main() {
	_, err := loadConfig("settings.json")
	fmt.Println(err)
	fmt.Println(errors.Is(err, fs.ErrNotExist), errors.Is(err, ErrEmpty))

	var pathErr *fs.PathError
	if errors.As(err, &pathErr) {
		fmt.Println("operation:", pathErr.Op, "path:", pathErr.Path)
	}
}
```
```output
load config: open settings.json: No such file or directory
true false
operation: open path: settings.json
```

Jangan pernah membandingkan **pesan** error sebagai string; bandingkan dengan `errors.Is` atau periksa dengan `errors.As`, yang tetap bekerja ketika seseorang menambah konteks.

## Tipe error buatan sendiri

Tipe apa pun yang punya method `Error() string` adalah `error`. Sebuah struct memungkinkan error membawa data yang bisa dipakai pemanggil, seperti field mana yang gagal.

```go run
package main

import (
	"errors"
	"fmt"
)

type ValidationError struct {
	Field string
	Msg   string
}

func (e *ValidationError) Error() string {
	return e.Field + ": " + e.Msg
}

type Signup struct {
	Email string
	Age   int
}

func validate(s Signup) error {
	if s.Email == "" {
		return &ValidationError{"email", "is required"}
	}
	if s.Age < 13 {
		return &ValidationError{"age", fmt.Sprintf("must be at least 13, got %d", s.Age)}
	}
	return nil
}

func main() {
	for _, s := range []Signup{{"ana@example.com", 20}, {"", 30}, {"b@example.com", 9}} {
		err := validate(s)
		var ve *ValidationError
		switch {
		case err == nil:
			fmt.Println("ok", s.Email)
		case errors.As(err, &ve):
			fmt.Printf("invalid %s (%v)\n", ve.Field, err)
		}
	}
}
```
```output
ok ana@example.com
invalid email (email: is required)
invalid age (age: must be at least 13, got 9)
```

## panic dan recover

`panic` ditujukan untuk situasi yang seharusnya tidak pernah terjadi (bug pemrograman, invarian yang rusak), bukan untuk kegagalan yang diperkirakan. Ia membongkar stack sambil menjalankan pemanggilan yang di-defer. Fungsi yang di-defer bisa memanggil `recover()` untuk menghentikan panic dan mengubahnya menjadi error, yang dipakai server agar satu request yang buruk tidak menjatuhkan seluruh program.

```go run
package main

import "fmt"

func safeDivide(a, b int) (result int, err error) {
	defer func() {
		if r := recover(); r != nil {
			err = fmt.Errorf("recovered: %v", r)
		}
	}()
	return a / b, nil
}

func main() {
	fmt.Println(safeDivide(10, 2))
	fmt.Println(safeDivide(1, 0))
	fmt.Println("still running")
}
```
```output
5 <nil>
0 recovered: runtime error: integer divide by zero
still running
```

Hasil bernama `err` memungkinkan fungsi yang di-defer mengubah apa yang dikembalikan `safeDivide`. Pakai pola ini di batas-batas (handler request, worker); di dalam kode biasa, kembalikan error.

<!-- quiz -->
1. Bagaimana fungsi Go biasanya melaporkan kegagalan?
   - [ ] Dengan melempar exception
   - [x] Dengan mengembalikan `error` sebagai hasil terakhir
   - [ ] Dengan mencetak pesan
   > `nil` berarti berhasil.
2. Apa yang dilakukan `%w` di `fmt.Errorf`?
   - [ ] Mencetak peringatan
   - [x] Membungkus error agar `errors.Is`/`As` tetap bisa menemukannya
   - [ ] Memformat lebar
   > `%v` hanya menyalin teksnya.
3. Bagaimana sebaiknya memeriksa "file tidak ditemukan"?
   - [ ] `strings.Contains(err.Error(), "no such file")`
   - [x] `errors.Is(err, fs.ErrNotExist)`
   - [ ] `err == "not found"`
   > Pesan bisa berubah; nilai sentinel tidak.
4. Kapan `panic` tepat dipakai?
   - [ ] Untuk input pengguna yang salah
   - [x] Untuk bug dan invarian rusak yang seharusnya tidak pernah terjadi
   - [ ] Untuk setiap error
   > Kegagalan yang diperkirakan dikembalikan sebagai error.
<!-- /quiz -->
