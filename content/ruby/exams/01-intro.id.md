---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Baris mana yang mencetak `Hi` diikuti baris baru?
   - [x] `puts "Hi"`
   - [ ] `print "Hi"`
   - [ ] `echo "Hi"`
   > print tidak menambahkan baris baru.
2. Apa hasil evaluasi `"#{1 + 2}"`?
   - [x] "3"
   - [ ] "#{1 + 2}"
   - [ ] 3 sebagai Integer
   > Interpolasi selalu menghasilkan String.
3. Sebuah program mencetak dua baris, lalu me-raise exception yang tidak di-rescue. Apa yang terlihat?
   - [x] Dua baris itu, lalu pesan error dan class-nya
   - [ ] Hanya error-nya
   - [ ] Tidak ada
   > Sebaliknya, syntax error menghentikan semuanya sebelum berjalan.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Ruby.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.

```ruby starter
name = gets.chomp
# tulis kodemu di sini
puts name
```

```ruby solution
name = gets.chomp
puts "Hello, #{name}!"
puts "Welcome to Ruby."
puts "#{name} has #{name.length} characters."
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Ruby.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Ruby.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to Ruby.
Al has 2 characters.
```

<!-- explain -->
**Teori.** `gets` mengembalikan seluruh baris beserta baris barunya, dan `chomp` membuangnya, jadi nama berspasi tetap utuh dan panjangnya benar. Interpolasi mengevaluasi ekspresi apa pun di dalam `#{ }`, termasuk pemanggilan method seperti `name.length`.

**Praktik.** `puts` menambahkan baris baru, jadi tidak butuh `\n`.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```ruby starter
name = gets.chomp
# tulis kodemu di sini
puts "| #{name} |"
```

```ruby solution
name = gets.chomp
edge = "+#{'-' * (name.length + 2)}+"
puts edge, "| #{name} |", edge
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** `'-' * n` mengulang string sebanyak n kali, dan interpolasi membangun garis tepinya dalam satu ekspresi. Membangunnya sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

**Praktik.** `puts` dengan beberapa argumen mencetak masing-masing di barisnya sendiri.
<!-- /task -->
