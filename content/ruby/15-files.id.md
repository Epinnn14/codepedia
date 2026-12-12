---
title: File dan path
level: intermediate
minutes: 25
summary: Membaca dan menulis file utuh, File.open dengan blok yang menutup file, membaca baris per baris dengan each_line dan foreach, menambah isi, file CSV dan JSON, serta memeriksa path dengan File dan Dir.
---

## File utuh

`File.write(path, teks)` membuat atau mengganti file dan mengembalikan jumlah byte; dengan `mode: "a"` ia menambah di akhir. `File.read(path)` mengembalikan seluruh teks dan `File.readlines(path, chomp: true)` array berisi baris. `File.exist?`, `File.size`, dan `File.delete` memeriksa, mengukur, dan menghapus. File yang tidak ada me-raise `Errno::ENOENT`.

```ruby run
path = "notes.txt"
bytes = File.write(path, "buy rice\ncall Budi\n")
File.write(path, "pay bill\n", mode: "a")
puts "wrote #{bytes} bytes, now #{File.size(path)}"
print File.read(path)
lines = File.readlines(path, chomp: true)
p lines.size, lines.last, File.exist?(path), File.exist?("nothing.txt")
File.delete(path)
p File.exist?(path)
File.read("nothing.txt")
```
```output
wrote 19 bytes, now 28
buy rice
call Budi
pay bill
3
"pay bill"
true
false
false
main.rb:10:in 'IO.read': No such file or directory @ rb_sysopen - nothing.txt (Errno::ENOENT)
main.rb:10:in '<main>'
```

## File.open dengan blok

`File.open(path, mode) { |f| … }` membuka file, mengirimkannya ke blok, dan **menutupnya ketika blok selesai**, bahkan jika blok itu me-raise error. Mode-nya adalah `"r"` (baca), `"w"` (tulis, mengosongkan), `"a"` (menambah). Di dalamnya, `f.puts`, `f.write`, dan `f.each_line` bekerja seperti pada standard input dan output. `File.foreach(path)` membaca satu baris setiap kali, jadi memori tetap kecil untuk file besar.

```ruby run
File.write("log.txt", "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n")

def count_errors(path) = File.foreach(path).count { |line| line.start_with?("ERROR") }

puts "#{count_errors('log.txt')} errors"
File.open("summary.txt", "w") do |f|
  f.puts "checked log.txt"
  f.printf("%d errors\n", count_errors("log.txt"))
end # closed here
print File.read("summary.txt")
File.open("log.txt") { |f| p f.gets, f.readline.chomp, f.each_line.count }
```
```output
2 errors
checked log.txt
2 errors
"INFO start\n"
"ERROR disk full"
2
```

## File CSV dan JSON

Pustaka `csv` membaca dan menulis CSV dengan benar, termasuk field berkutip yang berisi koma; `CSV.foreach(path, headers: true)` menghasilkan setiap baris sebagai `CSV::Row` yang bisa diindeks dengan nama kolom. Pustaka `json` mengubah hash dan array menjadi teks JSON dengan `JSON.generate` atau `JSON.pretty_generate`, dan sebaliknya dengan `JSON.parse` (`symbolize_names: true` memberi key symbol).

```ruby run
require "csv"
require "json"

CSV.open("cities.csv", "w") do |csv|
  csv << ["city", "note"]
  csv << ["Jakarta", "hot, humid"]
  csv << ["Bandung", 'says "cool"']
end
print File.read("cities.csv")
CSV.foreach("cities.csv", headers: true) { |row| puts "#{row['city']} -> #{row['note']}" }

File.write("tasks.json", JSON.pretty_generate([{ id: 1, title: "Buy rice", done: false }]))
tasks = JSON.parse(File.read("tasks.json"), symbolize_names: true)
p tasks.first[:title], tasks.first[:done]
p Dir.glob("*.{csv,json}").sort, File.extname("tasks.json"), File.basename("/data/tasks.json", ".json")
```
```output
city,note
Jakarta,"hot, humid"
Bandung,"says ""cool"""
Jakarta -> hot, humid
Bandung -> says "cool"
"Buy rice"
false
["cities.csv", "tasks.json"]
".json"
"tasks"
```

<!-- quiz -->
1. Apa yang terjadi pada file di `File.open(p, "w") { |f| … }` ketika bloknya selesai?
   - [x] File ditutup, bahkan setelah exception
   - [ ] Tetap terbuka
   - [ ] Dihapus
   > Itulah sebabnya bentuk blok lebih disukai.
2. Bagaimana menambah teks dengan File.write?
   - [x] `File.write(p, text, mode: "a")`
   - [ ] `File.write(p, text)`
   - [ ] `File.append(p)`
   > Tanpa mode itu file-nya diganti.
3. Apa yang di-raise ketika membaca file yang tidak ada?
   - [x] Errno::ENOENT
   - [ ] KeyError
   - [ ] Tidak ada, ia mengembalikan nil
   > File.exist? memeriksa lebih dulu.
4. Mengapa membaca file besar dengan `File.foreach`?
   - [x] Ia membaca satu baris setiap kali
   - [ ] Wajib untuk teks
   - [ ] Ia mem-parse CSV
   > File.read memuat semuanya.
<!-- /quiz -->
