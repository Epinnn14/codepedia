---
title: Concurrency
level: advanced
minutes: 25
summary: Threads and the global VM lock, Mutex and Queue, Fibers and enumerators as coroutines, the fiber scheduler for non-blocking I/O, Ractors, and how Ruby web servers scale.
---

## Threads and the GVL

`Thread.new { … }` runs a block concurrently. The standard Ruby interpreter has a **global VM lock (GVL)**: only one thread runs Ruby code at a time, but a thread waiting for I/O (network, disk, `sleep`) releases it, so threads speed up I/O-heavy work such as many HTTP calls. Shared data still needs a `Mutex`, and a `Queue` passes work between threads safely. Threads are not available in this browser build, so this example is for reading.

```ruby
counter = 0
lock = Mutex.new
threads = 4.times.map do
  Thread.new do
    1_000.times { lock.synchronize { counter += 1 } }
  end
end
threads.each(&:join)
puts counter # 4000

jobs = Queue.new
%w[a.jpg b.jpg c.jpg].each { |f| jobs << f }
jobs.close
workers = 2.times.map { Thread.new { while (f = jobs.pop) do puts "resize #{f}" end } }
workers.each(&:join)
```

## Fibers: cooperative tasks

A **Fiber** is a block of code that can pause itself with `Fiber.yield` and be resumed later, keeping its local state. Several fibers advanced in turn give cooperative multitasking in one thread. Ruby 3's **fiber scheduler** (used by the `async` gem and Falcon) builds on this: when a fiber waits for I/O, the scheduler runs another one, so thousands of connections can be served without threads.

<!-- diagram: event-loop -->

```ruby run
def job(name, steps)
  Fiber.new do
    1.upto(steps) { |i| Fiber.yield "#{name} step #{i}/#{steps}" }
    nil
  end
end

jobs = [job("download", 3), job("resize", 2), job("email", 1)]
tick = 0
until jobs.empty?
  tick += 1
  jobs.each do |fiber|
    message = fiber.resume
    puts "tick #{tick}: #{message}" if message
  end
  jobs.select!(&:alive?)
end
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

An `Enumerator` is built the same way: its block runs until it produces a value with `<<`, then pauses. That is why `next` on an enumerator returns one value at a time.

## Ractors and processes

**Ractors** (Ruby 3.0, still experimental) run Ruby code in parallel on several cores by isolating their objects: they share nothing mutable and communicate by sending messages. In production, Ruby web servers such as Puma run several **processes** (workers), each with a few threads, so a multi-core server is fully used. Background jobs go to a queue processed by Sidekiq or Solid Queue.

```ruby run
ticket = Enumerator.new do |y|
  n = 0
  loop { y << "T#{n += 1}" }
end
p ticket.next, ticket.next, ticket.next

visits = Hash.new(0)
log = []
%w[/home /shop /home].each do |path|
  visits[path] += 1
  log << "#{path} ##{visits[path]}"
end
p log, visits
```
```output
"T1"
"T2"
"T3"
["/home #1", "/shop #1", "/home #2"]
{"/home" => 2, "/shop" => 1}
```

<!-- quiz -->
1. What does the GVL mean for CPU-heavy Ruby threads?
   - [x] Only one runs Ruby code at a time, so they do not speed it up
   - [ ] They run on all cores
   - [ ] They cannot be created
   > I/O waits release the lock.
2. What does `Fiber.yield` do?
   - [x] Pauses the fiber and hands a value to whoever resumed it
   - [ ] Ends the program
   - [ ] Starts a thread
   > resume continues it.
3. Why use `lock.synchronize { counter += 1 }` with threads?
   - [x] counter += 1 is read, add, write and could lose updates
   - [ ] It is faster
   - [ ] Ruby requires it
   > Even with the GVL, a switch can happen between steps.
4. How does Puma use a multi-core server?
   - [x] Several worker processes, each with threads
   - [ ] One thread
   - [ ] Ractors only
   > Processes do not share the GVL.
<!-- /quiz -->
