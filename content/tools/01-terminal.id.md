---
title: Terminal dan shell
minutes: 25
summary: Apa itu terminal dan shell, bagaimana sebuah perintah tersusun dari nama, opsi, dan argumen, mencari jalan dengan pwd, ls, dan cd, serta path absolut dan relatif.
---

## Kenapa programmer memakai terminal

**Terminal** adalah jendela tempat kamu mengetik perintah alih-alih mengklik. Program yang membaca perintahmu dan menjalankannya disebut **shell**; di Linux dan macOS biasanya `bash` atau `zsh`, dan di Windows "Git Bash" atau WSL memberi hal yang sama. Sebagian besar alat pemrograman (Git, Python, npm, server, deployment) dipakai dari terminal, dan sebuah perintah bisa disimpan, diulang, dan dibagikan dengan cara yang tidak bisa dilakukan klik.

Ketika shell siap, ia menampilkan **prompt**, sering diakhiri `$`. Kamu mengetik perintah lalu menekan Enter.

## Bentuk sebuah perintah

Sebuah perintah adalah nama program diikuti **opsi** (biasanya diawali `-` atau `--`) dan **argumen** (yang dikerjakan), dipisah spasi:

```bash
ls                 # nama program saja
ls -a              # dengan opsi: tampilkan juga file tersembunyi
ls -a project      # dengan opsi dan argumen
python3 --version  # opsi panjang diawali --
```

Hampir setiap program bisa menjelaskan dirinya: coba `ls --help`, atau `man ls` untuk manual lengkapnya (tekan `q` untuk keluar). Nama dan opsi peka huruf besar-kecil: `LS` bukan `ls`.

## Aku di mana? pwd, ls, dan cd

File tinggal di **folder** (disebut juga direktori) di dalam folder, membentuk sebuah pohon. Shell selalu punya **folder saat ini**:

- `pwd` (print working directory) menampilkan posisimu,
- `ls` menampilkan isinya,
- `cd nama` masuk ke sebuah folder, `cd ..` naik satu tingkat, dan `cd` saja kembali ke home.

Coba di terminal latihan. Terminal ini menyimulasikan sistem file kecil, jadi tidak ada yang berubah di komputermu; panel di kanan menunjukkan posisimu.

<!-- diagram: shell-sim -->

## Path: absolut dan relatif

**Path** menamai sebuah file atau folder. Path **absolut** dimulai dari puncak pohon dengan `/`, jadi artinya sama dari mana pun: `/home/sari/project/app.py`. Path **relatif** dimulai dari folder saat ini: dari `/home/sari`, file yang sama adalah `project/app.py`.

| Bentuk singkat | Artinya |
| --- | --- |
| `.` | folder ini |
| `..` | folder di atasnya |
| `~` | folder home-mu |
| `/` | puncak paling atas (root) |

```bash
cd ~/project/data    # absolut, dimulai dari home
cd ../..             # naik dua tingkat
ls ./data            # data di dalam folder ini
```

Di Windows, path di sistem file biasa memakai `\` dan huruf drive (`C:\Users\Sari`), tetapi Git Bash dan WSL menerima gaya `/` seperti di sini.

## Dua kebiasaan yang menghemat waktu berjam-jam

- **Tab completion**: ketik awal sebuah nama lalu tekan Tab; shell melengkapinya, atau menampilkan pilihannya. Lebih cepat dan mencegah salah ketik.
- **Riwayat**: tekan ↑ untuk memunculkan perintah sebelumnya, lalu edit alih-alih mengetik ulang. `history` menampilkan yang pernah kamu ketik.

Nama yang mengandung spasi butuh tanda kutip (`cd "My Documents"`), karena itulah programmer lebih suka nama seperti `my-project` atau `my_project`.

<!-- quiz -->
1. Apa yang ditampilkan `pwd`?
   - [ ] File-file di folder saat ini
   - [x] Path folder saat ini
   - [ ] Password-mu
   > pwd artinya print working directory.
2. Kamu di `/home/sari/project`. Ke mana `cd ..` membawamu?
   - [x] `/home/sari`
   - [ ] `/home`
   - [ ] `/`
   > `..` adalah folder tepat di atas folder saat ini.
3. Path mana yang artinya sama dari folder mana pun?
   - [ ] `project/app.py`
   - [ ] `../app.py`
   - [x] `/home/sari/project/app.py`
   > Path yang diawali / adalah absolut: dimulai dari puncak pohon.
4. Di `ls -a project`, apa itu `-a`?
   - [x] Opsi yang mengubah cara kerja ls
   - [ ] Folder yang ditampilkan
   - [ ] Nama program
   > Opsi diawali -; project adalah argumennya.
<!-- /quiz -->
