---
title: Catatan Tugas dalam Go
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`**, sebuah struct dengan tag JSON, menyimpan satu tugas; method `Line`-nya menampilkannya sebagai satu baris.
2. **`TaskList`** memiliki semua tugas dalam map dengan kunci id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; method-nya mengembalikan nilai dan sebuah `error` (berupa `*TaskError`).
3. **`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. `switch`-nya adalah satu-satunya tempat yang mengenal nama-nama perintah.
4. **`main()`** memindai standard input baris demi baris, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `*TaskError` (ditemukan dengan `errors.As`) menjadi baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `fmt.Println`, komentar paket di bagian atas | [Pengenalan dan program pertama](#/go/intro) |
| deklarasi `:=`, nilai nol seperti `priority := "normal"` | [Variabel, nilai, dan tipe](#/go/variables) |
| persentase yang dibulatkan di `Stats`, `==` dan `&&` | [Operator dan ekspresi](#/go/operators) |
| `strings.Fields`, `Join`, `TrimPrefix`, `fmt.Sprintf("%3d …")` | [String dan teks](#/go/strings) |
| membaca `os.Stdin` dengan `bufio.Scanner` | [Input dan output](#/go/input-output) |
| `switch` di `run()` dan di `Add` | [Percabangan](#/go/conditionals) |
| `for … range` atas kata, tugas, dan tag | [Perulangan](#/go/loops) |
| fungsi dengan beberapa hasil seperti `(*Task, error)` | [Fungsi](#/go/functions) |
| slice berisi kata dan tugas, `slices.SortFunc`, `slices.DeleteFunc` | [List, array, dan tuple](#/go/collections) |
| `map[int]*Task` dengan kunci id, hitungan tag, lookup comma-ok | [Map, dictionary, dan set](#/go/maps-sets) |
| struct `Task` dan `TaskList` dengan method ber-receiver pointer, `NewTaskList` | [Class, struct, dan objek](#/go/oop) |
| `*TaskError` memenuhi `error` lewat method `Error()`-nya | [Interface dan generic](#/go/interfaces) |
| `TaskError`, `fail()`, `errors.As` di `main` | [Error dan exception](#/go/errors) |
| satu paket `main`; `TaskList` bisa dipindah ke paketnya sendiri | [Modul dan pustaka standar](#/go/modules) |
| `encoding/json` dengan struct tag di `export` | [File dan format data](#/go/files) |
| fungsi pembanding dengan `cmp.Or` dan `cmp.Compare` | [Gaya fungsional dan iterator](#/go/functional) |
| pointer `*Task`: `t.Done = …` mengubah tugas yang tersimpan | [Memori, referensi, dan mutabilitas](#/go/memory) |
| satu goroutine: setiap perintah selesai sebelum berikutnya | [Konkurensi](#/go/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Testing dan debugging](#/go/testing) |
| return lebih awal saat error, `tags := []string{}` agar JSON menampilkan `[]` | [Idiom dan gaya penulisan yang baik](#/go/idioms) |

## Lebih dekat: mengurai perintah

`Add` harus memisahkan judul dari tag dan prioritas. `switch` tanpa nilai memeriksa setiap kata: tag, prioritas yang dikenal (lookup comma-ok di map), atau bagian dari judul.

```go run
package main

import (
	"fmt"
	"strings"
)

var prioritas = map[string]int{"high": 0, "normal": 1, "low": 2}

func pisahAdd(kataKata []string) (string, []string, string) {
	var judul []string
	tag := []string{}
	prio := "normal"
	for _, k := range kataKata {
		sisa := k[1:]
		_, dikenal := prioritas[sisa]
		switch {
		case strings.HasPrefix(k, "#") && sisa != "":
			tag = append(tag, strings.ToLower(sisa))
		case strings.HasPrefix(k, "!") && dikenal:
			prio = sisa
		default:
			judul = append(judul, k)
		}
	}
	return strings.Join(judul, " "), tag, prio
}

func main() {
	for _, baris := range []string{"Beli beras #Rumah !high", "Bayar 100! tagihan #"} {
		j, t, p := pisahAdd(strings.Fields(baris))
		fmt.Printf("%q %q %q\n", j, t, p)
	}
}
```
```output
"Beli beras" ["rumah"] "high"
"Bayar 100! tagihan #" [] "normal"
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `cmp.Or` mengembalikan perbandingan pertama yang bukan nol, sehingga setiap kunci hanya berperan ketika kunci sebelumnya seri. Go tidak bisa membandingkan boolean dengan `<`, jadi `boolInt` mengubahnya menjadi 0 dan 1.

```go run
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type T struct {
	ID, Prioritas int
	Selesai       bool
}

func boolInt(b bool) int {
	if b {
		return 1
	}
	return 0
}

func main() {
	tugas := []T{{1, 0, true}, {2, 1, false}, {4, 2, false}, {5, 0, false}}
	slices.SortFunc(tugas, func(a, b T) int {
		return cmp.Or(cmp.Compare(boolInt(a.Selesai), boolInt(b.Selesai)), cmp.Compare(a.Prioritas, b.Prioritas), cmp.Compare(a.ID, b.ID))
	})
	for _, t := range tugas {
		fmt.Print(t.ID, " ")
	}
	fmt.Println()
}
```
```output
5 2 4 1 
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah.
2. Tambahkan kata `due:2026-08-17` yang diurai dengan `time.Parse("2006-01-02", …)`, lalu tampilkan tugas yang lewat tenggat lebih dulu.
3. Di komputermu, simpan tugas ke `tasks.json` dengan `json.MarshalIndent` dan `os.WriteFile` setelah setiap perubahan, lalu muat saat mulai; anggap `fs.ErrNotExist` sebagai daftar kosong (pelajaran 15).
4. Pindahkan `Task` dan `TaskList` ke paket `tasks` lalu tulis `tasks_test.go` berbasis tabel untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
