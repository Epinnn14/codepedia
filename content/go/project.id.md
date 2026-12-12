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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa Go ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `(*TaskList).Add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di Go:** `switch` tanpa subjek memilih kelompoknya, dan fungsinya mengembalikan dua nilai, `(*Task, error)`; pemanggilnya wajib memeriksa error. `fail(...)` membuat `*TaskError`.

### 2. Mencari tugas lewat id-nya: `(*TaskList).Get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di Go:** `strconv.Atoi` mengembalikan error untuk angka yang salah dan bentuk comma-ok `t, ok := l.tasks[id]` memberi tahu apakah id-nya ada; kedua kegagalan memberi `fail("no task %s", text)` yang sama.

### 3. Menampilkan tugas sebagai satu baris: `(*Task).Line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di Go:** `fmt.Sprintf("%3d %s %s %s", ...)` menyusun barisnya; tag disalin ke slice baru beserta `#`-nya lalu digabung dengan `strings.Join`.

### 4. Urutan tampilan: `(*TaskList).Sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di Go:** Map di Go tidak punya urutan, jadi tugas disalin dulu ke slice. `slices.SortFunc` dengan `cmp.Or(cmp.Compare(...), ...)` mengembalikan perbandingan pertama yang bukan 0; `boolInt` mengubah `done` menjadi bilangan karena boolean tidak bisa dibandingkan.

### 5. Mencari: `(*TaskList).Find(word)`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di Go:** Loop dengan `strings.Contains` untuk judul dan `slices.Contains` untuk tag.

### 6. Statistik: `(*TaskList).Stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di Go:** Persentasenya dibulatkan dengan aritmetika bilangan bulat: `(200*done + total) / (2*total)`. `tags[tag]++` tetap bekerja untuk key yang belum ada karena map memberi nilai nol, dan nama tag diurutkan dengan `cmp.Or` (jumlah dulu, lalu nama).

### 7. Ekspor sebagai JSON: `export in run()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di Go:** `json.Marshal(t)` memakai struct tag (`json:"id"`) untuk nama huruf kecilnya; ia hanya melihat field yang diekspor, karena itu namanya diawali huruf kapital.

### 8. Menjalankan satu perintah: `run(l, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di Go:** `switch` yang mengembalikan `([]string, error)`; `slices.DeleteFunc` menyaring daftar untuk `list #tag`.

### 9. Loop utama: `main()`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di Go:** `bufio.Scanner` membaca baris demi baris, `strings.Fields` memecah berdasarkan spasi apa pun, dan `errors.As(err, &te)` memastikan error-nya `*TaskError` sebelum dicetak.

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
