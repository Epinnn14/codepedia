---
title: File dan path
level: intermediate
minutes: 25
summary: Membaca dan menulis file utuh, membaca baris per baris dengan fopen dan fgets, menambah isi, CSV dengan fgetcsv dan fputcsv, file JSON, memeriksa path, dan menutup handle di finally.
---

## File utuh

`file_put_contents($path, $teks)` membuat atau mengganti file dan mengembalikan jumlah byte yang ditulis; dengan flag `FILE_APPEND` ia menambah di akhir. `file_get_contents($path)` membaca semuanya ke dalam string, dan `file($path, FILE_IGNORE_NEW_LINES)` mengembalikan array berisi baris. Ini pilihan paling sederhana untuk file kecil. `file_exists`, `is_file`, `filesize`, dan `unlink` memeriksa, mengukur, dan menghapus.

```php run
<?php
$path = "notes.txt";
$bytes = file_put_contents($path, "buy rice\ncall Budi\n");
file_put_contents($path, "pay bill\n", FILE_APPEND);
echo "wrote $bytes bytes, now ", filesize($path), "\n";
echo file_get_contents($path);
$lines = file($path, FILE_IGNORE_NEW_LINES);
echo count($lines), " lines, last: ", end($lines), "\n";
var_dump(file_exists($path), file_exists("nothing.txt"));
unlink($path);
var_dump(file_exists($path));
```
```output
wrote 19 bytes, now 28
buy rice
call Budi
pay bill
3 lines, last: pay bill
bool(true)
bool(false)
bool(false)
```

## Baris per baris dengan handle

Untuk file besar, buka sebuah **handle** dengan `fopen($path, $mode)` (`"r"` membaca, `"w"` menulis dan mengosongkan, `"a"` menambah) lalu baca satu baris setiap kali dengan `fgets`, sehingga pemakaian memori tetap kecil. Handle harus ditutup dengan `fclose`; menaruhnya di `finally` memastikan hal itu terjadi bahkan ketika pemrosesan melempar exception. `fopen` mengembalikan `false` (dengan warning) ketika gagal.

```php run
<?php
file_put_contents("log.txt", "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n");

function countErrors(string $path): int
{
    $handle = fopen($path, "r");
    if ($handle === false) {
        throw new RuntimeException("cannot open $path");
    }
    try {
        $errors = 0;
        while (($line = fgets($handle)) !== false) {
            if (str_starts_with($line, "ERROR")) {
                $errors++;
            }
        }
        return $errors;
    } finally {
        fclose($handle);
    }
}

echo countErrors("log.txt"), " errors\n";
$out = fopen("summary.txt", "w");
fwrite($out, "checked log.txt\n");
fprintf($out, "%d errors\n", countErrors("log.txt"));
fclose($out);
echo file_get_contents("summary.txt");
```
```output
2 errors
checked log.txt
2 errors
```

## File CSV dan JSON

`fgetcsv` membaca satu baris CSV ke dalam array, termasuk field berkutip yang berisi koma; `fputcsv` menulis satu baris dengan kutipan diurus untukmu. Untuk data terstruktur, `json_encode($data, JSON_PRETTY_PRINT)` dan `json_decode($teks, true)` mengubah array menjadi teks JSON dan sebaliknya. Jangan pernah membangun CSV atau JSON dengan menggabungkan string secara manual ketika datanya bisa berisi koma atau tanda kutip.

```php run
<?php
$rows = [["city", "note"], ["Jakarta", "hot, humid"], ["Bandung", 'says "cool"']];
$out = fopen("cities.csv", "w");
foreach ($rows as $row) {
    fputcsv($out, $row, escape: "");
}
fclose($out);
echo file_get_contents("cities.csv");

$in = fopen("cities.csv", "r");
$header = fgetcsv($in, escape: "");
while (($row = fgetcsv($in, escape: "")) !== false) {
    $record = array_combine($header, $row);
    echo "{$record['city']} -> {$record['note']}\n";
}
fclose($in);

file_put_contents("tasks.json", json_encode([["id" => 1, "title" => "Buy rice", "done" => false]], JSON_PRETTY_PRINT));
$tasks = json_decode(file_get_contents("tasks.json"), true);
echo $tasks[0]["title"], " ", var_export($tasks[0]["done"], true), "\n";
```
```output
city,note
Jakarta,"hot, humid"
Bandung,"says ""cool"""
Jakarta -> hot, humid
Bandung -> says "cool"
Buy rice false
```

`array_combine($header, $row)` memasangkan nama header dengan nilainya, sehingga kode membaca `$record['city']` alih-alih `$row[0]`. Mengirim `escape: ""` mematikan escaping backslash lama milik PHP yang tidak standar, seperti yang dianjurkan versi PHP terbaru.

<!-- quiz -->
1. Bagaimana menambah teks di akhir file yang sudah ada dalam satu panggilan?
   - [x] `file_put_contents($p, $t, FILE_APPEND)`
   - [ ] `file_put_contents($p, $t)`
   - [ ] `fopen($p, "w")`
   > Mode "w" mengosongkan file.
2. Mengapa membaca file besar dengan `fgets` alih-alih `file_get_contents`?
   - [x] Hanya satu baris yang ada di memori pada satu waktu
   - [ ] Wajib untuk teks
   - [ ] fgets mem-parse CSV
   > file_get_contents memuat semuanya.
3. Mengapa menaruh `fclose` di `finally`?
   - [x] Handle tetap ditutup walaupun pemrosesan melempar exception
   - [ ] Lebih cepat
   - [ ] PHP mewajibkannya
   > finally selalu berjalan.
4. Bagaimana menulis field CSV yang berisi koma?
   - [x] Pakai fputcsv, yang memberinya tanda kutip
   - [ ] Gabungkan dengan implode(",")
   - [ ] Hapus komanya
   > fgetcsv membacanya kembali dengan benar.
<!-- /quiz -->
