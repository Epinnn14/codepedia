---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Nama mana yang cocok untuk method Ruby yang mengembalikan true atau false?
   - [x] `empty?`
   - [ ] `is_empty`
   - [ ] `isEmpty`
   > ? di akhir menandai predikat.
2. Apa itu guard clause?
   - [x] return lebih awal untuk kasus khusus di bagian atas method
   - [ ] Blok rescue
   - [ ] Method privat
   > Ia menjaga jalur utama tanpa indentasi.
3. Bagaimana "mengubah" field objek Data?
   - [x] `obj.with(field: value)` mengembalikan salinan yang diubah
   - [ ] `obj.field = value`
   - [ ] Tidak bisa disalin
   > Objek Data bersifat immutable.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi ditulis seperti C (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `def summary(nums)` dengan method Enumerable dan interpolasi. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat, lalu cetak ringkasannya.

```ruby starter
def summary(nums)
  # tulis kodemu di sini
  sum = 0
  max = -999_999_999_999
  evens = 0
  i = 0
  while i < nums.length
    sum = sum + nums[i]
    max = nums[i] if nums[i] > max
    evens = evens + 1 if nums[i] % 2 == 0
    i = i + 1
  end
  max_text = max == -999_999_999_999 ? "-" : max.to_s
  "count=" + nums.length.to_s + " sum=" + sum.to_s + " max=" + max_text + " evens=" + evens.to_s
end

nums = []
while (line = gets)
  value = Integer(line.strip, exception: false)
  nums << value if value
end
puts summary(nums)
```

```ruby solution
def summary(nums)
  "count=#{nums.size} sum=#{nums.sum} max=#{nums.max || '-'} evens=#{nums.count(&:even?)}"
end

nums = $stdin.each_line.filter_map { |line| Integer(line.strip, exception: false) }
puts summary(nums)
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Teori.** Penanda `-999_999_999_999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. `nums.max` mengembalikan `nil` untuk list kosong, jadi `|| '-'` menyatakan kondisi sebenarnya. `sum`, `count(&:even?)`, dan `filter_map` (map lalu buang `nil`) masing-masing menamai apa yang dilakukan kode lama secara manual.

**Praktik.** Satu string interpolasi menggantikan delapan panggilan `+` dan `to_s`.
<!-- /task -->

<!-- task -->
## Pesanan dengan nilai bawaan

Definisikan `Order = Data.define(:item, :qty, :express, :note)` dengan nilai bawaan keyword `item: "unknown"`, `qty: 1`, `express: false`, `note: nil` (override `initialize` lalu panggil `super`), dan `to_s` yang mengembalikan `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan. Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); mulai dari `Order.new` lalu terapkan setiap pasangan yang valid dengan `with`. Key yang tidak dikenal dan nilai yang buruk (`qty` harus bilangan bulat, `express` harus `true` atau `false`) diabaikan.

```ruby starter
Order = Data.define(:item, :qty, :express, :note) do
  # tulis kodemu di sini
end

while (line = gets)
  order = Order.new
  puts order
end
```

```ruby solution
Order = Data.define(:item, :qty, :express, :note) do
  def initialize(item: "unknown", qty: 1, express: false, note: nil) = super

  def to_s
    text = "#{qty}x #{item}"
    text += " (express)" if express
    text += " - #{note}" if note
    text
  end
end

def parse(key, value)
  case key
  when "item", "note" then { key.to_sym => value }
  when "qty" then (n = Integer(value, exception: false)) && { qty: n }
  when "express" then %w[true false].include?(value) && { express: value == "true" }
  end
end

while (line = gets)
  order = Order.new
  line.split.each do |pair|
    key, value = pair.split("=", 2)
    change = parse(key, value)
    order = order.with(**change) if change
  end
  puts order
end
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** Objek `Data` bersifat immutable, jadi setiap pasangan yang valid menghasilkan pesanan baru dengan `with(**change)`; double splat mengubah hash kecil itu menjadi argumen keyword. Nilai bawaan tinggal di satu tempat, `initialize` yang di-override, dan `super` meneruskan keyword-nya. `parse` mengembalikan `nil` atau `false` untuk apa pun yang tidak valid, jadi satu `if change` mengabaikannya.

**Praktik.** `to_s` menaruh aturan tampilan di samping datanya, sehingga `puts order` mencetak barisnya.
<!-- /task -->
