---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Apa yang diharapkan lebih dulu oleh `assert_equal 5, add(2, 3)` di Minitest?
   - [x] Nilai harapan
   - [ ] Nilai hasil
   - [ ] Pesan
   > Menukarnya membuat pesan kegagalan menyesatkan.
2. Bagaimana RSpec memeriksa kesetaraan?
   - [x] `expect(actual).to eq(expected)`
   - [ ] `assert actual == expected`
   - [ ] `check(actual, expected)`
   > raise_error memeriksa exception.
3. Mengapa mencetak nilai dengan `inspect` di pesan kegagalan?
   - [x] Ia menampilkan tanda kutip dan tipe, jadi "5" dan 5 terlihat berbeda
   - [ ] Lebih pendek
   - [ ] Ruby mewajibkannya
   > p juga memakai inspect.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`split_bill(total, people)` seharusnya mengembalikan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `nil` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki method-nya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.

```ruby starter
def split_bill(total, people)
  # tulis kodemu di sini
  return nil if people.zero?

  Array.new(people, total / people)
end

def run_tests
  cases = [[[100, 4], [25, 25, 25, 25]], [[10, 3], [4, 3, 3]], [[5, 0], nil]]
  cases.count { |args, want| split_bill(*args) == want }
end

puts "tests #{run_tests}/3"
```

```ruby solution
def split_bill(total, people)
  return nil if people.zero?

  base, extra = total.divmod(people)
  Array.new(people) { |i| i < extra ? base + 1 : base }
end

def run_tests
  cases = [[[100, 4], [25, 25, 25, 25]], [[10, 3], [4, 3, 3]], [[5, 0], nil]]
  cases.count { |args, want| split_bill(*args) == want }
end

puts "tests #{run_tests}/3"
while (line = gets)
  total, people = line.split.map(&:to_i)
  shares = split_bill(total, people)
  puts shares ? shares.join(" ") : "error: no people"
end
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `split_bill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). `divmod` memberi bagian dasar dan berapa orang yang membayar satu lebih banyak, dan `Array.new(people) { |i| … }` membangun setiap bagian dari posisinya. Menjalankan tes sebelum membaca input berarti method yang rusak ketahuan lebih dulu.

**Praktik.** `split_bill(*args)` menyebarkan argumen setiap kasus, sehingga tabel kasusnya tetap ringkas.
<!-- /task -->

<!-- task -->
## Fungsi bantu pemeriksa

Tulis `class Checker` dengan `check(name, got, want)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>` (nilai ditampilkan dengan `inspect`), dan menghitung yang lulus dan gagal, serta `summary` yang mengembalikan `<lulus> passed, <gagal> failed`. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung, panggil `check` dengan nilai harapan sebagai Integer, lalu akhiri dengan ringkasannya.

```ruby starter
class Checker
  # tulis kodemu di sini
end

checker = Checker.new
while (line = gets)
  name, expr, want = line.split
end
puts checker.summary
```

```ruby solution
class Checker
  def initialize
    @passed = 0
    @failed = 0
  end

  def check(name, got, want)
    if got == want
      @passed += 1
      puts "ok #{name}"
    else
      @failed += 1
      puts "FAIL #{name}: got #{got.inspect}, want #{want.inspect}"
    end
  end

  def summary = "#{@passed} passed, #{@failed} failed"
end

def evaluate(expr)
  a, op, b = expr.match(/\A(-?\d+)([-+*])(-?\d+)\z/).captures
  a.to_i.public_send(op, b.to_i)
end

checker = Checker.new
while (line = gets)
  name, expr, want = line.split
  checker.check(name, evaluate(expr), want.to_i)
end
puts checker.summary
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** Pemeriksaan hanya berguna jika kegagalan menampilkan kedua nilai; `inspect` membuat tipenya terlihat. Operator adalah method di Ruby, jadi `a.public_send("+", b)` memanggil `+` berdasarkan namanya, yang menggantikan `case` atas operatornya. Regular expression itu menangkap bilangan pertama beserta minus opsionalnya, operator, dan bilangan kedua.

**Praktik.** Menyimpan penghitung di dalam objek menghindari variabel global.
<!-- /task -->
