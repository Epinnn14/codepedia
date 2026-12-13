---
title: Seberapa cepat? Notasi Big O
level: dsa
minutes: 25
summary: Menghitung langkah yang dikerjakan program, bagaimana jumlahnya tumbuh seiring input, notasi Big O, dan mengapa struktur data yang tepat mengalahkan komputer yang lebih cepat.
---

## Menghitung langkah, bukan detik

Dua program bisa memberi jawaban yang sama tetapi kecepatannya jauh berbeda. Detik adalah ukuran yang buruk, karena bergantung pada komputernya dan apa lagi yang sedang dikerjakan. Programmer menghitung **langkah**: berapa banyak operasi dasar yang dikerjakan program, sebagai fungsi dari ukuran input, yang disebut **n**.

```python run
def hitung_langkah_jumlah(angka):
    langkah = 0
    total = 0
    for x in angka:
        total += x
        langkah += 1
    return total, langkah

for n in [10, 100, 1000]:
    print(n, hitung_langkah_jumlah(range(n)))
```
```output
10 (45, 10)
100 (4950, 100)
1000 (499500, 1000)
```

Isi loop berjalan sekali per angka, jadi angka sepuluh kali lebih banyak berarti langkah sepuluh kali lebih banyak. Tekan **Jalankan per langkah** di contoh mana pun dalam jalur ini untuk melihat loop berjalan baris demi baris.

## Bagaimana jumlahnya tumbuh

Yang penting bukan jumlah tepatnya, tetapi bagaimana jumlah itu **tumbuh** ketika input makin besar. Bandingkan memeriksa setiap pasangan angka dengan satu kali lewat:

```python run
def pasangan(n):
    langkah = 0
    for i in range(n):
        for j in range(n):
            langkah += 1
    return langkah

for n in [10, 100, 1000]:
    print(n, "sekali lewat:", n, " setiap pasangan:", pasangan(n))
```
```output
10 sekali lewat: 10  setiap pasangan: 100
100 sekali lewat: 100  setiap pasangan: 10000
1000 sekali lewat: 1000  setiap pasangan: 1000000
```

Gandakan n dan sekali lewat butuh dua kali lebih lama, tetapi loop pasangan butuh empat kali lebih lama. Pada sejuta item, itu bedanya sepersekian detik dan berhari-hari.

## Notasi Big O

**Big O** menyebut pertumbuhannya dan mengabaikan konstanta serta suku kecil: loop yang mengerjakan 3n + 5 langkah cukup disebut **O(n)**. Kelas yang umum, dari cepat ke lambat:

| Big O | Nama | Contoh | n = 1 000 000 |
| --- | --- | --- | --- |
| O(1) | konstan | `d[key]`, `x in sebuah_set`, `lst[i]` | 1 langkah |
| O(log n) | logaritmik | binary search | sekitar 20 langkah |
| O(n) | linear | satu loop, `x in sebuah_list`, `max()` | sejuta langkah |
| O(n log n) | n log n | `sorted()`, merge sort | sekitar 20 juta |
| O(n²) | kuadratik | loop di dalam loop atas data yang sama | satu triliun |
| O(2ⁿ) | eksponensial | mencoba setiap himpunan bagian | tidak pernah selesai |

`log n` tumbuh sangat lambat karena menghitung berapa kali n bisa dibagi dua sampai menjadi 1, dan sejuta sampai di sana setelah sekitar dua puluh kali dibagi dua.

```python run
n = 1_000_000
bagi_dua = 0
while n > 1:
    n //= 2
    bagi_dua += 1
print("dibagi dua:", bagi_dua)
```
```output
dibagi dua: 19
```

## Struktur data yang menentukan

Kebanyakan kode Python yang lambat menjadi lambat karena memakai struktur yang salah, bukan karena Python lambat. `x in sebuah_list` memeriksa item satu per satu (O(n)); `x in sebuah_set` langsung melompat ke tempat yang tepat lewat hash (O(1)). Di sini langkahnya dihitung sesuai cara kerja tiap struktur:

```python run
nama = [f"user{i}" for i in range(100_000)]
dicari = ["user5", "user99999", "tidakada"]

# list: bandingkan dengan setiap item sampai cocok
for d in dicari:
    langkah = 0
    for n in nama:
        langkah += 1
        if n == d:
            break
    print(d, "langkah list:", langkah)

cari = set(nama)             # dibuat sekali: O(n)
print("cek di set:", [d in cari for d in dicari], "sekitar 1 langkah masing-masing")
```
```output
user5 langkah list: 6
user99999 langkah list: 100000
tidakada langkah list: 100000
cek di set: [True, True, False] sekitar 1 langkah masing-masing
```

Membuat set butuh satu kali lewat, jadi langsung balik modal begitu kamu mencari lebih dari beberapa kali. Begitu juga dictionary dengan id sebagai kunci, alih-alih mencari di list berisi data.

## Memori, dan biaya mengurutkan lebih dulu

Big O juga menggambarkan **memori**. Set di atas memakai memori tambahan O(n) untuk menghemat waktu di setiap pencarian: menukar memori dengan waktu adalah optimasi paling umum yang ada. Yang lain adalah mengerjakan pekerjaan mahal sekali saja: mengurutkan butuh O(n log n), dan setelahnya setiap pencarian bisa O(log n), seperti yang ditunjukkan pelajaran berikutnya.

<!-- quiz -->
1. Sebuah fungsi melakukan loop sekali atas list berisi n item dan mengerjakan 4 operasi per item, ditambah 10 di awal. Berapa Big O-nya?
   - [ ] O(4n + 10)
   - [x] O(n)
   - [ ] O(1)
   > Big O hanya menyimpan bagaimana jumlahnya tumbuh: konstanta dan suku kecil dibuang, jadi 4n + 10 adalah O(n).
2. Fungsi O(n²) butuh 1 detik untuk 1 000 item. Kira-kira berapa lama untuk 2 000?
   - [ ] 2 detik
   - [x] 4 detik
   - [ ] 1 detik
   > Menggandakan n mengalikan n² dengan empat.
3. Mengapa `x in set_saya` lebih cepat daripada `x in list_saya` untuk koleksi besar?
   - [x] Set menemukan item lewat hash-nya dalam sekitar satu langkah; list membandingkan item satu per satu
   - [ ] Set disimpan dalam keadaan terurut
   - [ ] List tidak bisa menyimpan string dengan efisien
   > Cek keanggotaan di set atau dict rata-rata O(1); di list O(n).
4. Mana yang tumbuh paling lambat?
   - [x] O(log n)
   - [ ] O(n)
   - [ ] O(n log n)
   > log n menghitung berapa kali dibagi dua: untuk sejuta item hanya sekitar 20.
<!-- /quiz -->
