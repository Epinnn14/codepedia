---
title: Ujian: File, module, dan gem
---

<!-- quiz -->
1. Apa yang dimuat `require_relative "money"`?
   - [x] money.rb di samping file saat ini, sekali saja
   - [ ] Gem bernama money
   - [ ] money.rb setiap kali dipanggil
   > require mencari gem di load path.
2. Bagaimana memanggil method class `c_to_f` pada module `Temperature`?
   - [x] `Temperature.c_to_f(20)`
   - [ ] `Temperature::new.c_to_f(20)`
   - [ ] `c_to_f(Temperature)`
   > Definisikan dengan def self.c_to_f.
3. Apa yang dijamin `bundle exec`?
   - [x] Program berjalan dengan versi gem di Gemfile.lock
   - [ ] Program berjalan lebih cepat
   - [ ] Gem diperbarui
   > Commit Gemfile.lock.
<!-- /quiz -->

<!-- task -->
## Modul suhu

Tulis `module Temperature` dengan method class `c_to_f`, `f_to_c`, dan `c_to_k` serta fungsi bantu `round1` (membulatkan ke satu desimal) yang disembunyikan dengan `private_class_method`. Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.

```ruby starter
module Temperature
  # tulis kodemu di sini
end

while (line = gets)
  value, conversion = line.split
end
```

```ruby solution
module Temperature
  def self.c_to_f(c) = round1(c * 9 / 5 + 32)
  def self.f_to_c(f) = round1((f - 32) * 5 / 9)
  def self.c_to_k(c) = round1(c + 273.15)

  def self.round1(x) = x.round(1)
  private_class_method :round1
end

while (line = gets)
  value, conversion = line.split
  x = Float(value)
  result =
    case conversion
    when "C>F" then Temperature.c_to_f(x)
    when "F>C" then Temperature.f_to_c(x)
    when "C>K" then Temperature.c_to_k(x)
    end
  puts result ? format("%.1f", result) : "unsupported"
end
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** Module mengelompokkan method yang berkaitan di bawah satu nama, dan `def self.…` membuatnya bisa dipanggil sebagai `Temperature.c_to_f`. `private_class_method :round1` menjauhkan fungsi bantu itu dari antarmuka publik, sehingga pemanggil tidak bisa bergantung padanya. `Float#round(1)` membulatkan setengah menjauhi nol.

**Praktik.** `case` tanpa `else` mengembalikan `nil` untuk konversi yang tidak dikenal, dan `puts` mengubahnya menjadi `unsupported`.
<!-- /task -->

<!-- task -->
## Class inventaris

Di dalam `module Store`, tulis `class Inventory` dengan hash stok privat dan method publik `add(item, qty)`, `take(item, qty)` (mengembalikan false dan tidak berubah jika stok kurang), dan `report` (pasangan `item:jumlah` digabung spasi, terurut menurut item, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.

```ruby starter
module Store
  class Inventory
    # tulis kodemu di sini
  end
end

inventory = Store::Inventory.new
while (line = gets)
  command, item, qty = line.split
end
```

```ruby solution
module Store
  class Inventory
    def initialize
      @stock = Hash.new(0)
    end

    def add(item, qty)
      @stock[item] += qty
    end

    def take(item, qty)
      return false if @stock[item] < qty

      @stock[item] -= qty
      @stock.delete(item) if @stock[item].zero?
      true
    end

    def report
      return "empty" if @stock.empty?

      @stock.sort.map { |item, qty| "#{item}:#{qty}" }.join(" ")
    end
  end
end

inventory = Store::Inventory.new
while (line = gets)
  command, item, qty = line.split
  if command == "add"
    inventory.add(item, qty.to_i)
  elsif !inventory.take(item, qty.to_i)
    puts "no"
  end
end
puts inventory.report
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Teori.** `Store::Inventory` tinggal di namespace-nya sendiri, dan `@stock` hanya bisa dijangkau lewat `add` dan `take`, yang menjaga aturan "tidak pernah di bawah nol". `Hash.new(0)` membaca item yang tidak ada sebagai 0, jadi `take` tidak butuh kasus khusus untuk item yang tidak dikenal. Menghapus item yang mencapai nol berarti `report` tidak perlu menyaring.

**Praktik.** `sort` pada hash mengembalikan pasangan `[key, value]` yang terurut menurut key.
<!-- /task -->
