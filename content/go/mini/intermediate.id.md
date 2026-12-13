---
title: Proyek mini: buku nilai
---

Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku nilai

Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

**Perintah.**

- `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
- `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
- `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
- `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

Setelah perintah terakhir, cetak `students <banyak siswa>`.

**Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

**Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

**Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

- `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
- `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
- `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
- `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
- `error: unknown command <kata>` untuk perintah lainnya.

`top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Student struct {
	Name   string
	Scores []int
}

// Average10 is ten times the average, rounded half up: 85.5 is 855.
func (s *Student) Average10() int {
	// tulis kodemu di sini
	return 0
}

func (s *Student) Line() string {
	// tulis kodemu di sini
	return s.Name
}

type Gradebook struct {
	students map[string]*Student
}

func (b *Gradebook) Add(name, text string) error {
	// tulis kodemu di sini
	return nil
}

func (b *Gradebook) Remove(name string) error {
	// tulis kodemu di sini
	return nil
}

func (b *Gradebook) Ranking() []*Student {
	// tulis kodemu di sini
	return nil
}

// run carries out one command and returns the lines to print, or an error.
func run(b *Gradebook, words []string) ([]string, error) {
	// tulis kodemu di sini
	return nil, nil
}

func main() {
	book := &Gradebook{students: map[string]*Student{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(book, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("students", len(book.students))
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

type Student struct {
	Name   string
	Scores []int
}

// Average10 is ten times the average, rounded half up: 85.5 is 855.
func (s *Student) Average10() int {
	sum := 0
	for _, v := range s.Scores {
		sum += v
	}
	n := len(s.Scores)
	return (sum*10 + n/2) / n
}

func (s *Student) Line() string {
	a := s.Average10()
	return fmt.Sprintf("%s avg %d.%d best %d n %d", s.Name, a/10, a%10, slices.Max(s.Scores), len(s.Scores))
}

type Gradebook struct {
	students map[string]*Student
}

func (b *Gradebook) Add(name, text string) error {
	score, err := strconv.Atoi(text)
	if err != nil || score < 0 || score > 100 || strings.HasPrefix(text, "+") {
		return fmt.Errorf("bad score %s", text)
	}
	s, ok := b.students[name]
	if !ok {
		s = &Student{Name: name}
		b.students[name] = s
	}
	s.Scores = append(s.Scores, score)
	return nil
}

func (b *Gradebook) Remove(name string) error {
	if _, ok := b.students[name]; !ok {
		return fmt.Errorf("no student %s", name)
	}
	delete(b.students, name)
	return nil
}

func (b *Gradebook) Ranking() []*Student {
	all := make([]*Student, 0, len(b.students))
	for _, s := range b.students {
		all = append(all, s)
	}
	slices.SortFunc(all, func(x, y *Student) int {
		return cmp.Or(cmp.Compare(y.Average10(), x.Average10()), cmp.Compare(x.Name, y.Name))
	})
	return all
}

// run carries out one command and returns the lines to print, or an error.
func run(b *Gradebook, words []string) ([]string, error) {
	command, args := words[0], words[1:]
	switch command {
	case "add":
		if len(args) != 2 {
			return nil, fmt.Errorf("usage: add <name> <score>")
		}
		return nil, b.Add(args[0], args[1])
	case "remove":
		if len(args) != 1 {
			return nil, fmt.Errorf("usage: remove <name>")
		}
		if err := b.Remove(args[0]); err != nil {
			return nil, err
		}
		return []string{"removed " + args[0]}, nil
	case "top":
		if len(args) != 1 {
			return nil, fmt.Errorf("usage: top <k>")
		}
		k, err := strconv.Atoi(args[0])
		if err != nil || k < 1 || strings.HasPrefix(args[0], "+") {
			return nil, fmt.Errorf("bad number %s", args[0])
		}
		ranked := b.Ranking()
		if len(ranked) == 0 {
			return []string{"(no students)"}, nil
		}
		names := []string{}
		for _, s := range ranked[:min(k, len(ranked))] {
			names = append(names, s.Name)
		}
		return []string{"top: " + strings.Join(names, ", ")}, nil
	case "report":
		ranked := b.Ranking()
		if len(ranked) == 0 {
			return []string{"(no students)"}, nil
		}
		lines := []string{}
		for _, s := range ranked {
			lines = append(lines, s.Line())
		}
		return lines, nil
	}
	return nil, fmt.Errorf("unknown command %s", command)
}

func main() {
	book := &Gradebook{students: map[string]*Student{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(book, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("students", len(book.students))
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

**Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
<!-- /task -->
