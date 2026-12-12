---
title: File, module, dan gem
level: intermediate
minutes: 25
summary: Memecah kode dengan require dan require_relative, module sebagai namespace, module function, konstanta dan ::, fungsi bantu privat, serta memasang gem dengan Bundler.
---

## require dan require_relative

`require_relative "money"` memuat `money.rb` dari folder yang sama dengan file saat ini, sekali saja; `require "json"` memuat pustaka dari load path Ruby (pustaka standar atau gem yang terpasang). Semua yang didefinisikan sebuah file di tingkat atas (class, module, method) tersedia setelah file itu dimuat. Sebuah proyek biasanya menaruh kodenya di `lib/` dan titik masuknya di `bin/` atau `main.rb`.

```ruby run
File.write("money.rb", <<~'RUBY')
  module Money
    def self.rupiah(amount) = "Rp" + amount.to_s.reverse.scan(/\d{1,3}/).join(".").reverse
  end
RUBY

require_relative "money"
p require_relative("money") # false: already loaded
puts Money.rupiah(1_250_000)
require "json"
puts JSON.generate({ shop: "Warung Sari" })
```
```output
false
Rp1.250.000
{"shop":"Warung Sari"}
```

Contoh ini menulis `money.rb` lebih dulu agar bisa berjalan sendiri; di sebuah proyek file itu sudah ada di samping `main.rb`.

## Module sebagai namespace

`module` mengelompokkan class, method, dan konstanta di bawah satu nama, sehingga dua pustaka sama-sama bisa punya class `Invoice`: `Billing::Invoice` dan `Shipping::Invoice`. `::` menjangkau ke dalam module. Module juga bisa berisi method bantu: `module_function` membuatnya bisa dipanggil sebagai `Temperature.c_to_f`, dan `private_class_method` menyembunyikan fungsi bantu yang bukan bagian dari antarmuka publik.

```ruby run
module Billing
  VAT = 0.11

  class Invoice
    attr_reader :total
    def initialize(total) = @total = total
    def vat = (total * VAT).floor
  end
end

module Shipping
  class Invoice
    attr_reader :courier
    def initialize(courier) = @courier = courier
  end
end

module Temperature
  def self.c_to_f(c) = round1(c * 9.0 / 5 + 32)
  def self.f_to_c(f) = round1((f - 32) * 5.0 / 9)

  def self.round1(x) = x.round(1)
  private_class_method :round1
end

bill = Billing::Invoice.new(100_000)
puts "#{bill.class} #{bill.total} vat #{bill.vat}, #{Shipping::Invoice.new('JNE').courier}"
puts Billing::VAT, Temperature.c_to_f(36.6), Temperature.f_to_c(98.6)
Temperature.round1(2.345)
```
```output
Billing::Invoice 100000 vat 11000, JNE
0.11
97.9
37.0
main.rb:29:in '<main>': private method 'round1' called for module Temperature (NoMethodError)
```

## Gem dan Bundler

Pustaka dikemas sebagai **gem** dan diterbitkan di rubygems.org. Sebuah proyek mendaftarnya di `Gemfile`; `bundle install` memasangnya dan menulis versi tepatnya ke `Gemfile.lock`, dan `bundle exec ruby main.rb` (atau `require "bundler/setup"`) berjalan dengan tepat versi-versi itu. Commit kedua file itu.

```ruby
# Gemfile
source "https://rubygems.org"

ruby "~> 3.4"
gem "httparty", "~> 0.22"

group :test do
  gem "rspec", "~> 3.13"
end
```

```text
$ bundle install
$ bundle exec ruby main.rb
$ bundle add dotenv        # adds the gem to the Gemfile and installs it
```

<!-- quiz -->
1. Apa beda `require` dan `require_relative`?
   - [x] require_relative mencari path dari folder file saat ini
   - [ ] Tidak ada
   - [ ] require memuat setiap kali
   > require mencari di load path.
2. Bagaimana menjangkau `Invoice` di dalam module `Billing`?
   - [x] `Billing::Invoice`
   - [ ] `Billing.Invoice`
   - [ ] `Billing/Invoice`
   > :: menjangkau konstanta di dalam module.
3. File mana yang mencatat versi gem yang terpasang secara tepat?
   - [x] Gemfile.lock
   - [ ] Gemfile
   - [ ] main.rb
   > Commit keduanya.
4. Apa yang dilakukan `private_class_method :round1`?
   - [x] Membuat Temperature.round1 hanya bisa dipanggil dari dalam module
   - [ ] Menghapusnya
   - [ ] Membuatnya lebih cepat
   > Memanggilnya dari luar me-raise NoMethodError.
<!-- /quiz -->
