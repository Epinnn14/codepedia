---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. After `b = a` (an array), what does `b = [0]` change?
   - [x] Only what the name b refers to
   - [ ] The array a refers to
   - [ ] Both
   > b << 0 would change the shared array.
2. What does `a.equal?(b)` test?
   - [x] Whether a and b are the very same object
   - [ ] Whether their values are equal
   - [ ] Whether they have the same class
   > == compares values.
3. When does Ruby free an object's memory?
   - [x] When the garbage collector finds nothing refers to it
   - [ ] When you call free
   - [ ] At the end of each method
   > A growing cache keeps objects alive.
<!-- /quiz -->

<!-- task -->
## Linked stack

Implement a stack of integers as a linked list: `Node = Data.define(:value, :below)` (immutable nodes) and `class LinkedStack` holding the top node and a size. Provide `push(v)`, `pop` and `peek` (both return `nil` when empty) and `size`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <size>`. Do not use an Array for the stack.

```ruby starter
Node = Data.define(:value, :below)

class LinkedStack
  # your code here
end

stack = LinkedStack.new
while (line = gets)
  command, n = line.split
end
puts "left #{stack.size}"
```

```ruby solution
Node = Data.define(:value, :below)

class LinkedStack
  attr_reader :size

  def initialize
    @top = nil
    @size = 0
  end

  def push(v)
    @top = Node.new(v, @top)
    @size += 1
  end

  def pop
    return nil unless @top

    value = @top.value
    @top = @top.below
    @size -= 1
    value
  end

  def peek = @top&.value
end

stack = LinkedStack.new
while (line = gets)
  command, n = line.split
  case command
  when "push" then stack.push(n.to_i)
  when "pop" then puts((v = stack.pop) ? "popped #{v}" : "empty")
  else puts((v = stack.peek) ? "peeked #{v}" : "empty")
  end
end
puts "left #{stack.size}"
```

```tests
in:
push 1
push 2
peek
pop
pop
pop
out:
peeked 2
popped 2
popped 1
empty
left 0
---
in:
peek
push 5
push 6
push 7
pop
out:
empty
popped 7
left 2
---
in:
push -3
out:
left 1
```

<!-- explain -->
**Theory.** Each `Node` refers to the node below it, so the stack is a chain of objects. `push` creates a node pointing at the old top; `pop` moves `@top` to `@top.below`. The popped node is no longer referenced, so the garbage collector reclaims it later; nodes never change, only `@top` does.

**Practice.** `@top&.value` returns `nil` for an empty stack without an `if`, and `nil` is falsy for the caller's check.
<!-- /task -->

<!-- task -->
## Shared playlist

Two users share one array: `user_a = []` and `user_b = user_a`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <true|false>` from `user_a.equal?(user_b)`.

```ruby starter
user_a = []
user_b = user_a
while (line = gets)
  user, command, song = line.chomp.split(" ", 3)
  list = user == "a" ? user_a : user_b
  # your code here
end
puts "same #{user_a.equal?(user_b)}"
```

```ruby solution
user_a = []
user_b = user_a
while (line = gets)
  user, command, song = line.chomp.split(" ", 3)
  list = user == "a" ? user_a : user_b
  case command
  when "add"
    list << song
  when "remove"
    index = list.index(song)
    index ? list.delete_at(index) : puts("not found")
  else
    puts "#{user}: #{list.empty? ? 'empty' : list.join(', ')}"
  end
end
puts "same #{user_a.equal?(user_b)}"
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
same true
---
in:
b show
a remove X
out:
b: empty
not found
same true
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
same true
```

<!-- explain -->
**Theory.** `user_b = user_a` copies the reference, so both names reach one array: a song added through `b` is visible through `a`, and `equal?` is true. `delete(song)` would remove **every** copy, so the first match is found with `index` and removed with `delete_at`.

**Practice.** `split(" ", 3)` stops after three pieces, so a song title with spaces stays whole.
<!-- /task -->
