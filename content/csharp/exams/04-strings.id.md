---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Bisakah mengubah karakter dengan `s[0] = 'X';`?
   - [x] Tidak, string bersifat immutable
   - [ ] Ya
   - [ ] Hanya untuk ASCII
   > Bangun string baru atau pakai StringBuilder.
2. Apa hasil `"a,b,,c".Split(',', StringSplitOptions.RemoveEmptyEntries)`?
   - [x] ["a", "b", "c"]
   - [ ] ["a", "b", "", "c"]
   - [ ] ["a,b,,c"]
   > Tanpa opsi itu item kosong tetap ada.
3. Mengapa memakai StringBuilder di dalam loop?
   - [x] Setiap + membangun string baru; StringBuilder menambah di tempat
   - [ ] Ia wajib untuk interpolasi
   - [ ] Ia mengurutkan teks
   > Panggil ToString() di akhir.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```csharp starter
string name = Console.ReadLine() ?? "";
string[] words = name.Split(' ', StringSplitOptions.RemoveEmptyEntries);
// tulis kodemu di sini
```

```csharp solution
string name = Console.ReadLine() ?? "";
string[] words = name.Split(' ', StringSplitOptions.RemoveEmptyEntries);
var titled = new List<string>();
var initials = new StringBuilder();
foreach (string w in words)
{
    titled.Add(char.ToUpper(w[0]) + w[1..].ToLower());
    initials.Append(char.ToUpper(w[0])).Append('.');
}
Console.WriteLine(string.Join(" ", titled));
Console.WriteLine(initials);
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Teori.** `Split` dengan `RemoveEmptyEntries` membuang potongan kosong yang muncul dari deretan spasi. String bersifat immutable, jadi setiap kata dibangun ulang: `w[1..]` adalah range yang mengambil semua karakter setelah yang pertama, dan `char.ToUpper` bekerja pada satu karakter.

**Praktik.** `string.Join(" ", …)` menaruh tepat satu spasi di antara kata, dan `StringBuilder` mengumpulkan inisial tanpa membuat string baru untuk setiap huruf.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    // tulis kodemu di sini
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    var kept = new StringBuilder();
    foreach (char c in line)
        if (char.IsLetterOrDigit(c))
            kept.Append(char.ToLower(c));
    string s = kept.ToString();
    bool same = true;
    for (int i = 0, j = s.Length - 1; i < j; i++, j--)
        if (s[i] != s[j])
            same = false;
    Console.WriteLine(same ? "yes" : "no");
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** `char.IsLetterOrDigit` hanya menyimpan karakter yang penting dan `char.ToLower` menghapus perbedaan huruf besar/kecil. Dua indeks yang berjalan saling mendekat membandingkan karakter pertama dan terakhir, lalu pasangan berikutnya, dan berhenti di tengah.

**Praktik.** Loop `for` boleh mendeklarasikan dan memajukan dua variabel sekaligus: `for (int i = 0, j = s.Length - 1; i < j; i++, j--)`.
<!-- /task -->
