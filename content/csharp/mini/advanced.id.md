---
title: Proyek mini: buku kas dengan undo
---

Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku kas dengan undo

Kelola rekening sebuah toko kecil dan jawab perintah, satu per baris (baris kosong diabaikan). Setiap rekening adalah list perubahan bertanda; saldonya adalah jumlah semua perubahan itu.

**Perintah.**

- `open <nama> <jumlah>` membuka rekening dengan perubahan pertama `+jumlah`.
- `deposit <nama> <jumlah>` menambahkan `+jumlah`; `withdraw <nama> <jumlah>` menambahkan `-jumlah`.
- `transfer <dari> <ke> <jumlah>` menambahkan `-jumlah` ke rekening pertama dan `+jumlah` ke rekening kedua.
- `undo` membatalkan perintah terakhir yang mengubah sesuatu dan mencetak `undone <perintah itu>`, kata-katanya digabung dengan satu spasi. Beberapa `undo` berturut-turut mundur lebih jauh.
- `history <nama>` mencetak `<nama>: ` lalu perubahan beserta tandanya, digabung dengan `, `, misalnya `sari: +100, -30, +20`.
- `report` mencetak `<nama> <saldo>` untuk setiap rekening, saldo tertinggi lebih dulu dan saldo yang sama diurutkan menurut abjad, lalu `total <jumlah semua saldo>`. Jika belum ada rekening, cetak `(no accounts)`.

Perintah yang mengubah data (open, deposit, withdraw, transfer) tidak mencetak apa pun. Setelah perintah terakhir, cetak `accounts <banyak rekening>`.

**Error** mencetak satu baris, tidak mengubah apa pun, dan tidak bisa di-undo. Periksa dengan urutan ini:

1. `error: unknown command <kata>`,
2. `error: usage: <perintah dan kata-katanya>` jika banyaknya kata salah, misalnya `usage: transfer <from> <to> <amount>` atau `usage: undo`,
3. `error: bad amount <x>` jika jumlahnya bukan bilangan bulat 1 sampai 999999 yang hanya ditulis dengan angka,
4. `error: account exists <nama>` (open), `error: no account <nama>` (perintah lainnya, nama pertama lebih dulu),
5. `error: same account` jika transfer menyebut rekening yang sama dua kali,
6. `error: insufficient funds <nama>` jika withdraw atau transfer membuat saldo menjadi negatif,
7. `error: nothing to undo`.

Bangun `undo` dari snapshot: sebelum sebuah perintah mengubah apa pun, simpan salinan semua rekening bersama perintahnya, lalu `undo` mengembalikan salinan terakhir. Salinannya harus dalam (salin list-nya juga, bukan hanya map-nya), kalau tidak perubahan berikutnya ikut masuk ke salinan. Pakai alat fungsional bahasamu (map, filter, sum, sort dengan key) untuk `history` dan `report`.

```csharp starter
using System;
using System.Collections.Generic;
using System.Linq;

class LedgerException : Exception
{
    public LedgerException(string message) : base(message) { }
}

class Ledger
{
    public Dictionary<string, List<int>> Accounts = new(); // name -> signed changes
    public Stack<(string Line, Dictionary<string, List<int>> Before)> Undo = new();

    /// <summary>A deep copy: the lists are copied too, so later changes cannot reach it.</summary>
    public Dictionary<string, List<int>> Snapshot()
    {
        // tulis kodemu di sini
        return Accounts;
    }

    public int Balance(string name)
    {
        // tulis kodemu di sini
        return 0;
    }

    public List<string> Ranking()
    {
        // tulis kodemu di sini
        return new List<string>();
    }
}

static class Program
{
    static readonly Dictionary<string, (string Usage, int Size)> Commands = new()
    {
        ["open"] = ("open <name> <amount>", 2),
        ["deposit"] = ("deposit <name> <amount>", 2),
        ["withdraw"] = ("withdraw <name> <amount>", 2),
        ["transfer"] = ("transfer <from> <to> <amount>", 3),
        ["undo"] = ("undo", 0),
        ["history"] = ("history <name>", 1),
        ["report"] = ("report", 0),
    };

    /// <summary>A whole number from 1 to 999999, written with digits only.</summary>
    static int Amount(string text)
    {
        // tulis kodemu di sini
        return 0;
    }

    /// <summary>Carries out one command and returns the lines to print.</summary>
    static List<string> Run(Ledger ledger, string[] words)
    {
        // tulis kodemu di sini
        return new List<string>();
    }

    static void Main()
    {
        var ledger = new Ledger();
        string? raw;
        while ((raw = Console.ReadLine()) != null)
        {
            var words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
            if (words.Length == 0) continue;
            try
            {
                foreach (var line in Run(ledger, words)) Console.WriteLine(line);
            }
            catch (LedgerException e)
            {
                Console.WriteLine($"error: {e.Message}");
            }
        }
        Console.WriteLine($"accounts {ledger.Accounts.Count}");
    }
}
```

