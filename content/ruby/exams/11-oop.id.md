---
title: Ujian: Class dan objek
---

<!-- quiz -->
1. Bagaimana objek lain membaca variabel instance `@balance`?
   - [x] Lewat method seperti attr_reader :balance
   - [ ] Langsung sebagai obj.@balance
   - [ ] Tidak bisa
   > Variabel instance selalu privat.
2. Apa yang kamu dapat dengan meng-include Comparable dan mendefinisikan `<=>`?
   - [x] <, >, ==, between?, dan clamp
   - [ ] each dan map
   - [ ] Tidak ada
   > max dan sort juga bekerja pada list berisi objek itu.
3. Apa yang dikendalikan `to_s`?
   - [x] Bagaimana puts dan interpolasi menampilkan objek
   - [ ] Bagaimana ia dibandingkan
   - [ ] Bagaimana ia disalin
   > inspect yang dipakai p.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Tulis `class Account` dengan `attr_reader :owner, :balance`, `initialize(owner)` yang memulai saldo dari 0, `deposit(amount)`, dan `withdraw(amount)` (mengembalikan false dan tidak mengubah apa pun jika dana kurang). Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

```ruby starter
class Account
  # tulis kodemu di sini
end

account = Account.new(gets.chomp)
while (line = gets)
  command, amount = line.split
end
```

```ruby solution
class Account
  attr_reader :owner, :balance

  def initialize(owner)
    @owner = owner
    @balance = 0
  end

  def deposit(amount)
    @balance += amount
    true
  end

  def withdraw(amount)
    return false if amount > @balance

    @balance -= amount
    true
  end
end

account = Account.new(gets.chomp)
while (line = gets)
  command, amount = line.split
  ok = command == "deposit" ? account.deposit(amount.to_i) : account.withdraw(amount.to_i)
  puts ok ? "ok #{account.balance}" : "error: insufficient funds (#{account.balance})"
end
puts "#{account.owner}: #{account.balance}"
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Teori.** `@balance` hanya bisa diubah oleh method class itu sendiri; `attr_reader` membukanya untuk dibaca tetapi tidak menuliskan setter. Jadi satu-satunya cara menurunkan saldo adalah `withdraw`, yang menolak turun di bawah nol. Itulah enkapsulasi.

**Praktik.** Mengembalikan `true`/`false` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak pernah mencetak.
<!-- /task -->

<!-- task -->
## Tipe uang

Tulis `class Money` yang menyimpan rupiah sebagai Integer `amount` (dibekukan setelah dibuat), dengan `+`, `*` dengan Integer, `<=>` ditambah `include Comparable`, dan `to_s` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.

```ruby starter
class Money
  attr_reader :amount

  def initialize(amount)
    @amount = amount
    freeze
  end
  # tulis kodemu di sini
end

lines = []
while (line = gets)
  price, qty = line.split.map(&:to_i)
end
```

```ruby solution
class Money
  include Comparable
  attr_reader :amount

  def initialize(amount)
    @amount = amount
    freeze
  end

  def +(other) = Money.new(amount + other.amount)
  def *(n) = Money.new(amount * n)
  def <=>(other) = amount <=> other.amount
  def to_s = "Rp" + amount.to_s.reverse.scan(/\d{1,3}/).join(".").reverse
end

lines = []
while (line = gets)
  price, qty = line.split.map(&:to_i)
  unit = Money.new(price)
  total = unit * qty
  lines << total
  puts "#{qty} x #{unit} = #{total}"
end
puts "total #{lines.reduce(Money.new(0), :+)}"
puts "max #{lines.max}"
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Teori.** Operator adalah method, jadi `def +(other)` dan `def *(n)` membuat nilai `Money` bisa dijumlahkan dan dikalikan; masing-masing mengembalikan objek beku yang **baru**. Mendefinisikan `<=>` dan meng-include `Comparable` memberi perbandingan, dan hanya itu yang dibutuhkan `max`. `to_s` itulah yang dipanggil interpolasi.

**Praktik.** `reduce(Money.new(0), :+)` menjumlahkan baris mulai dari nol, jadi input kosong tetap mencetak `Rp0`.
<!-- /task -->
