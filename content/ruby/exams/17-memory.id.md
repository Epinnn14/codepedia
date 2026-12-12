---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Setelah `b = a` (sebuah array), apa yang diubah `b = [0]`?
   - [x] Hanya apa yang dirujuk nama b
   - [ ] Array yang dirujuk a
   - [ ] Keduanya
   > b << 0 akan mengubah array bersama itu.
2. Apa yang diuji `a.equal?(b)`?
   - [x] Apakah a dan b adalah objek yang persis sama
   - [ ] Apakah nilainya sama
   - [ ] Apakah class-nya sama
   > == membandingkan nilai.
3. Kapan Ruby membebaskan memori sebuah objek?
   - [x] Ketika garbage collector menemukan tidak ada yang merujuknya
   - [ ] Ketika kamu memanggil free
   - [ ] Di akhir setiap method
   > Cache yang terus membesar membuat objek tetap hidup.
<!-- /quiz -->

<!-- task -->
## Stack berantai

Implementasikan stack berisi bilangan bulat sebagai linked list: `Node = Data.define(:value, :below)` (node yang immutable) dan `class LinkedStack` yang memegang node teratas dan ukurannya. Sediakan `push(v)`, `pop` dan `peek` (keduanya mengembalikan `nil` jika kosong), serta `size`. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <ukuran>`. Jangan memakai Array untuk stack-nya.

```ruby starter
Node = Data.define(:value, :below)

class LinkedStack
  # tulis kodemu di sini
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
**Teori.** Setiap `Node` merujuk ke node di bawahnya, jadi stack-nya adalah rantai objek. `push` membuat node yang menunjuk ke puncak lama; `pop` memindahkan `@top` ke `@top.below`. Node yang di-pop tidak dirujuk lagi, jadi garbage collector mengambilnya kembali nanti; node tidak pernah berubah, hanya `@top` yang berubah.

**Praktik.** `@top&.value` mengembalikan `nil` untuk stack kosong tanpa `if`, dan `nil` bernilai falsy untuk pemeriksaan di pemanggil.
<!-- /task -->

<!-- task -->
## Playlist bersama

Dua pengguna berbagi satu array: `user_a = []` dan `user_b = user_a`. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <true|false>` dari `user_a.equal?(user_b)`.

```ruby starter
user_a = []
user_b = user_a
while (line = gets)
  user, command, song = line.chomp.split(" ", 3)
  list = user == "a" ? user_a : user_b
  # tulis kodemu di sini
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
**Teori.** `user_b = user_a` menyalin referensinya, jadi kedua nama menjangkau satu array: lagu yang ditambah lewat `b` terlihat lewat `a`, dan `equal?` bernilai true. `delete(song)` akan menghapus **setiap** salinan, jadi kecocokan pertama dicari dengan `index` lalu dihapus dengan `delete_at`.

**Praktik.** `split(" ", 3)` berhenti setelah tiga potong, jadi judul lagu yang berisi spasi tetap utuh.
<!-- /task -->