```csharp solution
using System;
using System.Collections.Generic;
using System.Linq;

class LedgerException : Exception
{
    public LedgerException(string message) : base(message) { }
}

class Ledger
{
    public Dictionary<string, List<int>> Accounts = new(); // name -> signed changes
    public Stack<(string Line, Dictionary<string, List<int>> Before)> Undo = new();

    /// <summary>A deep copy: the lists are copied too, so later changes cannot reach it.</summary>
    public Dictionary<string, List<int>> Snapshot() =>
        Accounts.ToDictionary(kv => kv.Key, kv => new List<int>(kv.Value));

    public int Balance(string name) => Accounts[name].Sum();

    public List<int> Changes(string name) =>
        Accounts.TryGetValue(name, out var c) ? c : throw new LedgerException($"no account {name}");

    public List<string> Ranking() =>
        Accounts.Keys.OrderByDescending(Balance).ThenBy(n => n, StringComparer.Ordinal).ToList();
}

static class Program
{
    static readonly Dictionary<string, (string Usage, int Size)> Commands = new()
    {
        ["open"] = ("open <name> <amount>", 2),
        ["deposit"] = ("deposit <name> <amount>", 2),
        ["withdraw"] = ("withdraw <name> <amount>", 2),
        ["transfer"] = ("transfer <from> <to> <amount>", 3),
        ["undo"] = ("undo", 0),
        ["history"] = ("history <name>", 1),
        ["report"] = ("report", 0),
    };

    /// <summary>A whole number from 1 to 999999, written with digits only.</summary>
    static int Amount(string text)
    {
        if (text.Length < 1 || text.Length > 6 || !text.All(c => c >= '0' && c <= '9') || int.Parse(text) < 1)
            throw new LedgerException($"bad amount {text}");
        return int.Parse(text);
    }

    /// <summary>Carries out one command and returns the lines to print.</summary>
    static List<string> Run(Ledger ledger, string[] words)
    {
        string command = words[0];
        string[] args = words[1..];
        if (!Commands.TryGetValue(command, out var spec)) throw new LedgerException($"unknown command {command}");
        if (args.Length != spec.Size) throw new LedgerException($"usage: {spec.Usage}");
        var acc = ledger.Accounts;
        switch (command)
        {
            case "undo":
                if (ledger.Undo.Count == 0) throw new LedgerException("nothing to undo");
                var (line, before) = ledger.Undo.Pop();
                ledger.Accounts = before;
                return new List<string> { $"undone {line}" };
            case "history":
                return new List<string> { $"{args[0]}: " + string.Join(", ", ledger.Changes(args[0]).Select(c => c > 0 ? $"+{c}" : $"{c}")) };
            case "report":
                if (acc.Count == 0) return new List<string> { "(no accounts)" };
                var lines = ledger.Ranking().Select(n => $"{n} {ledger.Balance(n)}").ToList();
                lines.Add($"total {acc.Keys.Sum(ledger.Balance)}");
                return lines;
        }
        int a = Amount(args[^1]);
        var snapshot = ledger.Snapshot();
        switch (command)
        {
            case "open":
                if (acc.ContainsKey(args[0])) throw new LedgerException($"account exists {args[0]}");
                acc[args[0]] = new List<int> { a };
                break;
            case "deposit":
                ledger.Changes(args[0]).Add(a);
                break;
            case "withdraw":
                var c = ledger.Changes(args[0]);
                if (ledger.Balance(args[0]) < a) throw new LedgerException($"insufficient funds {args[0]}");
                c.Add(-a);
                break;
            default:
                var from = ledger.Changes(args[0]);
                var to = ledger.Changes(args[1]);
                if (args[0] == args[1]) throw new LedgerException("same account");
                if (ledger.Balance(args[0]) < a) throw new LedgerException($"insufficient funds {args[0]}");
                from.Add(-a);
                to.Add(a);
                break;
        }
        ledger.Undo.Push((string.Join(" ", words), snapshot));
        return new List<string>();
    }

    static void Main()
    {
        var ledger = new Ledger();
        string? raw;
        while ((raw = Console.ReadLine()) != null)
        {
            var words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
            if (words.Length == 0) continue;
            try
            {
                foreach (var line in Run(ledger, words)) Console.WriteLine(line);
            }
            catch (LedgerException e)
            {
                Console.WriteLine($"error: {e.Message}");
            }
        }
        Console.WriteLine($"accounts {ledger.Accounts.Count}");
    }
}
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

**Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
<!-- /task -->
