---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Setelah `val b = a` (sebuah MutableList), apa yang diubah `b.add(1)`?
   - [x] Satu list yang dirujuk keduanya
   - [ ] Hanya b
   - [ ] Tidak ada
   > a.toMutableList() akan menyalin.
2. Apa yang diperiksa `===`?
   - [x] Apakah dua referensi menunjuk ke objek yang sama
   - [ ] Nilai yang sama
   - [ ] Tipe yang sama
   > == memanggil equals.
3. Siapa yang membebaskan objek di JVM?
   - [x] Garbage collector, setelah objeknya tidak terjangkau
   - [ ] Kamu, dengan free()
   - [ ] use { }
   > use menutup sumber daya, bukan memori.
<!-- /quiz -->

<!-- task -->
## Stack berantai

Implementasikan stack berisi Int sebagai linked list: `class Node(val value: Int, val below: Node?)` dan `class LinkedStack` yang memegang node teratas dan ukurannya. Sediakan `push(v: Int)`, `pop(): Int?` dan `peek(): Int?` (keduanya `null` jika kosong), serta `size` yang hanya-baca. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <ukuran>`. Jangan memakai koleksi untuk stack-nya.

```kotlin starter
class Node(val value: Int, val below: Node?)

class LinkedStack {
    // tulis kodemu di sini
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
**Teori.** Setiap `Node` memegang referensi ke node di bawahnya, jadi stack-nya adalah rantai objek di heap. `push` membuat node yang menunjuk ke puncak lama; `pop` memindahkan `top` ke `top.below`. Node yang di-pop tidak terjangkau lagi, jadi garbage collector membebaskannya nanti. Node tidak pernah berubah; hanya `top` yang berubah.

**Praktik.** `val node = top ?: return null` menangani kasus kosong dalam satu baris, dan `node` bukan-null setelahnya.
<!-- /task -->

<!-- task -->
## Playlist bersama

Dua pengguna berbagi satu list: `val userA = mutableListOf<String>()` dan `val userB = userA`. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <true|false>` dari `userA === userB`.

```kotlin starter
fun main() {
    val userA = mutableListOf<String>()
    val userB = userA
    for (line in generateSequence(::readlnOrNull)) {
        val parts = line.split(" ", limit = 3)
        val list = if (parts[0] == "a") userA else userB
        // tulis kodemu di sini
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
**Teori.** `val userB = userA` menyalin referensinya, bukan list-nya, jadi lagu yang ditambah lewat `b` terlihat lewat `a`, dan `===` bernilai true karena kedua nama menjangkau objek yang sama. `MutableList.remove` menghapus kecocokan pertama dan mengembalikan `false` jika tidak ada.

**Praktik.** `split(" ", limit = 3)` berhenti setelah tiga potong, jadi judul lagu yang berisi spasi tetap utuh.
<!-- /task -->
