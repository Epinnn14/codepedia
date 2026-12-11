---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Apa yang dilakukan pengiriman pada channel tanpa buffer?
   - [ ] Langsung kembali
   - [x] Memblokir sampai penerima mengambil nilainya
   - [ ] Membuang nilainya
   > Ia menyinkronkan kedua goroutine.
2. Siapa yang sebaiknya menutup channel?
   - [x] Pengirim, ketika tidak ada nilai lagi yang akan datang
   - [ ] Setiap penerima
   - [ ] Tidak ada, tidak pernah
   > Mengirim ke channel yang sudah ditutup menyebabkan panic.
3. Apa yang dilakukan `wg.Wait()`?
   - [ ] Tidur satu detik
   - [x] Memblokir sampai semua goroutine di kelompok selesai
   - [ ] Memulai goroutine
   > Pasangkan dengan Add/Done atau wg.Go.
<!-- /quiz -->

<!-- task -->
## Pengambilan konkuren

Setiap baris berisi `nama jedaMs` (semua jeda berbeda). Jalankan satu goroutine per pekerjaan yang tidur selama jedanya lalu mengirim namanya ke channel bersama; cetak `done <nama>` sesuai urutan selesainya. Lalu cetak `all <n> done`. Pakai `sync.WaitGroup` untuk menutup channel setelah setiap pekerjaan mengirim.

```go starter
package main

import (
	"fmt"
	"time"
)

type Job struct {
	Name  string
	Delay time.Duration
}

func main() {
	var jobs []Job
	for {
		var j Job
		var ms int
		if _, err := fmt.Scan(&j.Name, &ms); err != nil {
			break
		}
		j.Delay = time.Duration(ms) * time.Millisecond
		jobs = append(jobs, j)
	}
	// tulis kodemu di sini
	fmt.Printf("all %d done\n", len(jobs))
}
```

```go solution
package main

import (
	"fmt"
	"sync"
	"time"
)

type Job struct {
	Name  string
	Delay time.Duration
}

func main() {
	var jobs []Job
	for {
		var j Job
		var ms int
		if _, err := fmt.Scan(&j.Name, &ms); err != nil {
			break
		}
		j.Delay = time.Duration(ms) * time.Millisecond
		jobs = append(jobs, j)
	}
	done := make(chan string)
	var wg sync.WaitGroup
	for _, j := range jobs {
		wg.Go(func() {
			time.Sleep(j.Delay)
			done <- j.Name
		})
	}
	go func() {
		wg.Wait()
		close(done)
	}()
	for name := range done {
		fmt.Println("done", name)
	}
	fmt.Printf("all %d done\n", len(jobs))
}
```

```tests
in:
slow 90
fast 10
mid 50
out:
done fast
done mid
done slow
all 3 done
---
in:
a 40
b 20
out:
done b
done a
all 2 done
---
in:
only 5
out:
done only
all 1 done
```

<!-- explain -->
**Teori.** Setiap goroutine berjalan sendiri-sendiri dan mengirim ketika tidurnya selesai, sehingga channel mengantar nama sesuai urutan selesai. `range` atas channel butuh channel yang ditutup, dan hanya pihak yang tahu setiap pengirim sudah selesai (setelah `wg.Wait()`) yang boleh menutupnya.

**Praktik.** Tutup di goroutine terpisah agar `main` tetap bisa menerima; menutup setelah `wg.Wait()` di `main` akan deadlock, karena pengirim memblokir sampai ada yang menerima.
<!-- /task -->

<!-- task -->
## Kumpulan worker

Baris pertama adalah jumlah worker `k`; setiap baris berikutnya berisi angka. Jalankan `k` worker yang membaca angka dari channel jobs dan mengirim `n*n` ke channel results. Jumlahkan semua hasil tanpa `sync.Mutex` (hanya `main` yang menjumlahkan) lalu cetak `sum <total>` dan `count <n>`.

```go starter
package main

import "fmt"

func main() {
	var k int
	fmt.Scan(&k)
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	// tulis kodemu di sini
	fmt.Println("sum", 0)
	fmt.Println("count", len(nums), k)
}
```

```go solution
package main

import (
	"fmt"
	"sync"
)

func main() {
	var k int
	fmt.Scan(&k)
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	jobs := make(chan int)
	results := make(chan int)
	var wg sync.WaitGroup
	for range k {
		wg.Go(func() {
			for n := range jobs {
				results <- n * n
			}
		})
	}
	go func() {
		for _, n := range nums {
			jobs <- n
		}
		close(jobs)
	}()
	go func() {
		wg.Wait()
		close(results)
	}()
	sum, count := 0, 0
	for r := range results {
		sum += r
		count++
	}
	fmt.Println("sum", sum)
	fmt.Println("count", count)
}
```

```tests
in:
3
1
2
3
out:
sum 14
count 3
---
in:
1
10
out:
sum 100
count 1
---
in:
4
out:
sum 0
count 0
```

<!-- explain -->
**Teori.** Sejumlah worker tetap yang membaca satu channel jobs membatasi berapa banyak yang berjalan sekaligus. Jumlahnya tetap benar tanpa mutex karena hanya `main` yang menyentuhnya: nilai diserahkan lewat channel, bukan dipakai bersama.

**Praktik.** Tiga penutupan berurutan: pengumpan menutup `jobs` setelah mengirim semuanya, worker mengakhiri `range`-nya, dan sebuah helper menutup `results` setelah `wg.Wait()`, yang mengakhiri loop di `main`.
<!-- /task -->
