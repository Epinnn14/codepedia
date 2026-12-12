---
title: Exam: Concurrency
---

<!-- quiz -->
1. What does `fiber.resume` do?
   - [x] Runs the fiber until its next Fiber.yield or its end
   - [ ] Starts a thread
   - [ ] Restarts it from the top
   > alive? tells whether it has finished.
2. Why do Ruby threads speed up many HTTP calls but not number crunching?
   - [x] The GVL is released while waiting for I/O
   - [ ] HTTP is faster
   - [ ] Threads only work for strings
   > Use processes for CPU-heavy work.
3. What does `mutex.synchronize { … }` guarantee?
   - [x] Only one thread runs the block at a time
   - [ ] The block runs faster
   - [ ] The block runs in a fiber
   > Every thread must use the same mutex.
<!-- /quiz -->

<!-- task -->
## Round-robin scheduler

Simulate cooperative tasks with Fibers. Each input line is `name work`. Write `def job(work)` returning a `Fiber` that, for each slice of at most 3 units, yields `[ran, left]`. The scheduler resumes every unfinished job once per round, in input order, and prints `<name> ran <units>, <left> left`; when a slice leaves 0, it also prints `<name> finished at round <r>` and drops the job. Finish with `rounds <r>`.

```ruby starter
def job(work)
  Fiber.new do
    # your code here
  end
end

jobs = $stdin.each_line.map do |line|
  name, work = line.split
  [name, job(work.to_i)]
end
round = 0
puts "rounds #{round}"
```

```ruby solution
def job(work)
  Fiber.new do
    while work.positive?
      slice = [3, work].min
      work -= slice
      Fiber.yield [slice, work]
    end
  end
end

jobs = $stdin.each_line.map do |line|
  name, work = line.split
  [name, job(work.to_i)]
end
round = 0
until jobs.empty?
  round += 1
  jobs.reject! do |name, fiber|
    ran, left = fiber.resume
    puts "#{name} ran #{ran}, #{left} left"
    next false unless left.zero?

    puts "#{name} finished at round #{round}"
    true
  end
end
puts "rounds #{round}"
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Theory.** A Fiber runs until `Fiber.yield` and then pauses with `work` remembered; the next `resume` continues right after it. Resuming every job once per round is cooperative multitasking in one thread. Yielding `[ran, left]` lets the scheduler see that a job is done in the same round.

**Practice.** `reject!` with a block that returns `true` for finished jobs removes them while iterating, safely.
<!-- /task -->

<!-- task -->
## Guarded visit counters

Write `class VisitCounter` for the pages `/home`, `/shop`, `/cart`, `/help`, safe to call from many threads: a `Mutex` guards a hash of counts, and `hit(path)` returns the page's new count, or `nil` for an unknown path, doing the read and the update inside `synchronize`. Each input line is a path: print `<path> #<n>` or `<path> 404`. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.

```ruby starter
class VisitCounter
  PAGES = %w[/home /shop /cart /help].freeze

  # your code here
end

counter = VisitCounter.new
while (line = gets)
  path = line.strip
end
```

```ruby solution
class VisitCounter
  PAGES = %w[/home /shop /cart /help].freeze

  def initialize
    @lock = Mutex.new
    @counts = PAGES.to_h { |page| [page, 0] }
  end

  def hit(path)
    return nil unless @counts.key?(path)

    @lock.synchronize { @counts[path] += 1 }
  end

  def report
    @lock.synchronize { @counts.select { |_, n| n.positive? } }
  end
end

counter = VisitCounter.new
while (line = gets)
  path = line.strip
  n = counter.hit(path)
  puts n ? "#{path} ##{n}" : "#{path} 404"
end
report = counter.report
report.each { |page, n| puts "#{page} #{n}" }
puts "total #{report.values.sum}"
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Theory.** `@counts[path] += 1` is a read, an add and a write; two threads could both read 1 and both write 2. Inside `@lock.synchronize { … }` only one thread at a time runs the block, and the block's value (the new count) is returned, so each caller gets its own number. The hash keeps the pages in list order because it was built from `PAGES`.

**Practice.** `PAGES.to_h { |page| [page, 0] }` builds the starting counts in one line.
<!-- /task -->
