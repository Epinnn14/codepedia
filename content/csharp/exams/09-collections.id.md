---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Apa yang terjadi pada `list[5]` untuk List berisi 2 elemen?
   - [x] ArgumentOutOfRangeException dilempar
   - [ ] Mengembalikan 0
   - [ ] List-nya membesar
   > Array melempar IndexOutOfRangeException.
2. Apa beda array dan `List<T>`?
   - [x] Array punya panjang tetap; List membesar dengan Add
   - [ ] Tidak ada
   - [ ] List hanya bisa menampung int
   > Keduanya berindeks mulai 0.
3. Apa arti `^1` pada `items[^1]`?
   - [x] Elemen terakhir
   - [ ] Elemen pertama
   - [ ] Xor bitwise
   > ^2 adalah elemen kedua dari belakang.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).

```csharp starter
var players = new List<(string Name, int Score)>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    players.Add((p[0], int.Parse(p[1])));
}
// tulis kodemu di sini
```

```csharp solution
var players = new List<(string Name, int Score)>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    players.Add((p[0], int.Parse(p[1])));
}
players.Sort((x, y) => x.Score != y.Score
    ? y.Score.CompareTo(x.Score)
    : string.CompareOrdinal(x.Name, y.Name));
int rank = 0;
for (int i = 0; i < players.Count; i++)
{
    if (i == 0 || players[i].Score != players[i - 1].Score)
        rank = i + 1;
    Console.WriteLine($"{rank}. {players[i].Name} {players[i].Score}");
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** `List<T>.Sort` menerima perbandingan yang mengembalikan bilangan negatif, nol, atau positif. Membandingkan `y` dengan `x` membalik urutan untuk skor; nama memutus seri. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `i + 1`, yang melewati tempat yang dipakai bersama.

**Praktik.** List berisi tuple bernama (`(string Name, int Score)`) menyimpan pasangan tanpa perlu mendeklarasikan class.
<!-- /task -->

<!-- task -->
## Rotasi dan jendela

Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.

```csharp starter
int[] nums = Console.ReadLine()!.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray();
int k = int.Parse(Console.ReadLine()!);
// tulis kodemu di sini
```

```csharp solution
int[] nums = Console.ReadLine()!.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray();
int k = int.Parse(Console.ReadLine()!);
int n = nums.Length;
int shift = n == 0 ? 0 : k % n;
int[] rotated = [.. nums[shift..], .. nums[..shift]];
Console.WriteLine(string.Join(" ", rotated));
if (n < 3)
{
    Console.WriteLine("too short");
}
else
{
    int window = nums[0] + nums[1] + nums[2];
    int best = window;
    for (int i = 3; i < n; i++)
    {
        window += nums[i] - nums[i - 3];
        best = Math.Max(best, window);
    }
    Console.WriteLine(best);
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Teori.** `k % n` membuang putaran penuh, jadi rotasi 5 pada 2 item sama dengan rotasi 1. Range memotong array (`nums[shift..]` dari `shift` sampai akhir) dan collection expression dengan spread (`[.. a, .. b]`) menggabungkan kedua bagian menjadi array baru, tanpa mengubah `nums`. Jendela geser menambahkan bilangan baru dan membuang yang keluar, jadi setiap langkah O(1).

**Praktik.** Memulai `best` dari jendela pertama, bukan dari 0, menangani list yang isinya bilangan negatif semua.
<!-- /task -->
