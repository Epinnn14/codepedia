---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Kapan `var` menjadi pilihan yang baik?
   - [x] Ketika tipenya jelas dari sisi kanan
   - [ ] Selalu, agar tidak banyak mengetik
   - [ ] Tidak pernah
   > var list = new List<int>(); sudah jelas.
2. Apa yang dilakukan `order with { Qty = 3 }`?
   - [x] Mengembalikan salinan record dengan Qty diubah
   - [ ] Mengubah order di tempat
   - [ ] Membandingkan Qty dengan 3
   > Yang asli tidak berubah.
3. Penamaan mana yang cocok untuk field privat di C#?
   - [x] `_balance`
   - [ ] `Balance`
   - [ ] `BALANCE`
   > Property memakai PascalCase.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi ditulis seperti C (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `static string Summary(IReadOnlyList<long> nums)` secara idiomatis dengan LINQ dan interpolasi string. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang bisa di-parse sebagai bilangan bulat, lalu cetak ringkasannya.

```csharp starter
static string Summary(IReadOnlyList<long> nums)
{
    // tulis kodemu di sini
    long sum = 0;
    long max = -999999999999;
    int evens = 0;
    for (int i = 0; i < nums.Count; i++)
    {
        sum = sum + nums[i];
        if (nums[i] > max)
            max = nums[i];
        if (nums[i] % 2 == 0)
            evens = evens + 1;
    }
    string maxText = max == -999999999999 ? "-" : max.ToString();
    return "count=" + nums.Count + " sum=" + sum + " max=" + maxText + " evens=" + evens;
}

var nums = new List<long>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    long value;
    if (long.TryParse(line, out value))
        nums.Add(value);
}
Console.WriteLine(Summary(nums));
```

```csharp solution
static string Summary(IReadOnlyList<long> nums)
{
    string max = nums.Count == 0 ? "-" : nums.Max().ToString();
    return $"count={nums.Count} sum={nums.Sum()} max={max} evens={nums.Count(n => n % 2 == 0)}";
}

var nums = new List<long>();
string? line;
while ((line = Console.ReadLine()) != null)
    if (long.TryParse(line, out long value))
        nums.Add(value);
Console.WriteLine(Summary(nums));
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Teori.** Penanda `-999999999999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. Memeriksa `Count == 0` menyatakan kondisi sebenarnya, dan `Max()`, `Sum()`, serta `Count(predikat)` masing-masing menamai apa yang dilakukan loop lama. `IReadOnlyList<long>` memberi tahu pemanggil bahwa method tidak akan mengubah list mereka dan menerima array maupun list.

**Praktik.** `out long value` mendeklarasikan variabel di tempat pertama dipakai, dan satu string interpolasi menggantikan tujuh operasi `+`.
<!-- /task -->

<!-- task -->
## Pesanan dengan nilai bawaan

Definisikan `record Order` dengan property init-only dan nilai bawaan: `Item = "unknown"`, `Qty = 1`, `Express = false`, `Note = null` (sebuah `string?`). Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); mulai dari `new Order()` lalu terapkan setiap pasangan yang valid dengan `with`. Key yang tidak dikenal dan nilai yang buruk diabaikan. Cetak `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    var order = new Order();
    // tulis kodemu di sini
}

record Order
{
    public string Item { get; init; } = "unknown";
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    var order = new Order();
    foreach (string pair in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
    {
        string[] kv = pair.Split('=', 2);
        if (kv.Length != 2)
            continue;
        order = kv[0] switch
        {
            "item" => order with { Item = kv[1] },
            "qty" when int.TryParse(kv[1], out int q) => order with { Qty = q },
            "express" when bool.TryParse(kv[1], out bool e) => order with { Express = e },
            "note" => order with { Note = kv[1] },
            _ => order,
        };
    }
    Console.WriteLine(order);
}

record Order
{
    public string Item { get; init; } = "unknown";
    public int Qty { get; init; } = 1;
    public bool Express { get; init; }
    public string? Note { get; init; }

    public override string ToString() =>
        $"{Qty}x {Item}{(Express ? " (express)" : "")}{(Note is null ? "" : $" - {Note}")}";
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** Inisialisasi property memberi setiap field nilai bawaannya, dan `init` berarti nilai hanya bisa diatur ketika objek dibuat, jadi sebuah `Order` tidak pernah berubah setelah itu. `with` membuat salinan yang diubah, begitulah nilai immutable "diperbarui". Penjaga `when` di cabang switch sekaligus memvalidasi dan mem-parse (`int.TryParse(..., out int q)`), dan penjaga yang gagal jatuh ke `_ => order`, sehingga pasangan itu diabaikan.

**Praktik.** Meng-override `ToString()` menaruh aturan tampilan di samping datanya, sehingga `Console.WriteLine(order)` mencetak barisnya.
<!-- /task -->
