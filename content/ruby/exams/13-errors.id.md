---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Exception buatanmu sebaiknya mewarisi class mana?
   - [x] StandardError
   - [ ] Exception
   - [ ] Error
   > rescue tanpa class menangkap StandardError.
2. Apa yang dilakukan `else` di blok begin/rescue?
   - [x] Berjalan hanya ketika tidak ada yang di-raise
   - [ ] Selalu berjalan
   - [ ] Berjalan setelah rescue
   > ensure selalu berjalan.
3. Apa yang di-raise `Integer("x")`?
   - [x] ArgumentError
   - [ ] TypeError
   - [ ] Tidak ada
   > Integer(nil) me-raise TypeError.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `key=value`. Tulis `def parse_line(line)` yang mengembalikan `[key, value]` atau me-raise `ConfigError` buatan sendiri (sebuah `StandardError`) dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Rescue error-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.

```ruby starter
class ConfigError < StandardError; end

def parse_line(line)
  # tulis kodemu di sini
end

$stdin.each_line.with_index(1) do |line, n|
end
```

```ruby solution
class ConfigError < StandardError; end

def parse_line(line)
  raise ConfigError, "missing '='" unless line.include?("=")

  key, value = line.split("=", 2).map(&:strip)
  raise ConfigError, "empty key" if key.empty?

  number = Integer(value, 10, exception: false)
  raise ConfigError, "bad number" unless number&.between?(0, 65_535)

  [key, number]
end

$stdin.each_line.with_index(1) do |line, n|
  key, value = parse_line(line.chomp)
  puts "#{key} = #{value}"
rescue ConfigError => e
  puts "line #{n}: #{e.message}"
end
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Teori.** Class exception buatan sendiri membuat pemanggil bisa me-rescue tepat error yang dilaporkan parser ini, sementara exception lain, yang berarti bug, tetap muncul. `split("=", 2)` hanya memecah di `=` pertama. `Integer(value, 10, exception: false)` mengembalikan `nil` untuk teks yang buruk, dan `number&.between?` bernilai `nil` (falsy) dalam kasus itu, jadi satu `unless` mencakup teks yang buruk sekaligus nilai di luar rentang.

**Praktik.** Blok `do … end` bisa membawa `rescue`-nya sendiri, jadi satu baris yang buruk tidak menghentikan sisanya.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan, memotong ke arah nol seperti C (`-9` dibagi `2` adalah `-4`). Tulis `def chain(words)` yang mengubah setiap kata dengan `Integer(word, 10)` lebih dulu (me-raise `ArgumentError` untuk kata yang buruk) dan membiarkan pembagi nol me-raise `ZeroDivisionError`. Cetak hasilnya, `invalid`, atau `undefined`.

```ruby starter
def chain(words)
  # tulis kodemu di sini
end

while (line = gets)
  words = line.split
end
```

```ruby solution
def chain(words)
  start, *divisors = words.map { |w| Integer(w, 10) }
  divisors.reduce(start) { |value, d| value.quo(d).truncate }
end

while (line = gets)
  words = line.split
  begin
    puts chain(words)
  rescue ArgumentError
    puts "invalid"
  rescue ZeroDivisionError
    puts "undefined"
  end
end
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** Dua jenis kegagalan melewati panggilan yang sama: `Integer` me-raise `ArgumentError` untuk teks yang buruk, dan `quo` me-raise `ZeroDivisionError` untuk pembagi nol. Klausa `rescue` terpisah menangani masing-masing. Mengubah setiap kata sebelum membagi berarti kata yang buruk tetap dilaporkan walaupun ada nol lebih dulu. `quo(d).truncate` membagi secara tepat lalu memotong ke arah nol, karena `/` milik Ruby akan membulatkan `-9 / 2` ke bawah menjadi `-5`.

**Praktik.** `start, *divisors = …` memisahkan bilangan pertama dari sisanya dalam satu baris.
<!-- /task -->
