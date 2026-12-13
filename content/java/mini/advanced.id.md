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

```java starter
import java.util.*;

public class Main {
    static class LedgerException extends Exception {
        LedgerException(String message) { super(message); }
    }

    static final Map<String, String> USAGE = Map.of(
        "open", "open <name> <amount>",
        "deposit", "deposit <name> <amount>",
        "withdraw", "withdraw <name> <amount>",
        "transfer", "transfer <from> <to> <amount>",
        "undo", "undo",
        "history", "history <name>",
        "report", "report");
    static final Map<String, Integer> SIZE = Map.of("open", 2, "deposit", 2, "withdraw", 2, "transfer", 3, "undo", 0, "history", 1, "report", 0);

    /** A whole number from 1 to 999999, written with digits only. */
    static int amount(String text) throws LedgerException {
        // tulis kodemu di sini
        return 0;
    }

    record Step(String line, Map<String, List<Integer>> before) {}

    static class Ledger {
        Map<String, List<Integer>> accounts = new HashMap<>(); // name -> signed changes
        Deque<Step> undo = new ArrayDeque<>();

        /** A deep copy: the lists are copied too, so later changes cannot reach it. */
        Map<String, List<Integer>> snapshot() {
            // tulis kodemu di sini
            return accounts;
        }

        int balance(String name) {
            // tulis kodemu di sini
            return 0;
        }

        List<String> ranking() {
            // tulis kodemu di sini
            return new ArrayList<>();
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Ledger ledger, String[] words) throws LedgerException {
        // tulis kodemu di sini
        return new ArrayList<>();
    }

    public static void main(String[] args) {
        Ledger ledger = new Ledger();
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(ledger, line.split("\\s+"))) System.out.println(out);
            } catch (LedgerException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("accounts " + ledger.accounts.size());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class LedgerException extends Exception {
        LedgerException(String message) { super(message); }
    }

    static final Map<String, String> USAGE = Map.of(
        "open", "open <name> <amount>",
        "deposit", "deposit <name> <amount>",
        "withdraw", "withdraw <name> <amount>",
        "transfer", "transfer <from> <to> <amount>",
        "undo", "undo",
        "history", "history <name>",
        "report", "report");
    static final Map<String, Integer> SIZE = Map.of("open", 2, "deposit", 2, "withdraw", 2, "transfer", 3, "undo", 0, "history", 1, "report", 0);

    /** A whole number from 1 to 999999, written with digits only. */
    static int amount(String text) throws LedgerException {
        if (!text.matches("[0-9]{1,6}") || Integer.parseInt(text) < 1) throw new LedgerException("bad amount " + text);
        return Integer.parseInt(text);
    }

    record Step(String line, Map<String, List<Integer>> before) {}

    static class Ledger {
        Map<String, List<Integer>> accounts = new HashMap<>(); // name -> signed changes
        Deque<Step> undo = new ArrayDeque<>();

        /** A deep copy: the lists are copied too, so later changes cannot reach it. */
        Map<String, List<Integer>> snapshot() {
            Map<String, List<Integer>> copy = new HashMap<>();
            accounts.forEach((name, changes) -> copy.put(name, new ArrayList<>(changes)));
            return copy;
        }

        int balance(String name) {
            return accounts.get(name).stream().mapToInt(Integer::intValue).sum();
        }

        List<Integer> changes(String name) throws LedgerException {
            List<Integer> c = accounts.get(name);
            if (c == null) throw new LedgerException("no account " + name);
            return c;
        }

        List<String> ranking() {
            List<String> names = new ArrayList<>(accounts.keySet());
            names.sort(Comparator.comparingInt((String n) -> -balance(n)).thenComparing(Comparator.naturalOrder()));
            return names;
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Ledger ledger, String[] words) throws LedgerException {
        String command = words[0];
        String[] args = Arrays.copyOfRange(words, 1, words.length);
        if (!USAGE.containsKey(command)) throw new LedgerException("unknown command " + command);
        if (args.length != SIZE.get(command)) throw new LedgerException("usage: " + USAGE.get(command));
        Map<String, List<Integer>> acc = ledger.accounts;
        switch (command) {
            case "undo" -> {
                Step last = ledger.undo.pollLast();
                if (last == null) throw new LedgerException("nothing to undo");
                ledger.accounts = last.before();
                return List.of("undone " + last.line());
            }
            case "history" -> {
                List<String> parts = new ArrayList<>();
                for (int c : ledger.changes(args[0])) parts.add(String.format("%+d", c));
                return List.of(args[0] + ": " + String.join(", ", parts));
            }
            case "report" -> {
                if (acc.isEmpty()) return List.of("(no accounts)");
                List<String> lines = new ArrayList<>();
                for (String n : ledger.ranking()) lines.add(n + " " + ledger.balance(n));
                lines.add("total " + acc.keySet().stream().mapToInt(ledger::balance).sum());
                return lines;
            }
            default -> { }
        }
        int a = amount(args[args.length - 1]);
        Map<String, List<Integer>> before = ledger.snapshot();
        switch (command) {
            case "open" -> {
                if (acc.containsKey(args[0])) throw new LedgerException("account exists " + args[0]);
                acc.put(args[0], new ArrayList<>(List.of(a)));
            }
            case "deposit" -> ledger.changes(args[0]).add(a);
            case "withdraw" -> {
                List<Integer> c = ledger.changes(args[0]);
                if (ledger.balance(args[0]) < a) throw new LedgerException("insufficient funds " + args[0]);
                c.add(-a);
            }
            default -> {
                List<Integer> from = ledger.changes(args[0]);
                List<Integer> to = ledger.changes(args[1]);
                if (args[0].equals(args[1])) throw new LedgerException("same account");
                if (ledger.balance(args[0]) < a) throw new LedgerException("insufficient funds " + args[0]);
                from.add(-a);
                to.add(a);
            }
        }
        ledger.undo.addLast(new Step(String.join(" ", words), before));
        return List.of();
    }

    public static void main(String[] args) {
        Ledger ledger = new Ledger();
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(ledger, line.split("\\s+"))) System.out.println(out);
            } catch (LedgerException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("accounts " + ledger.accounts.size());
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
