---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 30
summary: Variabel sebagai referensi, object_id dan equal?, mengubah dibanding memberi nilai baru, dup dan clone sebagai salinan dangkal, salinan dalam, freeze, garbage collector, dan WeakRef.
---

## Variabel merujuk ke objek

Setiap variabel Ruby memegang **referensi** ke sebuah objek. Memberikan nilai (`b = a`) menyalin referensinya, jadi kedua nama menjangkau objek yang sama, dan **mengubah** objek itu lewat satu nama (`b << 4`) terlihat lewat nama lainnya. **Memberi nilai baru** ke sebuah nama (`b = [9]`) hanya mengarahkan nama itu ke tempat lain. `equal?` (atau membandingkan `object_id`) memberi tahu apakah dua nama adalah objek yang sama. Bilangan bulat kecil, symbol, `nil`, `true`, dan `false` bersifat immutable, jadi membaginya selalu aman.

<!-- diagram: names-objects -->

```ruby run
a = [1, 2, 3]
b = a
b << 4
p a, a.equal?(b)
b = [9]
p a, b

def add_song(list) = list << "Kopi Dangdut"   # the caller sees this
def replace(list) = (list = ["new"])          # only the local name changes

songs = ["Bengawan Solo"]
add_song(songs)
replace(songs)
p songs

greeting = "hi"
shout = greeting.upcase    # a new string
greeting2 = greeting
greeting2 << "!"           # mutates the shared string
p greeting, shout
```
```output
[1, 2, 3, 4]
true
[1, 2, 3, 4]
[9]
["Bengawan Solo", "Kopi Dangdut"]
"hi!"
"HI"
```

## Salinan dangkal dan dalam

`dup` dan `clone` menyalin sebuah objek, tetapi hanya satu tingkat: array yang disalin tetap memegang objek di dalamnya yang **sama**, jadi mengubah string atau hash di dalamnya mengubahnya di kedua tempat. Untuk **salinan dalam**, salin setiap tingkat sendiri (`map(&:dup)`), atau lakukan bolak-balik lewat `Marshal.dump`/`Marshal.load` untuk data biasa. `clone` juga mempertahankan status beku; `dup` tidak.

<!-- diagram: shallow-copy -->

```ruby run
playlist = { name: "road trip", songs: ["Bengawan Solo"] }
shallow = playlist.dup
shallow[:name] = "copy"
shallow[:songs] << "Kopi Dangdut"
p playlist

deep = Marshal.load(Marshal.dump(playlist))
deep[:songs] << "Rayuan Pulau Kelapa"
p playlist[:songs].size, deep[:songs].size

frozen = "fixed".freeze
p frozen.dup.frozen?, frozen.clone.frozen?
rows = [[1, 2], [3, 4]].freeze
rows[0] << 99   # freeze is shallow too
p rows
rows << [5]
```
```output
{name: "road trip", songs: ["Bengawan Solo", "Kopi Dangdut"]}
2
3
false
true
[[1, 2, 99], [3, 4]]
main.rb:16:in '<main>': can't modify frozen Array: [[1, 2, 99], [3, 4]] (FrozenError)
```

`freeze` juga dangkal: array luarnya tidak bisa berubah, tetapi array di dalamnya bisa.

## Garbage collection

Ruby membebaskan memori secara otomatis: **garbage collector** menemukan objek yang tidak dirujuk apa pun lagi dan mengambilnya kembali. Kamu tidak pernah membebaskan memori secara manual, tetapi kamu bisa membuatnya tetap hidup tanpa sengaja, misalnya di konstanta atau cache yang hanya terus membesar. `ObjectSpace` dan `GC.stat` menunjukkan apa yang dipegang proses, dan `WeakRef` merujuk ke sebuah objek tanpa membuatnya tetap hidup.

```ruby run
require "weakref"
require "objspace"

CACHE = {}
def remember(key) = CACHE[key] ||= "value for #{key}" * 100

1_000.times { |i| remember(i) }
p CACHE.size, ObjectSpace.memsize_of(CACHE) > 0
CACHE.clear    # without this, the cache keeps every value alive

big = "x" * 1_000_000
ref = WeakRef.new(big)
p ref.weakref_alive?, ref.size
big = nil
p GC.count >= 0
```
```output
1000
true
true
1000000
true
```

<!-- quiz -->
1. Setelah `b = a` dengan sebuah array, apa yang diubah `b << 1`?
   - [x] Satu array yang dirujuk kedua nama
   - [ ] Hanya b
   - [ ] Tidak ada
   > b = [1] hanya memindahkan nama b.
2. Apa yang disalin `dup` untuk array berisi string?
   - [x] Array-nya, tetapi objek string-nya sama
   - [ ] Semuanya, secara dalam
   - [ ] Tidak ada
   > map(&:dup) juga menyalin string-nya.
3. Apakah `freeze` bersifat dalam?
   - [x] Tidak, objek di dalamnya masih bisa berubah
   - [ ] Ya
   - [ ] Hanya untuk hash
   > Bekukan setiap tingkat untuk immutability penuh.
4. Bagaimana program bisa membuat memori tetap hidup tanpa sengaja?
   - [x] Konstanta atau cache yang terus membesar
   - [ ] Memakai variabel lokal
   - [ ] Memanggil GC.start
   > Objek yang masih dirujuk tidak pernah dikumpulkan.
<!-- /quiz -->
