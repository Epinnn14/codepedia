---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. A function receives an object and sets one of its properties. Does the caller see it?
   - [x] Yes, both hold a handle to the same object
   - [ ] No, objects are copied
   - [ ] Only with &
   > Arrays, by contrast, are copied.
2. What does copy-on-write mean for `$b = $a;` with a big array?
   - [x] Nothing is copied until one of them changes
   - [ ] The array is copied at once
   - [ ] Both share it forever
   > Assignment stays cheap.
3. When is an object without cycles freed?
   - [x] As soon as no variable refers to it
   - [ ] At the end of the script only
   - [ ] When you call free()
   > Cycles wait for the cycle collector.
<!-- /quiz -->

<!-- task -->
## Linked stack

Implement a stack of ints as a linked list: `final class Node` with readonly `int $value` and `?Node $next`, and `final class LinkedStack` holding the top node and a count. Provide `push(int $v): void`, `pop(): ?int`, `peek(): ?int` and `count(): int`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <count>`. Do not use PHP arrays for the stack.

```php starter
<?php
final class Node
{
    public function __construct(public readonly int $value, public readonly ?Node $next) {}
}

final class LinkedStack
{
    // your code here
    public function count(): int
    {
        return 0;
    }
}

$stack = new LinkedStack();
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
}
echo "left ", $stack->count(), "\n";
```

```php solution
<?php
final class Node
{
    public function __construct(public readonly int $value, public readonly ?Node $next) {}
}

final class LinkedStack
{
    private ?Node $top = null;
    private int $size = 0;

    public function push(int $v): void
    {
        $this->top = new Node($v, $this->top);
        $this->size++;
    }

    public function pop(): ?int
    {
        if ($this->top === null) {
            return null;
        }
        $value = $this->top->value;
        $this->top = $this->top->next;
        $this->size--;
        return $value;
    }

    public function peek(): ?int
    {
        return $this->top?->value;
    }

    public function count(): int
    {
        return $this->size;
    }
}

$stack = new LinkedStack();
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
    $result = match ($p[0]) {
        "push" => $stack->push((int) $p[1]),
        "pop" => ($v = $stack->pop()) === null ? "empty" : "popped $v",
        default => ($v = $stack->peek()) === null ? "empty" : "peeked $v",
    };
    if ($result !== null) {
        echo $result, "\n";
    }
}
echo "left ", $stack->count(), "\n";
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
**Theory.** Each `Node` holds a handle to the next one, so the stack is a chain of objects. `push` creates a node pointing at the old top; `pop` moves `$top` to `$top->next`. The popped node is no longer referenced, so its reference count reaches zero and PHP frees it at once. Readonly properties make each node immutable; only `$top` changes.

**Practice.** `?int` says "maybe no value" without a magic number, and `$this->top?->value` gives `null` for an empty stack.
<!-- /task -->

<!-- task -->
## Shared playlist

Two users share one playlist object: `$userA = new Playlist(); $userB = $userA;`. `Playlist` keeps a private array of songs with `add`, `remove` (returns false when the song is missing) and `songs`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <true|false>` from `$userA === $userB`.

```php starter
<?php
final class Playlist
{
    // your code here
}

$userA = new Playlist();
$userB = $userA;
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line), 3);
    $playlist = $p[0] === "a" ? $userA : $userB;
}
echo "same ", var_export($userA === $userB, true), "\n";
```

```php solution
<?php
final class Playlist
{
    /** @var list<string> */
    private array $songs = [];

    public function add(string $song): void
    {
        $this->songs[] = $song;
    }

    public function remove(string $song): bool
    {
        $i = array_search($song, $this->songs, true);
        if ($i === false) {
            return false;
        }
        array_splice($this->songs, $i, 1);
        return true;
    }

    public function songs(): array
    {
        return $this->songs;
    }
}

$userA = new Playlist();
$userB = $userA;
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line), 3);
    $playlist = $p[0] === "a" ? $userA : $userB;
    if ($p[1] === "add") {
        $playlist->add($p[2]);
    } elseif ($p[1] === "remove") {
        if (!$playlist->remove($p[2])) {
            echo "not found\n";
        }
    } else {
        $songs = $playlist->songs();
        echo "$p[0]: ", $songs === [] ? "empty" : implode(", ", $songs), "\n";
    }
}
echo "same ", var_export($userA === $userB, true), "\n";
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
**Theory.** `$userB = $userA;` copies the object handle, so both variables reach one `Playlist`: a song added through `b` is visible through `a`, and `===` is true because it is the same instance. If `Playlist` were a plain array, the assignment would have made an independent copy. `songs()` returns the array by value, so callers cannot change the list behind the object's back.

**Practice.** `array_search(…, true)` compares strictly and `array_splice` removes the element and renumbers the list.
<!-- /task -->
