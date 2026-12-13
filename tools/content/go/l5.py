import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from goutil import G
L = 'go'

lesson(L, 'memory', ('Memory, references and mutability', 'Memori, referensi, dan mutabilitas'),
  ('Values and pointers, & and *, when Go copies, slices and maps as references to shared data, the append aliasing trap, and the garbage collector.',
   'Nilai dan pointer, & dan *, kapan Go menyalin, slice dan map sebagai referensi ke data bersama, jebakan aliasing pada append, dan garbage collector.'),
  25, [
  M('''
  ## Values and pointers

  Every assignment and function call in Go copies the value: numbers, strings, structs and arrays alike. A **pointer** holds the address of a value instead. `&x` takes the address of `x`, giving a `*T`; `*p` reads or writes the value it points to. Through a pointer, a function can change the caller's variable.
  ''', '''
  ## Nilai dan pointer

  Setiap penugasan dan pemanggilan fungsi di Go menyalin nilainya: angka, string, struct, dan array semuanya. **Pointer** menyimpan alamat sebuah nilai. `&x` mengambil alamat `x`, menghasilkan `*T`; `*p` membaca atau menulis nilai yang ditunjuknya. Lewat pointer, sebuah fungsi bisa mengubah variabel milik pemanggil.
  '''),
  D('names-objects'),
  R(G('''
  package main

  import "fmt"

  type Counter struct{ N int }

  func incValue(c Counter)    { c.N++ }
  func incPointer(c *Counter) { c.N++ }

  func main() {
      x := 5
      p := &x
      *p = 10
      fmt.Println(x, *p, p != nil)

      c := Counter{}
      incValue(c)
      fmt.Println(c.N)
      incPointer(&c)
      fmt.Println(c.N)

      var missing *Counter
      fmt.Println(missing == nil)
  }
  ''')),
  M('''
  The zero value of a pointer is `nil`; reading through a `nil` pointer panics. There is no pointer arithmetic, and it is safe to return a pointer to a local variable: the compiler moves it to the heap when it outlives the function (this is called **escape analysis**).

  ## Types that share data

  Some types are small headers that point to shared data, so copying them does **not** copy the data:

  - a **slice** points to an underlying array,
  - a **map** points to its hash table,
  - a **channel**, a **function** and an **interface** value refer to something else too.

  Passing a slice to a function lets it change the elements (but not the caller's length). Passing a map lets it add and delete keys.
  ''', '''
  Nilai nol dari pointer adalah `nil`; membaca lewat pointer `nil` akan panic. Tidak ada aritmetika pointer, dan aman mengembalikan pointer ke variabel lokal: compiler memindahkannya ke heap ketika ia hidup lebih lama dari fungsinya (ini disebut **escape analysis**).

  ## Tipe yang berbagi data

  Beberapa tipe adalah header kecil yang menunjuk ke data bersama, sehingga menyalinnya **tidak** menyalin datanya:

  - **slice** menunjuk ke array dasar,
  - **map** menunjuk ke tabel hash-nya,
  - nilai **channel**, **fungsi**, dan **interface** juga merujuk ke sesuatu yang lain.

  Mengoper slice ke fungsi memungkinkannya mengubah elemen (tetapi tidak panjang milik pemanggil). Mengoper map memungkinkannya menambah dan menghapus kunci.
  '''),
  D('shallow-copy'),
  R(G('''
  package main

  import (
      "fmt"
      "maps"
      "slices"
  )

  func double(xs []int) {
      for i := range xs {
          xs[i] *= 2
      }
      xs = append(xs, 999) // only the local slice grows
  }

  func addTag(tags map[string]bool) { tags["new"] = true }

  func main() {
      nums := []int{1, 2, 3}
      double(nums)
      fmt.Println(nums)

      tags := map[string]bool{"go": true}
      addTag(tags)
      fmt.Println(tags)

      safe := slices.Clone(nums)
      safe[0] = -1
      tagsCopy := maps.Clone(tags)
      delete(tagsCopy, "go")
      fmt.Println(nums, safe, tags, tagsCopy)
  }
  ''')),
  M('''
  ## The append trap

  Two slices taken from the same array can step on each other: if the first has spare capacity, `append` writes into the shared array instead of allocating. Use the **full slice expression** `s[low:high:max]` to limit capacity, or clone, when handing out sub-slices that might be appended to.
  ''', '''
  ## Jebakan append

  Dua slice yang diambil dari array yang sama bisa saling menimpa: jika slice pertama masih punya kapasitas sisa, `append` menulis ke array bersama alih-alih mengalokasikan yang baru. Pakai **full slice expression** `s[low:high:max]` untuk membatasi kapasitas, atau clone, ketika memberikan sub-slice yang mungkin akan di-append.
  '''),
  R(G('''
  package main

  import "fmt"

  func main() {
      base := make([]int, 3, 10)
      a := base[:2]
      b := base[:2]
      a = append(a, 100)
      b = append(b, 200) // overwrites a's 100
      fmt.Println(a, b, base)

      c := base[:2:2] // capacity 2: append must copy
      c = append(c, 300)
      fmt.Println(c, base)
  }
  ''')),
  M('''
  ## Garbage collection

  Go frees memory automatically: the garbage collector runs alongside your program and reclaims values nothing refers to. You still influence memory use: preallocate with `make([]T, 0, n)` when you know the size, avoid keeping a huge slice alive through a tiny sub-slice (clone the part you need), and stop goroutines you no longer need, because a blocked goroutine keeps its memory.
  ''', '''
  ## Garbage collection

  Go membebaskan memori secara otomatis: garbage collector berjalan berdampingan dengan programmu dan mengambil kembali nilai yang tidak lagi dirujuk apa pun. Kamu tetap memengaruhi pemakaian memori: alokasikan lebih dulu dengan `make([]T, 0, n)` ketika ukurannya sudah diketahui, hindari menjaga slice raksasa tetap hidup lewat sub-slice kecil (clone bagian yang kamu butuhkan), dan hentikan goroutine yang tidak lagi dibutuhkan, karena goroutine yang terblokir tetap menyimpan memorinya.
  '''),
  R(G('''
  package main

  import "fmt"

  func firstWords(text []string, n int) []string {
      out := make([]string, 0, n) // one allocation
      for _, w := range text[:n] {
          out = append(out, w)
      }
      return out // does not keep text's array alive
  }

  func main() {
      words := make([]string, 0, 1000)
      for i := range 1000 {
          words = append(words, fmt.Sprint("w", i))
      }
      top := firstWords(words, 3)
      fmt.Println(top, len(top), cap(top))
  }
  ''')),
], [
  Q(('What does `&x` give you?', 'Apa yang kamu dapat dari `&x`?'),
    [('A copy of x', 'Salinan x'), ('A pointer to x', 'Pointer ke x'), ('The type of x', 'Tipe x')], 1,
    ('`*p` then reads or writes x.', '`*p` lalu membaca atau menulis x.')),
  Q(('A function receives a slice and sets `xs[0] = 9`. Does the caller see it?', 'Sebuah fungsi menerima slice dan mengatur `xs[0] = 9`. Apakah pemanggil melihatnya?'),
    [('Yes, the elements are shared', 'Ya, elemennya dipakai bersama'), ('No, slices are copied deeply', 'Tidak, slice disalin sampai ke dalam'), ('Only for maps', 'Hanya untuk map')], 0,
    ('The slice header is copied; the array is shared.', 'Header slice disalin; array-nya dipakai bersama.')),
  Q(('What limits a sub-slice’s capacity so append must copy?', 'Apa yang membatasi kapasitas sub-slice agar append harus menyalin?'),
    [('`s[a:b:c]`', '`s[a:b:c]`'), ('`s.Freeze()`', '`s.Freeze()`'), ('`copy(s)`', '`copy(s)`')], 0,
    ('The third index sets the capacity.', 'Indeks ketiga mengatur kapasitasnya.')),
  Q(('Is it safe to return `&local` from a function?', 'Apakah aman mengembalikan `&local` dari sebuah fungsi?'),
    [('No, it dangles', 'Tidak, ia menggantung'), ('Yes, the compiler moves it to the heap', 'Ya, compiler memindahkannya ke heap'), ('Only for ints', 'Hanya untuk int')], 1,
    ('Escape analysis handles it.', 'Escape analysis yang menanganinya.')),
])

