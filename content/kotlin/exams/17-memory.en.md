---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. After `val b = a` (a MutableList), what does `b.add(1)` change?
   - [x] The one list both refer to
   - [ ] Only b
   - [ ] Nothing
   > a.toMutableList() would copy.
2. What does `===` check?
   - [x] Whether two references point at the same object
   - [ ] Equal values
   - [ ] Equal types
   > == calls equals.
3. Who frees objects on the JVM?
   - [x] The garbage collector, once they are unreachable
   - [ ] You, with free()
   - [ ] use { }
   > use closes resources, not memory.
<!-- /quiz -->

<!-- task -->
## Linked stack

Implement a stack of Ints as a linked list: `class Node(val value: Int, val below: Node?)` and `class LinkedStack` holding the top node and a size. Provide `push(v: Int)`, `pop(): Int?` and `peek(): Int?` (both `null` when empty) and a read-only `size`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <size>`. Do not use a collection for the stack.

```kotlin starter
class Node(val value: Int, val below: Node?)

class LinkedStack {
    // your code here
    val size: Int = 0
}

fun main() {
    val stack = LinkedStack()
    for (line in generateSequence(::readlnOrNull)) {
        val parts = line.split(" ")
    }
    println("left ${stack.size}")
}
```

```kotlin solution
class Node(val value: Int, val below: Node?)

class LinkedStack {
    private var top: Node? = null
    var size = 0
        private set

    fun push(v: Int) {
        top = Node(v, top)
        size++
    }

    fun pop(): Int? {
        val node = top ?: return null
        top = node.below
        size--
        return node.value
    }

    fun peek(): Int? = top?.value
}

fun main() {
    val stack = LinkedStack()
    for (line in generateSequence(::readlnOrNull)) {
        val parts = line.split(" ")
        when (parts[0]) {
            "push" -> stack.push(parts[1].toInt())
            "pop" -> println(stack.pop()?.let { "popped $it" } ?: "empty")
            else -> println(stack.peek()?.let { "peeked $it" } ?: "empty")
        }
    }
    println("left ${stack.size}")
}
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
**Theory.** Each `Node` holds a reference to the node below it, so the stack is a chain of objects on the heap. `push` creates a node pointing at the old top; `pop` moves `top` to `top.below`. The popped node is no longer reachable, so the garbage collector frees it later. Nodes never change; only `top` does.

**Practice.** `val node = top ?: return null` handles the empty case in one line, and `node` is non-null afterwards.
<!-- /task -->

<!-- task -->
## Shared playlist

Two users share one list: `val userA = mutableListOf<String>()` and `val userB = userA`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <true|false>` from `userA === userB`.

```kotlin starter
fun main() {
    val userA = mutableListOf<String>()
    val userB = userA
    for (line in generateSequence(::readlnOrNull)) {
        val parts = line.split(" ", limit = 3)
        val list = if (parts[0] == "a") userA else userB
        // your code here
    }
    println("same ${userA === userB}")
}
```

```kotlin solution
fun main() {
    val userA = mutableListOf<String>()
    val userB = userA
    for (line in generateSequence(::readlnOrNull)) {
        val parts = line.split(" ", limit = 3)
        val list = if (parts[0] == "a") userA else userB
        when (parts[1]) {
            "add" -> list.add(parts[2])
            "remove" -> if (!list.remove(parts[2])) println("not found")
            else -> println("${parts[0]}: ${if (list.isEmpty()) "empty" else list.joinToString(", ")}")
        }
    }
    println("same ${userA === userB}")
}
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
**Theory.** `val userB = userA` copies the reference, not the list, so a song added through `b` is visible through `a`, and `===` is true because both names reach the same object. `MutableList.remove` deletes the first match and returns `false` when there was none.

**Practice.** `split(" ", limit = 3)` stops after three pieces, so a song title with spaces stays whole.
<!-- /task -->
