---
title: Exam: Concurrency
---

<!-- quiz -->
1. What does an unbuffered channel send do?
   - [ ] Returns immediately
   - [x] Blocks until a receiver takes the value
   - [ ] Drops the value
   > It synchronises the two goroutines.
2. Who should close a channel?
   - [x] The sender, when no more values will come
   - [ ] Every receiver
   - [ ] Nobody, ever
   > Sending on a closed channel panics.
3. What does `wg.Wait()` do?
   - [ ] Sleeps one second
   - [x] Blocks until all goroutines in the group are done
   - [ ] Starts goroutines
   > Pair it with Add/Done or wg.Go.
<!-- /quiz -->

<!-- task -->
## Concurrent fetches

Each line is `name delayMs` (all delays different). Start one goroutine per job that sleeps its delay and sends the name on a shared channel; print `done <name>` in the order they finish. Then print `all <n> done`. Use `sync.WaitGroup` to close the channel when every job has sent.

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
	// your code here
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
**Theory.** Each goroutine runs independently and sends when its sleep ends, so the channel delivers names in finishing order. `range` over the channel needs the channel closed, and only the side that knows every sender is done (after `wg.Wait()`) may close it.

**Practice.** Close in a separate goroutine so `main` can keep receiving; closing after `wg.Wait()` in `main` would deadlock, because the senders block until someone receives.
<!-- /task -->

<!-- task -->
## Worker pool

The first line is the number of workers `k`; each following line is a number. Start `k` workers reading numbers from a jobs channel and sending `n*n` on a results channel. Sum all results with a `sync.Mutex`-free design (only `main` adds) and print `sum <total>` and `count <n>`.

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
	// your code here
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
**Theory.** A fixed number of workers reading one jobs channel caps how much runs at once. The sum stays correct without a mutex because only `main` touches it: values are handed over through the channel instead of shared.

**Practice.** Three closings in order: the feeder closes `jobs` when it has sent everything, workers end their `range`, and a helper closes `results` after `wg.Wait()`, which ends `main`'s loop.
<!-- /task -->