lesson(L, 'concurrency', ('Concurrency', 'Konkurensi'),
  ('Goroutines, channels and their directions, sync.WaitGroup, select with timeouts, sync.Mutex for shared state, worker pools, and context for cancellation.',
   'Goroutine, channel dan arahnya, sync.WaitGroup, select dengan timeout, sync.Mutex untuk state bersama, worker pool, dan context untuk pembatalan.'),
  30, [
  M('''
  ## Goroutines

  `go f()` starts `f` running **concurrently** in a goroutine, a lightweight thread managed by the Go runtime; programs routinely run thousands. `main` does not wait for goroutines: when it returns, the program ends. A `sync.WaitGroup` waits for a group to finish.
  ''', '''
  ## Goroutine

  `go f()` menjalankan `f` secara **konkuren** di sebuah goroutine, thread ringan yang dikelola runtime Go; program biasa menjalankan ribuan goroutine. `main` tidak menunggu goroutine: ketika ia kembali, program berakhir. `sync.WaitGroup` menunggu sekelompok goroutine selesai.
  '''),
  R(G('''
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
  ''')),
  M('''
  `wg.Go(f)` (Go 1.25) adds one to the counter, runs `f` in a goroutine and marks it done afterwards; older code writes `wg.Add(1)`, `go func() { defer wg.Done(); … }()`. Since Go 1.22 each loop iteration has its own `i` and `name`, so the closures see the right values.

  ## Channels

  A channel (`chan T`) passes values between goroutines and synchronises them: sending blocks until a receiver is ready (for an unbuffered channel). `close(ch)` signals that no more values will come, and `for v := range ch` reads until it is closed. The Go motto: *do not communicate by sharing memory; share memory by communicating*.
  ''', '''
  `wg.Go(f)` (Go 1.25) menambah satu pada penghitung, menjalankan `f` di sebuah goroutine, lalu menandainya selesai; kode lama menulis `wg.Add(1)`, `go func() { defer wg.Done(); … }()`. Sejak Go 1.22 setiap iterasi loop punya `i` dan `name` sendiri, sehingga closure melihat nilai yang benar.

  ## Channel

  Channel (`chan T`) mengoper nilai antar-goroutine dan menyinkronkannya: mengirim akan memblokir sampai ada penerima yang siap (untuk channel tanpa buffer). `close(ch)` memberi sinyal bahwa tidak ada nilai lagi yang akan datang, dan `for v := range ch` membaca sampai channel ditutup. Moto Go: *jangan berkomunikasi dengan berbagi memori; berbagilah memori dengan berkomunikasi*.
  '''),
  D('event-loop'),
  R(G('''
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
  ''')),
  M('''
  `chan<- int` is a send-only channel and `<-chan int` receive-only; the compiler then stops a function from using the channel the wrong way.

  ## select and timeouts

  `select` waits on several channel operations and runs whichever is ready first. With `time.After` it becomes a timeout.
  ''', '''
  `chan<- int` adalah channel khusus kirim dan `<-chan int` khusus terima; compiler lalu mencegah fungsi memakai channel dengan cara yang salah.

  ## select dan timeout

  `select` menunggu beberapa operasi channel dan menjalankan yang paling dulu siap. Dengan `time.After` ia menjadi timeout.
  '''),
  R(G('''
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
  ''')),
  M('''
  The channel has a buffer of 1 so the goroutine can finish its send even after nobody is listening; with an unbuffered channel it would wait forever (a goroutine leak).

  ## Mutex for shared state

  When goroutines must share a variable, protect it with a `sync.Mutex`: `Lock` before using it, `Unlock` after (usually with `defer`). Without it, concurrent `count++` operations lose updates (a **data race**); `go run -race` detects such bugs.
  ''', '''
  Channel itu punya buffer 1 agar goroutine bisa menyelesaikan pengirimannya meskipun tidak ada lagi yang mendengarkan; dengan channel tanpa buffer ia akan menunggu selamanya (kebocoran goroutine).

  ## Mutex untuk state bersama

  Ketika goroutine harus berbagi sebuah variabel, lindungi dengan `sync.Mutex`: `Lock` sebelum memakainya, `Unlock` sesudahnya (biasanya dengan `defer`). Tanpanya, operasi `count++` yang berjalan bersamaan kehilangan pembaruan (**data race**); `go run -race` mendeteksi bug seperti itu.
  '''),
  R(G('''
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
  ''')),
  M('''
  ## Worker pools and context

  A fixed number of workers reading jobs from one channel limits how much runs at once. `context.Context` carries a deadline or cancellation signal through a program: functions watch `ctx.Done()` and stop early. Servers create one context per request.
  ''', '''
  ## Worker pool dan context

  Sejumlah worker tetap yang membaca pekerjaan dari satu channel membatasi berapa banyak yang berjalan sekaligus. `context.Context` membawa batas waktu atau sinyal pembatalan ke seluruh program: fungsi-fungsi memantau `ctx.Done()` dan berhenti lebih awal. Server membuat satu context per request.
  '''),
  R(G('''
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
  ''')),
  M('''
  Jobs 1 and 2 start first; whichever worker is free takes job 3, and job 4 runs into the 55 ms deadline. Closing `results` after `wg.Wait()` lets the final `range` end. On this page time is virtual, so the order is the same every run; on a real machine timings can vary slightly.
  ''', '''
  Pekerjaan 1 dan 2 dimulai lebih dulu; worker mana pun yang bebas mengambil pekerjaan 3, dan pekerjaan 4 terbentur batas waktu 55 ms. Menutup `results` setelah `wg.Wait()` membuat `range` terakhir berakhir. Di halaman ini waktunya virtual, jadi urutannya sama setiap kali dijalankan; di mesin sungguhan waktunya bisa sedikit berbeda.
  '''),
], [
  Q(('What happens to running goroutines when `main` returns?', 'Apa yang terjadi pada goroutine yang sedang berjalan ketika `main` kembali?'),
    [('main waits for them', 'main menunggu mereka'), ('The program ends and they stop', 'Program berakhir dan mereka berhenti'), ('They keep running', 'Mereka tetap berjalan')], 1,
    ('Use a WaitGroup or channels to wait.', 'Pakai WaitGroup atau channel untuk menunggu.')),
  Q(('When does `for v := range ch` end?', 'Kapan `for v := range ch` berakhir?'),
    [('When the channel is empty', 'Ketika channel kosong'), ('When the channel is closed and drained', 'Ketika channel ditutup dan sudah dikosongkan'), ('Never', 'Tidak pernah')], 1,
    ('The sender closes the channel.', 'Pengirim yang menutup channel.')),
  Q(('What does `select` with `time.After` give you?', 'Apa yang kamu dapat dari `select` dengan `time.After`?'),
    [('A timeout', 'Timeout'), ('A loop', 'Loop'), ('A mutex', 'Mutex')], 0,
    ('Whichever case is ready first runs.', 'Case yang paling dulu siap yang dijalankan.')),
  Q(('Why protect `counts[key]++` with a mutex?', 'Mengapa melindungi `counts[key]++` dengan mutex?'),
    [('Maps are read-only', 'Map hanya bisa dibaca'), ('Concurrent writes race and lose updates (or crash)', 'Penulisan bersamaan saling berebut dan kehilangan pembaruan (atau crash)'), ('For speed', 'Agar cepat')], 1,
    ('Go maps are not safe for concurrent writes.', 'Map Go tidak aman untuk penulisan bersamaan.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('The testing package, _test.go files, table-driven tests with t.Run, go test, benchmarks and examples, go vet, and debugging with logs and Delve.',
   'Paket testing, file _test.go, tes berbasis tabel dengan t.Run, go test, benchmark dan example, go vet, serta debugging dengan log dan Delve.'),
  25, [
  M('''
  ## Tests are built in

  Go ships a test runner. Tests live next to the code in files ending in `_test.go`; a test is a function `func TestXxx(t *testing.T)`. `go test ./...` compiles and runs them all. `t.Errorf` records a failure and continues; `t.Fatalf` stops that test.
  ''', '''
  ## Tes sudah bawaan

  Go menyertakan test runner. Tes berada di samping kodenya dalam file berakhiran `_test.go`; sebuah tes adalah fungsi `func TestXxx(t *testing.T)`. `go test ./...` mengompilasi dan menjalankan semuanya. `t.Errorf` mencatat kegagalan lalu lanjut; `t.Fatalf` menghentikan tes itu.
  '''),
  S(G('''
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
  ''')),
  S(G('''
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
  ''')),
  M('''
  This **table-driven** style is the Go standard: each case is one line of data, and `t.Run` gives each a name so `go test -run TestMake/punctuation` runs one case. The page cannot run `go test`, so here is the same idea as a plain program you can run:
  ''', '''
  Gaya **berbasis tabel** ini adalah standar di Go: setiap kasus adalah satu baris data, dan `t.Run` memberi nama pada masing-masing sehingga `go test -run TestMake/punctuation` menjalankan satu kasus saja. Halaman ini tidak bisa menjalankan `go test`, jadi berikut ide yang sama sebagai program biasa yang bisa kamu jalankan:
  '''),
  R(G('''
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
              fmt.Printf("FAIL %s: Make(%q) = %q, want %q\\n", tt.name, tt.in, got, tt.want)
          }
      }
      fmt.Printf("%d of %d passed\\n", len(tests)-failed, len(tests))
  }
  ''')),
  M('''
  Two cases fail because this version forgets to trim the dashes at the ends; the real `slug.go` above adds `strings.Trim(s, "-")`. Writing the cases first and watching them fail is a quick way to be sure a test can catch the bug.

  ## More from go test

  - `go test -cover` reports which statements the tests ran.
  - **Benchmarks** `func BenchmarkMake(b *testing.B)` with `for b.Loop() { … }` measure speed: `go test -bench .`.
  - **Examples** `func ExampleMake()` with an `// Output:` comment are tests that also appear in the documentation.
  - **Fuzzing** `func FuzzMake(f *testing.F)` feeds random inputs to find crashes.
  ''', '''
  Dua kasus gagal karena versi ini lupa memangkas tanda strip di ujung; `slug.go` sungguhan di atas menambahkan `strings.Trim(s, "-")`. Menulis kasusnya lebih dulu dan melihatnya gagal adalah cara cepat untuk yakin bahwa sebuah tes memang bisa menangkap bug-nya.

  ## Lebih banyak dari go test

  - `go test -cover` melaporkan pernyataan mana yang dijalankan tes.
  - **Benchmark** `func BenchmarkMake(b *testing.B)` dengan `for b.Loop() { … }` mengukur kecepatan: `go test -bench .`.
  - **Example** `func ExampleMake()` dengan komentar `// Output:` adalah tes yang juga muncul di dokumentasi.
  - **Fuzzing** `func FuzzMake(f *testing.F)` mengumpankan input acak untuk mencari crash.
  '''),
  S(G('''
  func BenchmarkMake(b *testing.B) {
      for b.Loop() {
          Make("Go 1.26: what's new?")
      }
  }

  func ExampleMake() {
      fmt.Println(Make("Hello, World!"))
      // Output: hello-world
  }
  ''')),
  M('''
  ## Design for testing

  Code is easy to test when its inputs are explicit. Pass dependencies in (an `io.Reader` instead of a file name, a `now time.Time` instead of calling `time.Now()` inside, an interface instead of a concrete database), and tests can supply simple fakes.
  ''', '''
  ## Merancang agar mudah diuji

  Kode mudah diuji ketika inputnya eksplisit. Oper dependensinya ke dalam (sebuah `io.Reader` alih-alih nama file, `now time.Time` alih-alih memanggil `time.Now()` di dalam, interface alih-alih database konkret), sehingga tes bisa memberikan tiruan sederhana.
  '''),
  R(G('''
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
  ''')),
  M('''
  ## Debugging

  - `fmt.Printf("%+v\\n", x)` or `log.Printf` for quick inspection; `%#v` prints Go syntax.
  - `go vet ./...` finds suspicious code such as wrong `Printf` verbs and copied locks.
  - `go test -race` and `go run -race` find data races.
  - **Delve** (`dlv debug`, or the Go extension in VS Code) sets breakpoints and steps through code.
  ''', '''
  ## Debugging

  - `fmt.Printf("%+v\\n", x)` atau `log.Printf` untuk pemeriksaan cepat; `%#v` mencetak sintaks Go.
  - `go vet ./...` menemukan kode yang mencurigakan seperti verb `Printf` yang salah dan lock yang tersalin.
  - `go test -race` dan `go run -race` menemukan data race.
  - **Delve** (`dlv debug`, atau ekstensi Go di VS Code) memasang breakpoint dan menelusuri kode langkah demi langkah.
  '''),
], [
  Q(('Where do Go tests live?', 'Di mana tes Go berada?'),
    [('In a separate tests folder only', 'Hanya di folder tests terpisah'), ('In `_test.go` files next to the code', 'Di file `_test.go` di samping kodenya'), ('Inside main.go', 'Di dalam main.go')], 1,
    ('`go test` finds them automatically.', '`go test` menemukannya otomatis.')),
  Q(('What is the difference between `t.Errorf` and `t.Fatalf`?', 'Apa perbedaan `t.Errorf` dan `t.Fatalf`?'),
    [('None', 'Tidak ada'), ('Errorf records a failure and continues; Fatalf also stops the test', 'Errorf mencatat kegagalan lalu lanjut; Fatalf juga menghentikan tes'), ('Fatalf crashes the program', 'Fatalf menjatuhkan program')], 1,
    ('Use Fatalf when later checks make no sense.', 'Pakai Fatalf ketika pemeriksaan berikutnya tidak masuk akal.')),
  Q(('What does `go test -race` detect?', 'Apa yang dideteksi `go test -race`?'),
    [('Slow code', 'Kode lambat'), ('Unsynchronised concurrent access to memory', 'Akses memori bersamaan tanpa sinkronisasi'), ('Unused imports', 'Import yang tidak dipakai')], 1,
    ('Data races are hard to find otherwise.', 'Data race sulit ditemukan dengan cara lain.')),
  Q(('Why pass `now time.Time` into a function?', 'Mengapa mengoper `now time.Time` ke dalam fungsi?'),
    [('It is faster', 'Lebih cepat'), ('Tests can use fixed times', 'Tes bisa memakai waktu tetap'), ('time.Now is deprecated', 'time.Now sudah usang')], 1,
    ('Explicit inputs make code testable.', 'Input yang eksplisit membuat kode mudah diuji.')),
])

lesson(L, 'idioms', ('Idioms and good style', 'Idiom dan gaya penulisan yang baik'),
  ('gofmt and naming, handling errors early, making zero values useful, accepting interfaces and returning structs, small packages, and the tools that keep Go code consistent.',
   'gofmt dan penamaan, menangani error lebih awal, membuat nilai nol berguna, menerima interface dan mengembalikan struct, paket kecil, serta alat yang menjaga kode Go tetap konsisten.'),
  25, [
  M('''
  ## One format, short names

  `gofmt` decides formatting, so nobody argues about it; run it on save. Names are short where their scope is short (`i`, `r` for a reader, `err`), descriptive where they travel far. Use **MixedCaps**, never underscores, and keep acronyms in one case (`userID`, `ServeHTTP`). A package name is part of every call (`strings.Split`), so do not repeat it: `bytes.Buffer`, not `bytes.ByteBuffer`.
  ''', '''
  ## Satu format, nama pendek

  `gofmt` yang menentukan format, jadi tidak ada yang memperdebatkannya; jalankan setiap menyimpan. Nama dibuat pendek ketika cakupannya pendek (`i`, `r` untuk reader, `err`), deskriptif ketika dipakai jauh. Pakai **MixedCaps**, jangan pernah garis bawah, dan biarkan akronim dalam satu bentuk huruf (`userID`, `ServeHTTP`). Nama paket adalah bagian dari setiap pemanggilan (`strings.Split`), jadi jangan diulang: `bytes.Buffer`, bukan `bytes.ByteBuffer`.
  '''),
  M('''
  ## Handle errors first, keep the happy path left

  Check each error right away and return early. The normal flow then reads straight down the left edge, with no `else` branches nesting deeper and deeper. Add context when you pass an error up (`fmt.Errorf("load %s: %w", name, err)`).
  ''', '''
  ## Tangani error lebih dulu, jaga jalur normal di kiri

  Periksa setiap error saat itu juga dan kembali lebih awal. Alur normal lalu terbaca lurus ke bawah di tepi kiri, tanpa cabang `else` yang makin lama makin dalam. Tambahkan konteks ketika meneruskan error ke atas (`fmt.Errorf("load %s: %w", name, err)`).
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strconv"
      "strings"
  )

  type Order struct {
      Item string
      Qty  int
  }

  func parseOrder(line string) (Order, error) {
      item, qtyText, ok := strings.Cut(line, ":")
      if !ok {
          return Order{}, fmt.Errorf("parse %q: missing ':'", line)
      }
      qty, err := strconv.Atoi(strings.TrimSpace(qtyText))
      if err != nil {
          return Order{}, fmt.Errorf("parse %q: %w", line, err)
      }
      if qty <= 0 {
          return Order{}, fmt.Errorf("parse %q: quantity must be positive", line)
      }
      return Order{Item: strings.TrimSpace(item), Qty: qty}, nil
  }

  func main() {
      for _, line := range []string{"tea: 2", "cake", "rice: x", "milk: 0"} {
          o, err := parseOrder(line)
          if err != nil {
              fmt.Println("error:", err)
              continue
          }
          fmt.Printf("%+v\\n", o)
      }
  }
  ''')),
  M('''
  `strings.Cut` splits around the first separator and reports whether it was found, a small helper that replaces many `Index` plus slicing dances.

  ## Make the zero value useful

  Design types so their zero value works without a constructor: a zero `sync.Mutex` is unlocked, a zero `bytes.Buffer` is empty and ready, a `nil` slice can be appended to. Then `var x T` is always safe.
  ''', '''
  `strings.Cut` memecah di sekitar pemisah pertama dan melaporkan apakah pemisahnya ditemukan, helper kecil yang menggantikan banyak urusan `Index` ditambah memotong slice.

  ## Buat nilai nol berguna

  Rancang tipe agar nilai nolnya bisa langsung dipakai tanpa konstruktor: `sync.Mutex` bernilai nol tidak terkunci, `bytes.Buffer` bernilai nol kosong dan siap, slice `nil` bisa di-append. Dengan begitu `var x T` selalu aman.
  '''),
  R(G('''
  package main

  import (
      "bytes"
      "fmt"
  )

  type Tally struct {
      counts map[string]int
  }

  func (t *Tally) Add(key string) {
      if t.counts == nil {
          t.counts = map[string]int{} // created on first use
      }
      t.counts[key]++
  }

  func main() {
      var t Tally // no constructor needed
      t.Add("go")
      t.Add("go")
      fmt.Println(t.counts)

      var buf bytes.Buffer
      buf.WriteString("ready ")
      buf.WriteString("to use")
      fmt.Println(buf.String())
  }
  ''')),
  M('''
  ## Accept interfaces, return structs

  Functions should ask for the **smallest interface** they need (`io.Reader`, `fmt.Stringer`, or one you define next to the function) and return concrete types. Callers can then pass anything suitable, and they get the full concrete type back. Define interfaces where they are used, not next to the implementation.

  ## Concurrency with care

  Start goroutines only when there is a reason, make sure each one can finish (or be cancelled with a `context`), and prefer channels for handing work over and a mutex for guarding shared state.

  ## Tools

  - `gofmt` / `goimports` for formatting and import lists,
  - `go vet` for suspicious code, `staticcheck` or `golangci-lint` for more checks,
  - `go test -race -cover ./...` in continuous integration,
  - *Effective Go* and the Go Code Review Comments wiki for the community's conventions.
  ''', '''
  ## Terima interface, kembalikan struct

  Fungsi sebaiknya meminta **interface terkecil** yang dibutuhkannya (`io.Reader`, `fmt.Stringer`, atau yang kamu definisikan di samping fungsinya) dan mengembalikan tipe konkret. Pemanggil lalu bisa mengoper apa pun yang cocok, dan mereka mendapat kembali tipe konkret yang lengkap. Definisikan interface di tempat ia dipakai, bukan di samping implementasinya.

  ## Konkurensi dengan hati-hati

  Mulai goroutine hanya kalau ada alasannya, pastikan setiap goroutine bisa selesai (atau dibatalkan dengan `context`), dan utamakan channel untuk menyerahkan pekerjaan serta mutex untuk menjaga state bersama.

  ## Alat

  - `gofmt` / `goimports` untuk format dan daftar import,
  - `go vet` untuk kode yang mencurigakan, `staticcheck` atau `golangci-lint` untuk pemeriksaan tambahan,
  - `go test -race -cover ./...` di continuous integration,
  - *Effective Go* dan wiki Go Code Review Comments untuk konvensi komunitas.
  '''),
  R(G('''
  package main

  import (
      "fmt"
      "strings"
  )

  // Namer is defined where it is used, and asks for only one method.
  type Namer interface{ Name() string }

  type Customer struct{ First, Last string }

  func (c Customer) Name() string { return c.First + " " + c.Last }

  type Shop struct{ Title string }

  func (s Shop) Name() string { return s.Title }

  func Greet(people ...Namer) string {
      names := make([]string, len(people))
      for i, p := range people {
          names[i] = p.Name()
      }
      return "Hello, " + strings.Join(names, " and ") + "!"
  }

  func main() {
      fmt.Println(Greet(Customer{"Ana", "Putri"}, Shop{"Warung Sari"}))
  }
  ''')),
], [
  Q(('Which name follows Go style?', 'Nama mana yang mengikuti gaya Go?'),
    [('`user_id`', '`user_id`'), ('`userID`', '`userID`'), ('`UserId`', '`UserId`')], 1,
    ('MixedCaps, acronyms in one case.', 'MixedCaps, akronim dalam satu bentuk huruf.')),
  Q(('What does "keep the happy path left" mean?', 'Apa arti "jaga jalur normal di kiri"?'),
    [('Put normal code in else branches', 'Taruh kode normal di cabang else'), ('Return early on errors so normal code is not nested', 'Kembali lebih awal saat error agar kode normal tidak bersarang'), ('Use tabs', 'Pakai tab')], 1,
    ('Guard clauses keep indentation shallow.', 'Guard clause menjaga indentasi tetap dangkal.')),
  Q(('Why is a useful zero value good design?', 'Mengapa nilai nol yang berguna adalah desain yang baik?'),
    [('`var x T` works without a constructor', '`var x T` bisa dipakai tanpa konstruktor'), ('It saves memory', 'Menghemat memori'), ('It is required', 'Diwajibkan')], 0,
    ('Like sync.Mutex and bytes.Buffer.', 'Seperti sync.Mutex dan bytes.Buffer.')),
  Q(('Where should a small interface usually be defined?', 'Di mana interface kecil biasanya didefinisikan?'),
    [('Next to every implementation', 'Di samping setiap implementasi'), ('Where it is used', 'Di tempat ia dipakai'), ('In a global interfaces package', 'Di paket interfaces global')], 1,
    ('Consumers define what they need.', 'Pemakai mendefinisikan apa yang mereka butuhkan.')),
])
