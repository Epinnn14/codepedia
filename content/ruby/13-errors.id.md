---
title: Error dan exception
level: intermediate
minutes: 25
summary: begin, rescue, else, dan ensure, hierarki exception dan StandardError, me-raise dan mendefinisikan exception sendiri, retry, rescue di tingkat method, dan membungkus error dengan cause.
---

## begin, rescue, ensure

Kode yang mungkin gagal ditaruh di `begin … end`. Klausa `rescue SomeError => e` menangani exception yang cocok, `else` berjalan ketika tidak ada yang di-raise, dan `ensure` berjalan dalam setiap keadaan, tempat untuk melepas sumber daya. `rescue` tanpa tipe menangkap `StandardError` dan turunannya, yang mencakup error biasa (`ZeroDivisionError`, `ArgumentError`, `KeyError`, `NoMethodError`) tetapi tidak yang tingkat sistem seperti `Interrupt`. Di dalam method, `rescue` bisa ditulis langsung tanpa `begin`.

<!-- diagram: exception-flow -->

```ruby run
def per_item(total, count)
  total / count
end

[[100_000, 4], [5000, 0]].each do |total, count|
  begin
    share = per_item(total, count)
  rescue ZeroDivisionError => e
    puts "cannot split: #{e.message}"
  else
    puts "share: #{share}"
  ensure
    puts "checked #{total}/#{count}"
  end
end

def parse_age(text)
  Integer(text)
rescue ArgumentError
  nil
end
p parse_age("21"), parse_age("abc")
```
```output
share: 25000
checked 100000/4
cannot split: divided by 0
checked 5000/0
21
nil
```

## Me-raise exception sendiri

`raise SomeError, "pesan"` menghentikan method saat ini dan membongkar call stack sampai ada `rescue` yang cocok. Definisikan exception sendiri dengan mewarisi `StandardError` agar pemanggil bisa me-rescue tepat milikmu; data tambahan disimpan di atribut. `rescue A, B => e` menangani beberapa class. `retry` di dalam `rescue` menjalankan blok `begin` lagi, berguna untuk kegagalan sementara.

```ruby run
class InsufficientFunds < StandardError
  attr_reader :balance, :wanted

  def initialize(balance, wanted)
    @balance = balance
    @wanted = wanted
    super("insufficient funds: balance #{balance}, wanted #{wanted}")
  end
end

def withdraw(balance, amount)
  raise ArgumentError, "amount must be positive, got #{amount}" unless amount.positive?
  raise InsufficientFunds.new(balance, amount) if amount > balance

  balance - amount
end

[30, 80, -5].each do |amount|
  left = withdraw(50, amount)
  puts "left #{left}"
rescue InsufficientFunds => e
  puts "#{e.message} (short by #{e.wanted - e.balance})"
rescue ArgumentError, TypeError => e
  puts "bad input: #{e.message}"
end

attempts = 0
begin
  attempts += 1
  raise IOError, "network busy" if attempts < 3

  puts "sent after #{attempts} attempts"
rescue IOError
  retry
end
```
```output
left 20
insufficient funds: balance 50, wanted 80 (short by 30)
bad input: amount must be positive, got -5
sent after 3 attempts
```

Blok `do … end` bisa punya klausa `rescue` secara langsung, seperti yang ditunjukkan loop itu. Beri batas pada `retry`, di sini `attempts < 3`, atau kegagalan permanen akan berulang selamanya.

## Membungkus error

Ketika kamu me-rescue exception hanya untuk me-raise yang lebih jelas, Ruby mencatat yang asli sebagai `cause` secara otomatis. Hindari `rescue Exception`: ia juga menangkap `Interrupt` dan `SystemExit`, jadi Ctrl+C akan berhenti bekerja. Rescue class spesifik yang bisa kamu tangani dan biarkan sisanya mencapai satu penangan di tingkat atas.

```ruby run
require "json"

class ConfigError < StandardError; end

def load_config(path)
  JSON.parse(File.read(path))
rescue Errno::ENOENT
  raise ConfigError, "cannot read #{path}"
rescue JSON::ParserError
  raise ConfigError, "invalid JSON in #{path}"
end

File.write("app.json", '{"port": 8080')
%w[missing.json app.json].each do |path|
  load_config(path)
rescue ConfigError => e
  cause = e.cause ? " (cause: #{e.cause.class})" : ""
  puts "#{e.message}#{cause}"
end
```
```output
cannot read missing.json (cause: Errno::ENOENT)
invalid JSON in app.json (cause: JSON::ParserError)
```

<!-- quiz -->
1. Apa yang ditangkap `rescue` tanpa class?
   - [x] StandardError dan turunannya
   - [ ] Setiap exception
   - [ ] Tidak ada
   > rescue Exception juga akan menangkap Interrupt.
2. Kapan `ensure` berjalan?
   - [x] Selalu, baik ada yang di-raise maupun tidak
   - [ ] Hanya setelah error
   - [ ] Hanya tanpa error
   > else hanya berjalan ketika tidak ada yang di-raise.
3. Exception buatanmu biasanya mewarisi class mana?
   - [x] StandardError
   - [ ] Exception
   - [ ] Object
   > Dengan begitu rescue biasa menangkapnya.
4. Apa yang dilakukan `retry` di dalam `rescue`?
   - [x] Menjalankan blok begin lagi
   - [ ] Me-raise ulang error-nya
   - [ ] Melewati error-nya
   > Selalu batasi jumlah percobaannya.
<!-- /quiz -->
