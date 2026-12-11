---
title: Konkurensi
level: advanced
minutes: 30
summary: Goroutine, channel dan arahnya, sync.WaitGroup, select dengan timeout, sync.Mutex untuk state bersama, worker pool, dan context untuk pembatalan.
---

## Goroutine

`go f()` menjalankan `f` secara **konkuren** di sebuah goroutine, thread ringan yang dikelola runtime Go; program biasa menjalankan ribuan goroutine. `main` tidak menunggu goroutine: ketika ia kembali, program berakhir. `sync.WaitGroup` menunggu sekelompok goroutine selesai.

```go run
package main

import (
	"fmt"
	"sync"
	"time"
)

func main() {
	var wg sync.WaitGroup
	for i, name := range []string{"slow", "medium", "fast"} {
		wg.Go(func() {
			time.Sleep(time.Duration(30-i*10) * time.Millisecond)
			fmt.Println("done", name)
		})
	}
	wg.Wait()
	fmt.Println("all finished")
}
```
```output
done fast
done medium
done slow
all finished
```

`wg.Go(f)` (Go 1.25) menambah satu pada penghitung, menjalankan `f` di sebuah goroutine, lalu menandainya selesai; kode lama menulis `wg.Add(1)`, `go func() { defer wg.Done(); … }()`. Sejak Go 1.22 setiap iterasi loop punya `i` dan `name` sendiri, sehingga closure melihat nilai yang benar.

## Channel

Channel (`chan T`) mengoper nilai antar-goroutine dan menyinkronkannya: mengirim akan memblokir sampai ada penerima yang siap (untuk channel tanpa buffer). `close(ch)` memberi sinyal bahwa tidak ada nilai lagi yang akan datang, dan `for v := range ch` membaca sampai channel ditutup. Moto Go: *jangan berkomunikasi dengan berbagi memori; berbagilah memori dengan berkomunikasi*.

<!-- diagram: event-loop -->

```go run
package main

import "fmt"

func produce(n int, out chan<- int) {
	for i := 1; i <= n; i++ {
		out <- i * i
	}
	close(out)
}

func main() {
	squares := make(chan int)
	go produce(5, squares)
	sum := 0
	for v := range squares {
		fmt.Print(v, " ")
		sum += v
	}
	fmt.Println("sum", sum)

	buffered := make(chan string, 2)
	buffered <- "a"
	buffered <- "b" // does not block: there is room
	fmt.Println(<-buffered, <-buffered, len(buffered))
}
```
```output
1 4 9 16 25 sum 55
a b 0
```

`chan<- int` adalah channel khusus kirim dan `<-chan int` khusus terima; compiler lalu mencegah fungsi memakai channel dengan cara yang salah.

## select dan timeout

`select` menunggu beberapa operasi channel dan menjalankan yang paling dulu siap. Dengan `time.After` ia menjadi timeout.

```go run
package main

import (
	"fmt"
	"time"
)

func fetch(name string, delay time.Duration) <-chan string {
	ch := make(chan string, 1)
	go func() {
		time.Sleep(delay)
		ch <- name + " result"
	}()
	return ch
}

func main() {
	for _, d := range []time.Duration{50, 300} {
		select {
		case r := <-fetch("api", d*time.Millisecond):
			fmt.Println(r)
		case <-time.After(100 * time.Millisecond):
			fmt.Println("timed out after 100ms")
		}
	}
}
```
```output
api result
timed out after 100ms
```

Channel itu punya buffer 1 agar goroutine bisa menyelesaikan pengirimannya meskipun tidak ada lagi yang mendengarkan; dengan channel tanpa buffer ia akan menunggu selamanya (kebocoran goroutine).

## Mutex untuk state bersama

Ketika goroutine harus berbagi sebuah variabel, lindungi dengan `sync.Mutex`: `Lock` sebelum memakainya, `Unlock` sesudahnya (biasanya dengan `defer`). Tanpanya, operasi `count++` yang berjalan bersamaan kehilangan pembaruan (**data race**); `go run -race` mendeteksi bug seperti itu.

```go run
package main

import (
	"fmt"
	"sync"
)

type SafeCounter struct {
	mu     sync.Mutex
	counts map[string]int
}

func (c *SafeCounter) Inc(key string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.counts[key]++
}

func main() {
	c := SafeCounter{counts: map[string]int{}}
	var wg sync.WaitGroup
	for i := range 1000 {
		wg.Go(func() {
			if i%2 == 0 {
				c.Inc("even")
			} else {
				c.Inc("odd")
			}
		})
	}
	wg.Wait()
	fmt.Println(c.counts)
}
```
```output
map[even:500 odd:500]
```

## Worker pool dan context

Sejumlah worker tetap yang membaca pekerjaan dari satu channel membatasi berapa banyak yang berjalan sekaligus. `context.Context` membawa batas waktu atau sinyal pembatalan ke seluruh program: fungsi-fungsi memantau `ctx.Done()` dan berhenti lebih awal. Server membuat satu context per request.

```go run
package main

import (
	"context"
	"fmt"
	"sync"
	"time"
)

func worker(ctx context.Context, id int, jobs <-chan int, results chan<- string) {
	for job := range jobs {
		select {
		case <-ctx.Done():
			results <- fmt.Sprintf("job %d cancelled", job)
		case <-time.After(time.Duration(job) * 10 * time.Millisecond):
			results <- fmt.Sprintf("job %d done by worker %d", job, id)
		}
	}
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 55*time.Millisecond)
	defer cancel()

	jobs := make(chan int)
	results := make(chan string)
	var wg sync.WaitGroup
	for id := 1; id <= 2; id++ {
		wg.Go(func() { worker(ctx, id, jobs, results) })
	}
	go func() {
		for _, j := range []int{1, 2, 3, 4} {
			jobs <- j
		}
		close(jobs)
	}()
	go func() {
		wg.Wait()
		close(results)
	}()
	for r := range results {
		fmt.Println(r)
	}
}
```
```output
job 1 done by worker 1
job 2 done by worker 2
job 3 done by worker 1
job 4 cancelled
```

Pekerjaan 1 dan 2 dimulai lebih dulu; worker mana pun yang bebas mengambil pekerjaan 3, dan pekerjaan 4 terbentur batas waktu 55 ms. Menutup `results` setelah `wg.Wait()` membuat `range` terakhir berakhir. Di halaman ini waktunya virtual, jadi urutannya sama setiap kali dijalankan; di mesin sungguhan waktunya bisa sedikit berbeda.

<!-- quiz -->
1. Apa yang terjadi pada goroutine yang sedang berjalan ketika `main` kembali?
   - [ ] main menunggu mereka
   - [x] Program berakhir dan mereka berhenti
   - [ ] Mereka tetap berjalan
   > Pakai WaitGroup atau channel untuk menunggu.
2. Kapan `for v := range ch` berakhir?
   - [ ] Ketika channel kosong
   - [x] Ketika channel ditutup dan sudah dikosongkan
   - [ ] Tidak pernah
   > Pengirim yang menutup channel.
3. Apa yang kamu dapat dari `select` dengan `time.After`?
   - [x] Timeout
   - [ ] Loop
   - [ ] Mutex
   > Case yang paling dulu siap yang dijalankan.
4. Mengapa melindungi `counts[key]++` dengan mutex?
   - [ ] Map hanya bisa dibaca
   - [x] Penulisan bersamaan saling berebut dan kehilangan pembaruan (atau crash)
   - [ ] Agar cepat
   > Map Go tidak aman untuk penulisan bersamaan.
<!-- /quiz -->
