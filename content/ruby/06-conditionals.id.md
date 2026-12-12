---
title: Percabangan
level: beginner
minutes: 20
summary: if, elsif, else, dan unless, if sebagai modifier, nilai truthy, case/when dengan range dan class, pattern matching dengan case/in, dan guard clause.
---

## if, elsif, else, unless

`if kondisi … elsif … else … end` memilih sebuah cabang; hanya `false` dan `nil` yang falsy. `unless` berarti "jika tidak". Pernyataan pendek bisa diberi **modifier** `if` atau `unless` di akhir: `return 0 if kg <= 0`. Di Ruby `if` adalah ekspresi, jadi nilainya bisa diberikan ke variabel: `label = if … then … else … end`.

```ruby run
def shipping_fee(kg, abroad)
  return 0 if kg <= 0
  return 50_000 + kg.ceil * 80_000 if abroad

  if kg <= 1
    9_000
  else
    9_000 + (kg - 1).ceil * 4_000
  end
end

puts shipping_fee(0.5, false), shipping_fee(2.3, false), shipping_fee(9.5, true)

stock = 0
puts "restock soon" unless stock.positive?
label = stock.zero? ? "sold out" : "in stock"
puts label
```
```output
9000
17000
850000
restock soon
sold out
```

Method mengembalikan nilai ekspresi terakhirnya, jadi `if`/`else` di akhir tidak butuh `return`. Guard clause di bagian atas menangani kasus khusus lebih awal dan menjaga jalur utama tanpa indentasi.

## case / when

`case nilai when … end` membandingkan dengan `===`, yang lebih pintar daripada `==`: **range** cocok dengan bilangan di dalamnya, **class** cocok dengan instance-nya, dan **regex** cocok dengan string. Satu `when` boleh berisi beberapa nilai, dan tidak ada fall-through.

```ruby run
def grade(score)
  case score
  when 85..100 then "A"
  when 70...85 then "B"
  when 55...70 then "C"
  when 0...55 then "D"
  else "invalid"
  end
end

def describe(value)
  case value
  when nil then "nothing"
  when Integer, Float then "number #{value}"
  when /\A\d{4}-\d{2}-\d{2}\z/ then "a date"
  when String then "text #{value}"
  else "something else"
  end
end

p [90, 70, 54, 101].map { |s| grade(s) }
p [nil, 3, 2.5, "2026-12-12", "hi", [1]].map { |v| describe(v) }
```
```output
["A", "B", "D", "invalid"]
["nothing", "number 3", "number 2.5", "a date", "text hi", "something else"]
```

## Pattern matching

`case … in` (pattern matching) memeriksa **bentuk** data sekaligus mengeluarkan nilai darinya: pola array `[x, y]`, pola hash `{name: String => name}`, alternatif dengan `|`, dan penjaga dengan `if`. Ketika tidak ada pola yang cocok dan tidak ada `else`, ia me-raise `NoMatchingPatternError`, jadi kasus yang terlupa tidak pernah diam-diam.

```ruby run
def handle(event)
  case event
  in { type: "click", x: Integer => x, y: Integer => y }
    "click at #{x},#{y}"
  in { type: "key", key: "Enter" | "Return" }
    "submit"
  in { type: "key", key: String => key } if key.length == 1
    "typed #{key}"
  in [command, *args]
    "command #{command} with #{args.size} args"
  end
end

puts handle({ type: "click", x: 3, y: 4 })
puts handle({ type: "key", key: "Return" })
puts handle({ type: "key", key: "a" })
puts handle(["move", 1, 2])
puts handle({ type: "scroll" })
```
```output
click at 3,4
submit
typed a
command move with 2 args
main.rb:2:in 'Object#handle': {type: "scroll"} (NoMatchingPatternError)
main.rb:18:in '<main>'
```

<!-- quiz -->
1. Apakah `0` bernilai truthy di Ruby?
   - [x] Ya, hanya false dan nil yang falsy
   - [ ] Tidak
   - [ ] Hanya di case
   > Pakai .zero? untuk menguji nol.
2. Apa yang dicocokkan `when 70...85`?
   - [x] 70 sampai 84 (85 tidak termasuk)
   - [ ] Hanya 70 dan 85
   - [ ] 70 sampai 85
   > case/when memakai Range#===.
3. Apa yang di-raise `case … in` ketika tidak ada yang cocok dan tidak ada else?
   - [x] NoMatchingPatternError
   - [ ] Tidak ada, ia mengembalikan nil
   - [ ] ArgumentError
   > case/when justru mengembalikan nil.
4. Apa yang dilakukan `return 0 if kg <= 0`?
   - [x] Mengembalikan 0 lebih awal ketika kg tidak positif
   - [ ] Selalu mengembalikan 0
   - [ ] Error sintaks
   > Modifier if dibaca dari kiri ke kanan.
<!-- /quiz -->
