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

```ruby starter
class LedgerError < StandardError; end

COMMANDS = {
  'open' => ['open <name> <amount>', 2],
  'deposit' => ['deposit <name> <amount>', 2],
  'withdraw' => ['withdraw <name> <amount>', 2],
  'transfer' => ['transfer <from> <to> <amount>', 3],
  'undo' => ['undo', 0],
  'history' => ['history <name>', 1],
  'report' => ['report', 0]
}.freeze

# A whole number from 1 to 999999, written with digits only.
def amount(text)
  # tulis kodemu di sini
  0
end

class Ledger
  attr_accessor :accounts
  attr_reader :undo

  def initialize
    @accounts = {} # name -> array of signed changes
    @undo = [] # [command line, accounts before it]
  end

  # A deep copy: the arrays are copied too, so later changes cannot reach it.
  def snapshot
    # tulis kodemu di sini
    @accounts
  end

  def balance(name)
    # tulis kodemu di sini
    0
  end

  def ranking
    # tulis kodemu di sini
    []
  end
end

# Carries out one command and returns the lines to print.
def run(ledger, words)
  # tulis kodemu di sini
  []
end

ledger = Ledger.new
$stdin.each_line do |raw|
  words = raw.split
  next if words.empty?

  begin
    run(ledger, words).each { |line| puts line }
  rescue LedgerError => e
    puts "error: #{e.message}"
  end
end
puts "accounts #{ledger.accounts.size}"
```

```ruby solution
class LedgerError < StandardError; end

COMMANDS = {
  'open' => ['open <name> <amount>', 2],
  'deposit' => ['deposit <name> <amount>', 2],
  'withdraw' => ['withdraw <name> <amount>', 2],
  'transfer' => ['transfer <from> <to> <amount>', 3],
  'undo' => ['undo', 0],
  'history' => ['history <name>', 1],
  'report' => ['report', 0]
}.freeze

# A whole number from 1 to 999999, written with digits only.
def amount(text)
  raise LedgerError, "bad amount #{text}" unless text.match?(/\A[0-9]{1,6}\z/) && text.to_i >= 1

  text.to_i
end

class Ledger
  attr_accessor :accounts
  attr_reader :undo

  def initialize
    @accounts = {} # name -> array of signed changes
    @undo = [] # [command line, accounts before it]
  end

  # A deep copy: the arrays are copied too, so later changes cannot reach it.
  def snapshot
    @accounts.transform_values(&:dup)
  end

  def balance(name)
    @accounts.fetch(name).sum
  end

  def changes(name)
    @accounts.fetch(name) { raise LedgerError, "no account #{name}" }
  end

  def ranking
    @accounts.keys.sort_by { |n| [-balance(n), n] }
  end
end

# Carries out one command and returns the lines to print.
def run(ledger, words)
  command, *args = words
  usage, size = COMMANDS.fetch(command) { raise LedgerError, "unknown command #{command}" }
  raise LedgerError, "usage: #{usage}" unless args.size == size

  acc = ledger.accounts
  case command
  when 'undo'
    line, before = ledger.undo.pop
    raise LedgerError, 'nothing to undo' unless line

    ledger.accounts = before
    return ["undone #{line}"]
  when 'history'
    return ["#{args[0]}: " + ledger.changes(args[0]).map { |c| c.positive? ? "+#{c}" : c.to_s }.join(', ')]
  when 'report'
    return ['(no accounts)'] if acc.empty?

    return ledger.ranking.map { |n| "#{n} #{ledger.balance(n)}" } + ["total #{acc.keys.sum { |n| ledger.balance(n) }}"]
  end
  a = amount(args.last)
  before = ledger.snapshot
  case command
  when 'open'
    raise LedgerError, "account exists #{args[0]}" if acc.key?(args[0])

    acc[args[0]] = [a]
  when 'deposit'
    ledger.changes(args[0]) << a
  when 'withdraw'
    c = ledger.changes(args[0])
    raise LedgerError, "insufficient funds #{args[0]}" if ledger.balance(args[0]) < a

    c << -a
  else
    from = ledger.changes(args[0])
    to = ledger.changes(args[1])
    raise LedgerError, 'same account' if args[0] == args[1]
    raise LedgerError, "insufficient funds #{args[0]}" if ledger.balance(args[0]) < a

    from << -a
    to << a
  end
  ledger.undo << [words.join(' '), before]
  []
end

ledger = Ledger.new
$stdin.each_line do |raw|
  words = raw.split
  next if words.empty?

  begin
    run(ledger, words).each { |line| puts line }
  rescue LedgerError => e
    puts "error: #{e.message}"
  end
end
puts "accounts #{ledger.accounts.size}"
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
