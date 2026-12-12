---
title: Input dan output
level: beginner
minutes: 25
summary: Membaca baris dengan Console.ReadLine sampai null, mem-parse dengan Split dan TryParse, memformat dengan alignment dan string format, serta menulis error ke Console.Error.
---

## Membaca input

`Console.ReadLine()` mengembalikan baris berikutnya tanpa karakter baris baru, atau `null` ketika input sudah habis, sehingga `while ((line = Console.ReadLine()) != null)` membaca setiap baris. Sebuah baris adalah teks: pecah menjadi kata dengan `Split`, lalu ubah setiap kata dengan `int.TryParse` atau `double.TryParse`, yang mengembalikan `false` untuk input yang salah alih-alih melempar exception.

```csharp run stdin="Sari 24\n1.5 2.25\n3 x\n"
string? first = Console.ReadLine();
string[] parts = (first ?? "").Split(' ');
string name = parts[0];
int age = int.Parse(parts[1]);
Console.WriteLine($"{name} will be {age + 1} next year");

double sum = 0;
int count = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    foreach (string word in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
    {
        if (double.TryParse(word, out double value))
        {
            sum += value;
            count++;
        }
    }
}
Console.WriteLine($"{count} numbers, sum {sum}");
```
```output
Sari will be 25 next year
3 numbers, sum 6.75
```

`string?` menyatakan variabel itu boleh `null`; `first ?? ""` mengubah baris yang tidak ada menjadi string kosong. Parsing angka memakai budaya (culture) saat ini: di mesin yang diatur ke bahasa Indonesia, `"1.5"` akan dibaca berbeda, jadi program yang membaca file data mengirim `CultureInfo.InvariantCulture` (build browser di sini selalu invariant).

## Memvalidasi setiap baris

Untuk input per baris, tangani setiap baris secara terpisah dan laporkan masalahnya alih-alih crash. `TryParse` memberimu jawaban sekaligus apakah berhasil.

```csharp run stdin="21\n12abc\n\n-4\n"
int number = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    number++;
    if (line.Length == 0)
        Console.WriteLine($"{number}: empty");
    else if (long.TryParse(line, out long value))
        Console.WriteLine($"{number}: {value} doubled is {value * 2}");
    else
        Console.WriteLine($"{number}: \"{line}\" is not a number");
}
```
```output
1: 21 doubled is 42
2: "12abc" is not a number
3: empty
4: -4 doubled is -8
```

## Memformat output

Lubang interpolasi menerima **alignment** setelah koma dan **format** setelah titik dua: `{name,-12}` rata kiri dalam 12 kolom, `{total,12:N2}` rata kanan dengan pemisah ribuan dan dua desimal. Format yang umum: `N2` (angka), `F1` (desimal tetap), `D3` (integer berisi nol di depan), `X` (heksadesimal), `P1` (persen), `E2` (notasi ilmiah). `Console.Error.WriteLine` menulis ke standard error, yang tetap terpisah dari output sebenarnya.

```csharp run
string[] items = { "tea", "fried rice", "cake" };
int[] qty = { 2, 1, 3 };
decimal[] price = { 5000m, 25000m, 18000.5m };

Console.WriteLine($"{"item",-12}{"qty",4}{"total",12}");
for (int i = 0; i < items.Length; i++)
{
    Console.WriteLine($"{items[i],-12}{qty[i],4}{qty[i] * price[i],12:N2}");
}
Console.WriteLine($"{42:D5}|{255:X}|{1234.5:E2}|{0.125:P1}|{2.0 / 3:F3}");
Console.Error.WriteLine("this line goes to stderr");
```
```output
item         qty       total
tea            2   10,000.00
fried rice     1   25,000.00
cake           3   54,001.50
00042|FF|1.23E+003|12.5 %|0.667
this line goes to stderr
```

Di halaman ini stderr ditampilkan setelah output biasa.

<!-- quiz -->
1. Apa yang dikembalikan Console.ReadLine() di akhir input?
   - [x] null
   - [ ] String kosong
   - [ ] -1
   > Baris kosong adalah "", bukan null.
2. Mengapa lebih memilih TryParse daripada Parse untuk input?
   - [x] Ia mengembalikan false alih-alih melempar exception untuk teks yang salah
   - [ ] Lebih cepat
   - [ ] Parse tidak ada
   > Input yang salah itu wajar, bukan luar biasa.
3. Apa yang dilakukan `{x,-8}` di string terinterpolasi?
   - [x] Rata kiri x dalam 8 kolom
   - [ ] Rata kanan
   - [ ] Mencetak 8 desimal
   > Lebar positif berarti rata kanan.
4. Format mana yang mencetak 1234567.891 sebagai 1,234,567.89?
   - [x] `N2`
   - [ ] `F2`
   - [ ] `D2`
   > F2 tidak memakai pemisah.
<!-- /quiz -->
