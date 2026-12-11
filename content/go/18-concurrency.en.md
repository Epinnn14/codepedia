---
title: Concurrency
level: advanced
minutes: 30
summary: Goroutines, channels and their directions, sync.WaitGroup, select with timeouts, sync.Mutex for shared state, worker pools, and context for cancellation.
---

## Goroutines

`go f()` starts `f` running **concurrently** in a goroutine, a lightweight thread managed by the Go runtime; programs routinely run thousands. `main` does not wait for goroutines: when it returns, the program ends. A `sync.WaitGroup` waits for a group to finish.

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

`wg.Go(f)` (Go 1.25) adds one to the counter, runs `f` in a goroutine and marks it done afterwards; older code writes `wg.Add(1)`, `go func() { defer wg.Done(); … }()`. Since Go 1.22 each loop iteration has its own `i` and `name`, so the closures see the right values.

## Channels

A channel (`chan T`) passes values between goroutines and synchronises them: sending blocks until a receiver is ready (for an unbuffered channel). `close(ch)` signals that no more values will come, and `for v := range ch` reads until it is closed. The Go motto: *do not communicate by sharing memory; share memory by communicating*.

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

`chan<- int` is a send-only channel and `<-chan int` receive-only; the compiler then stops a function from using the channel the wrong way.

## select and timeouts

`select` waits on several channel operations and runs whichever is ready first. With `time.After` it becomes a timeout.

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

The channel has a buffer of 1 so the goroutine can finish its send even after nobody is listening; with an unbuffered channel it would wait forever (a goroutine leak).

## Mutex for shared state

When goroutines must share a variable, protect it with a `sync.Mutex`: `Lock` before using it, `Unlock` after (usually with `defer`). Without it, concurrent `count++` operations lose updates (a **data race**); `go run -race` detects such bugs.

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

## Worker pools and context

A fixed number of workers reading jobs from one channel limits how much runs at once. `context.Context` carries a deadline or cancellation signal through a program: functions watch `ctx.Done()` and stop early. Servers create one context per request.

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

Jobs 1 and 2 start first; whichever worker is free takes job 3, and job 4 runs into the 55 ms deadline. Closing `results` after `wg.Wait()` lets the final `range` end. On this page time is virtual, so the order is the same every run; on a real machine timings can vary slightly.

<!-- quiz -->
1. What happens to running goroutines when `main` returns?
   - [ ] main waits for them
   - [x] The program ends and they stop
   - [ ] They keep running
   > Use a WaitGroup or channels to wait.
2. When does `for v := range ch` end?
   - [ ] When the channel is empty
   - [x] When the channel is closed and drained
   - [ ] Never
   > The sender closes the channel.
3. What does `select` with `time.After` give you?
   - [x] A timeout
   - [ ] A loop
   - [ ] A mutex
   > Whichever case is ready first runs.
4. Why protect `counts[key]++` with a mutex?
   - [ ] Maps are read-only
   - [x] Concurrent writes race and lose updates (or crash)
   - [ ] For speed
   > Go maps are not safe for concurrent writes.
<!-- /quiz -->
