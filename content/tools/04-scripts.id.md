---
title: Script shell dan exit code
minutes: 25
summary: Menyimpan perintah di sebuah script, variabel dan argumen, if dan for, membuat script bisa dijalankan, serta exit code dengan && dan || untuk berhenti ketika ada yang gagal.
---

## Sebuah file berisi perintah

**Script shell** adalah file teks berisi perintah yang dijalankan satu per satu. Script mengubah rutinitas yang kamu ketik setiap hari menjadi satu perintah:

```bash
#!/usr/bin/env bash
# backup.sh: salin folder data ke folder cadangan bertanggal
set -euo pipefail

today=$(date +%Y-%m-%d)
mkdir -p "backup/$today"
cp -r data/* "backup/$today/"
echo "Backed up to backup/$today"
```

- Baris pertama, **shebang**, menyebut program yang menjalankan file ini.
- `set -euo pipefail` menghentikan script di error pertama, bawaan yang aman.
- `nama=nilai` mengisi variabel (tanpa spasi di sekitar `=`), dan `$nama` memakainya. `$(perintah)` menaruh output sebuah perintah di tempat itu.
- Taruh variabel di dalam tanda kutip ganda (`"$today"`), agar nama yang berisi spasi tidak rusak.

## Menjalankannya

```bash
chmod +x backup.sh    # izinkan file dijalankan sebagai program (sekali)
./backup.sh           # jalankan; ./ berarti "yang ada di folder ini"
bash backup.sh        # atau minta bash yang menjalankannya
```

## Argumen, if, dan for

Script menerima argumen sebagai `$1`, `$2`, …, dan semuanya sebagai `"$@"`:

```bash
#!/usr/bin/env bash
# count.sh: berapa baris yang berisi sebuah kata, di setiap file yang diberikan
word=$1
shift                       # buang $1, sehingga "$@" adalah file-filenya
for file in "$@"; do
  n=$(grep -c "$word" "$file")
  if [ "$n" -gt 0 ]; then
    echo "$file: $n"
  fi
done
```

```bash
./count.sh ERROR logs/*.log
```

## Exit code: berhasil atau tidak?

Setiap perintah berakhir dengan **exit code**: 0 berarti berhasil, selain itu berarti gagal. `$?` menyimpan yang terakhir. Dengan cara inilah script dan CI tahu apakah sebuah step gagal.

```bash
grep -q TODO app.py; echo $?   # 0 kalau ketemu, 1 kalau tidak
pytest && echo "all tests pass"            # && menjalankan perintah berikutnya hanya kalau berhasil
python3 app.py || echo "the app crashed"   # || menjalankannya hanya kalau gagal
```

Program buatanmu melaporkan berhasil dan gagal dengan cara yang sama. Di Python, `sys.exit(1)` berakhir dengan kode 1; exception yang tidak ditangani juga berakhir dengan 1, dan itulah yang membuat step CI menjadi merah.

## Kapan beralih ke Python

Script shell sangat cocok untuk merangkai perintah. Begitu sebuah script butuh struktur data, penanganan error yang teliti, atau logika lebih dari satu layar, tulis dalam Python: lebih mudah dibaca, dites, dan juga jalan di Windows.

<!-- quiz -->
1. Apa yang dilakukan `chmod +x deploy.sh`?
   - [x] Mengizinkan file dijalankan sebagai program
   - [ ] Menjalankan script
   - [ ] Menghapus script
   > Setelah itu, ./deploy.sh menjalankannya.
2. Di script yang dipanggil dengan `./greet.sh Sari Budi`, apa isi `$2`?
   - [ ] greet.sh
   - [ ] Sari
   - [x] Budi
   > $1 argumen pertama, $2 argumen kedua.
3. Apa arti exit code 0?
   - [x] Perintahnya berhasil
   - [ ] Perintahnya tidak mencetak apa pun
   - [ ] Perintahnya gagal
   > Nol berarti berhasil; angka lain adalah jenis kegagalan.
4. Di `pytest && ./deploy.sh`, kapan deploy.sh berjalan?
   - [x] Hanya kalau pytest berhasil
   - [ ] Hanya kalau pytest gagal
   - [ ] Selalu
   > && menjalankan perintah berikutnya hanya setelah berhasil, jadi tes yang gagal menghentikan deploy.
<!-- /quiz -->
