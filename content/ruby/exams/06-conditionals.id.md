---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Bagaimana `case x when 1..5` membandingkan?
   - [x] Dengan Range#===, jadi cocok dengan 1 sampai 5
   - [ ] Dengan ==, jadi hanya range itu sendiri
   - [ ] Tidak bisa dijalankan
   > Class dan regexp juga memakai ===.
2. Apa yang dilakukan `case … in` tetapi tidak dilakukan `case … when`?
   - [x] Membongkar data dan mengikat variabel
   - [ ] Membandingkan bilangan
   - [ ] Tidak ada
   > Ia juga me-raise ketika tidak ada yang cocok.
3. Apa yang dilakukan `puts "big" if n > 10` ketika n bernilai 3?
   - [x] Tidak ada
   - [ ] Mencetak big
   - [ ] Error
   > Modifier if menjalankan pernyataan hanya ketika true.
<!-- /quiz -->

<!-- task -->
## Huruf nilai

Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai `case`/`when` dengan range.

```ruby starter
while (line = gets)
  text = line.strip
  score = Integer(text, exception: false)
  # tulis kodemu di sini
end
```

```ruby solution
while (line = gets)
  text = line.strip
  score = Integer(text, exception: false)
  grade =
    case score
    when 85..100 then "A"
    when 70..84 then "B"
    when 55..69 then "C"
    when 0..54 then "D"
    else "invalid"
    end
  puts "#{text} #{grade}"
end
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** `when 85..100` memakai `Range#===`, yang bernilai true ketika nilainya berada di dalam range. Bukan-bilangan memberi `nil` dari `Integer(…, exception: false)`, dan `nil` tidak berada di range mana pun, jadi ia jatuh ke `else` bersama nilai di luar rentang. Karena `case` adalah ekspresi, nilainya diberikan ke `grade`.

**Praktik.** Menulis setiap range secara lengkap membuat batasnya mudah diperiksa.
<!-- /task -->

<!-- task -->
## Perintah kalkulator

Setiap baris berisi `a op b` dengan bilangan bulat dan operator `+ - * / %`, dipisah spasi. Pakai `case` pada operator untuk mencetak hasilnya. `/` dan `%` harus memotong ke arah nol seperti C (`-9 / 2` adalah `-4`, `-9 % 2` adalah `-1`), berbeda dari `/` dan `%` milik Ruby sendiri. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.

```ruby starter
while (line = gets)
  a, op, b = line.split
  a = a.to_i
  b = b.to_i
  # tulis kodemu di sini
end
```

```ruby solution
while (line = gets)
  a, op, b = line.split
  a = a.to_i
  b = b.to_i
  result =
    case op
    when "/", "%" then
      if b.zero?
        "error: division by zero"
      elsif op == "/"
        a.quo(b).truncate
      else
        a.remainder(b)
      end
    when "+" then a + b
    when "-" then a - b
    when "*" then a * b
    else "error: unknown operator #{op}"
    end
  puts result
end
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Teori.** `/` pada bilangan bulat di Ruby membulatkan ke bawah (`-9 / 2` adalah `-5`) dan `%` mengikuti tanda pembagi (`-9 % 2` adalah `1`). `a.quo(b)` memberi pecahan tepat `-9/2` dan `truncate` memotong ke arah nol; `remainder` mempertahankan tanda bilangan yang dibagi. Memeriksa nol lebih dulu berarti method-method itu tidak pernah menerima pembagi nol.

**Praktik.** Satu `when` bisa berisi beberapa nilai, jadi `/` dan `%` berbagi pemeriksaan nol.
<!-- /task -->
