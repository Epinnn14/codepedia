---
title: Array
level: intermediate
minutes: 25
summary: Membuat dan mengindeks array, indeks negatif dan slice, menambah dan menghapus dengan push, pop, shift, dan insert, mengurutkan dengan sort_by, map dan select, method yang mengubah dibanding yang tidak, dan array bersarang.
---

## Array

`Array` adalah list berurutan yang bisa membesar dan berisi objek apa pun. `[]` membuatnya, `<<` atau `push` menambah di akhir, `arr[0]` membaca, `arr[-1]` adalah elemen terakhir, dan `size` memberi panjangnya. Membaca melewati ujung mengembalikan `nil` alih-alih me-raise; `fetch` me-raise `IndexError` ketika kamu menginginkannya.

<!-- diagram: list-index -->

```ruby run
fruits = ["apple", "mango"]
fruits << "salak"
fruits.unshift("durian")
puts "#{fruits.size}: #{fruits.join(', ')}"
p fruits[0], fruits[-1], fruits[9], fruits.first(2), fruits.last

last = fruits.pop
first = fruits.shift
fruits.insert(1, "kiwi")
p first, last, fruits
p fruits.include?("mango"), fruits.index("mango"), fruits.fetch(9, "none")
fruits.fetch(9)
```
```output
4: durian, apple, mango, salak
"durian"
"salak"
nil
["durian", "apple"]
"salak"
"durian"
"salak"
["apple", "kiwi", "mango"]
true
2
"none"
main.rb:12:in 'Array#fetch': index 9 outside of array bounds: -3...3 (IndexError)
main.rb:12:in '<main>'
```

## Slice dan range

`arr[awal, panjang]` dan `arr[range]` mengembalikan array baru. `slice!` dan `delete_at` menghapus di tempat, `delete` menghapus setiap elemen yang sama dengan sebuah nilai, dan `compact` membuang `nil`. Method yang mengubah array dinamai sesuai tindakannya (`push`, `delete`, `insert`) atau diakhiri `!`.

```ruby run
nums = [10, 20, 30, 40, 50]
p nums[1, 3], nums[1..3], nums[-2..], nums.take(2), nums.drop(3)
removed = nums.slice!(1, 2)
p nums, removed
nums.delete_at(0)
p nums, [1, nil, 2, nil].compact, [3, 1, 3, 2].uniq, [[1, 2], [3]].flatten
p nums.rotate(1), nums + [60], nums - [40], nums * 2
```
```output
[20, 30, 40]
[20, 30, 40]
[40, 50]
[10, 20]
[40, 50]
[10, 40, 50]
[20, 30]
[40, 50]
[1, 2]
[3, 1, 2]
[1, 2, 3]
[50, 40]
[40, 50, 60]
[50]
[40, 50, 40, 50]
```

## Mengurutkan dan mengubah

`sort` mengembalikan salinan terurut dan `sort!` mengurutkan di tempat; `sort_by { |x| key }` mengurutkan berdasarkan key yang dihitung, dan key berupa array seperti `[-score, name]` mengurutkan berdasarkan beberapa field. `map` mengubah setiap elemen, `select` dan `reject` menyaring, `sum`, `min`, `max`, `minmax`, dan `tally` meringkas. Semuanya mengembalikan array baru dan membiarkan aslinya.

```ruby run
scores = [70, 95, 80, 60]
p scores.sort, scores, scores.max, scores.sum, scores.minmax

players = [["ana", 80], ["budi", 95], ["cici", 80], ["dedi", 70]]
players.sort_by { |name, score| [-score, name] }.each_with_index do |(name, score), i|
  puts "#{i + 1}. #{name} #{score}"
end

p [1, 2, 3].map { |n| n * 2 }, (1..6).select(&:even?), (1..6).reject(&:even?)
p %w[a b a c a].tally, [3, 1, 2].sort.reverse, [[1, "b"], [1, "a"]].sort
```
```output
[60, 70, 80, 95]
[70, 95, 80, 60]
95
305
[60, 95]
1. budi 95
2. ana 80
3. cici 80
4. dedi 70
[2, 4, 6]
[2, 4, 6]
[1, 3, 5]
{"a" => 3, "b" => 1, "c" => 1}
[3, 2, 1]
[[1, "a"], [1, "b"]]
```

`[-score, name]` mengurutkan berdasarkan skor dari tinggi ke rendah (dinegasikan) lalu berdasarkan nama. `|(name, score), i|` membongkar pasangan itu di dalam parameter blok.

<!-- quiz -->
1. Apa yang dikembalikan `[1, 2, 3][5]`?
   - [x] nil
   - [ ] IndexError
   - [ ] 0
   > fetch(5) akan me-raise IndexError.
2. Apa beda `sort` dan `sort!`?
   - [x] sort! mengubah array di tempat
   - [ ] Tidak ada
   - [ ] sort! mengurutkan menurun
   > sort mengembalikan salinan terurut.
3. Apa yang dikembalikan `%w[a b a].tally`?
   - [x] {"a" => 2, "b" => 1}
   - [ ] 3
   - [ ] ["a", "b"]
   > tally menghitung elemen yang sama.
4. Bagaimana mengurutkan pemain berdasarkan skor menurun, lalu nama?
   - [x] `sort_by { |n, s| [-s, n] }`
   - [ ] `sort.reverse`
   - [ ] `sort_by(&:last)`
   > Array dibandingkan elemen demi elemen.
<!-- /quiz -->
