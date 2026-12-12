---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan Minitest dan RSpec, assertion dan expectation, menguji exception, fungsi bantu pemeriksa kecil, p, pp, dan binding.irb untuk debugging, serta RuboCop.
---

## Minitest dan RSpec

Ruby menyertakan **Minitest**: class tes mewarisi `Minitest::Test`, setiap method yang diawali `test_` adalah sebuah tes, dan assertion seperti `assert_equal harapan, hasil` dan `assert_raises(SomeError) { … }` memeriksa hasilnya. **RSpec** adalah pilihan populer lainnya, dengan blok `describe`/`it` dan `expect(hasil).to eq(harapan)`. Keduanya mencetak nilai harapan dan hasil ketika tes gagal. Runner-nya memakai thread, jadi di sini tesnya ditampilkan, tidak dijalankan.

```ruby
require "minitest/autorun"
require_relative "../lib/prices"

class PricesTest < Minitest::Test
  def test_ten_percent
    assert_equal 45_000, Prices.discount(50_000, 10)
  end

  def test_negative_percent_raises
    assert_raises(ArgumentError) { Prices.discount(100, -5) }
  end
end
```

```ruby
RSpec.describe Prices do
  it "takes ten percent off" do
    expect(Prices.discount(50_000, 10)).to eq(45_000)
  end

  it "rejects a negative percent" do
    expect { Prices.discount(100, -5) }.to raise_error(ArgumentError)
  end
end
# $ bundle exec rspec  ->  2 examples, 0 failures
```

## Fungsi bantu pemeriksa

Inti framework tes cukup beberapa baris: bandingkan, dan saat gagal cetak kedua nilai dengan `inspect` agar perbedaan seperti `"5"` dan `5` terlihat.

```ruby run
def discount(price, percent) = price - price * percent / 100

def initials(name) = name.split.map { |w| "#{w[0]}." }.join

$run = 0
$failed = 0
def check(name, got, want)
  $run += 1
  return if got == want

  $failed += 1
  puts "FAIL #{name}: got #{got.inspect}, want #{want.inspect}"
end

check("10% off", discount(50_000, 10), 45_000)
check("half of 999", discount(999, 50), 499)
check("initials", initials("budi santoso"), "B.S.")
check("one word", initials("Ana"), "A.")
puts "#{$run} run, #{$failed} failed"
```
```output
FAIL half of 999: got 500, want 499
FAIL initials: got "b.s.", want "B.S."
4 run, 2 failed
```

Dua pemeriksaan gagal dengan alasan berbeda. `discount(999, 50)` bernilai `500`, karena `999 * 50 / 100` membulatkan **potongannya** ke bawah, jadi harapannya yang salah. `initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `upcase`. Mencetak kedua nilai memberi tahu mana yang harus diperbaiki.

## Debugging dan linting

- `p` mencetak nilai dengan `inspect` lalu mengembalikannya, jadi bisa disisipkan ke dalam ekspresi; `pp` mencetak data bersarang dengan rapi.
- `binding.irb` (atau `binding.break` dari gem `debug`) menghentikan program dan membuka konsol berisi variabel lokal.
- Baca backtrace dari atas: pesan dan class-nya, lalu baris pertama yang ada di kodemu sendiri.
- **RuboCop** memeriksa gaya dan bug yang umum; `rubocop -a` memperbaiki banyak di antaranya secara otomatis.

```ruby run
def average(values)
  raise ArgumentError, "average needs at least one value" if values.empty?

  values.sum.fdiv(values.size)
end

total = p(average([2, 4, 9])) * 2
p total
pp({ id: 7, tags: ["home"], owner: { name: "Sari", city: "Bandung" } })
average([])
```
```output
5.0
10.0
{id: 7, tags: ["home"], owner: {name: "Sari", city: "Bandung"}}
main.rb:2:in 'Object#average': average needs at least one value (ArgumentError)
main.rb:10:in '<main>'
```

<!-- quiz -->
1. Di Minitest, bagaimana urutan argumen `assert_equal`?
   - [x] Harapan dulu, lalu hasil
   - [ ] Hasil dulu
   - [ ] Tidak berpengaruh
   > Menukarnya membuat pesan kegagalan menyesatkan.
2. Bagaimana RSpec memeriksa bahwa kode me-raise error?
   - [x] `expect { … }.to raise_error(SomeError)`
   - [ ] `expect(…).to eq(error)`
   - [ ] Tidak bisa
   > Perhatikan bloknya, bukan tanda kurung.
3. Apa yang dikembalikan `p value`?
   - [x] Nilai itu sendiri
   - [ ] nil
   - [ ] Sebuah string
   > puts mengembalikan nil.
4. Apa yang dilakukan RuboCop?
   - [x] Memeriksa gaya dan bug umum, dan bisa memperbaiki banyak di antaranya
   - [ ] Menjalankan tes
   - [ ] Memasang gem
   > rubocop -a memperbaiki otomatis.
<!-- /quiz -->
