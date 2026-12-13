"""Writes the mini projects: content/<lang>/mini/<level>.{en,id}.md, one coding task each,
in the same format as the chapter exams (without the quiz). Run from the repository root."""
import os, sys, textwrap
sys.path.insert(0, 'tools/content')
sys.path.insert(0, 'tools/content/mini')
import receipt, gradebook, ledger

FENCE = {'python': 'python', 'javascript': 'javascript', 'typescript': 'typescript', 'go': 'go', 'java': 'java', 'rust': 'rust',
         'c': 'c', 'cpp': 'cpp', 'csharp': 'csharp', 'kotlin': 'kotlin', 'php': 'php', 'ruby': 'ruby'}
COMMENT = {l: ('#' if l in ('python', 'ruby') else '//') for l in FENCE}
TODO = {'en': 'your code here', 'id': 'tulis kodemu di sini'}
d = lambda s: textwrap.dedent(s).strip('\n')

PROJECTS = {
 'beginner': dict(
  module=receipt,
  title=('Mini project: a shopping receipt', 'Proyek mini: struk belanja'),
  task=('Shopping receipt', 'Struk belanja'),
  intro=('''
   A complete little program that uses what the Beginner chapters teach: reading input, text, whole numbers, decisions, loops and functions. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.
   ''', '''
   Program kecil yang lengkap, memakai isi bab-bab Pemula: membaca input, teks, bilangan bulat, percabangan, loop, dan fungsi. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.
   '''),
  statement=('''
   Read a shopping list and print a receipt.

   **Input.** The first line is the name of the shop. Every line after it is one item written as `name quantity price`, for example `rice 2 12500`. Empty lines are ignored.

   **Rules.**

   - Print the shop's name in capital letters first.
   - A line is valid when it has exactly three words, the quantity and the price are written with digits only, and the quantity is at least 1. Print any other line as `skipped: <the line>` and leave it out of everything else.
   - For a valid line print `<name> x<quantity> @ <price> = <quantity times price>`.
   - After the last line print a line of ten dashes, `----------`, then `items <valid lines>, units <sum of the quantities>`, `subtotal <sum of the line totals>`, `discount <d>`, `total <subtotal minus d>`, and `biggest <name> <total>` for the line with the largest total (the first one if two are equal), or `biggest -` when no line was valid.
   - The discount is 10% of the subtotal, rounded down, when the subtotal is at least 100000, and 0 otherwise.

   Use two helper functions, one that checks and splits a line and one that works out the discount (named in your language's style), so the main loop stays short.

   ```text
   Warung Sari          WARUNG SARI
   rice 2 12500         rice x2 @ 12500 = 25000
   tea two 5000         skipped: tea two 5000
   egg 10 2000          egg x10 @ 2000 = 20000
                        ----------
                        items 2, units 12
                        subtotal 45000
                        discount 0
                        total 45000
                        biggest rice 25000
   ```
   ''', '''
   Baca daftar belanja lalu cetak struknya.

   **Input.** Baris pertama adalah nama toko. Setiap baris sesudahnya adalah satu barang dengan format `nama jumlah harga`, misalnya `rice 2 12500`. Baris kosong diabaikan.

   **Aturan.**

   - Cetak nama toko dalam huruf kapital lebih dulu.
   - Sebuah baris sah jika berisi tepat tiga kata, jumlah dan harganya hanya berisi angka, dan jumlahnya minimal 1. Cetak baris lainnya sebagai `skipped: <barisnya>` dan jangan ikutkan dalam perhitungan apa pun.
   - Untuk baris yang sah, cetak `<nama> x<jumlah> @ <harga> = <jumlah kali harga>`.
   - Setelah baris terakhir, cetak satu baris berisi sepuluh tanda hubung, `----------`, lalu `items <banyak baris sah>, units <total jumlah>`, `subtotal <total semua baris>`, `discount <d>`, `total <subtotal dikurangi d>`, dan `biggest <nama> <total>` untuk baris dengan total terbesar (yang pertama jika ada yang sama), atau `biggest -` jika tidak ada baris yang sah.
   - Diskonnya 10% dari subtotal, dibulatkan ke bawah, jika subtotal minimal 100000, dan 0 jika tidak.

   Pakai dua fungsi pembantu, satu untuk memeriksa dan memecah baris dan satu untuk menghitung diskon (namanya mengikuti gaya bahasamu), supaya loop utamanya tetap pendek.

   ```text
   Warung Sari          WARUNG SARI
   rice 2 12500         rice x2 @ 12500 = 25000
   tea two 5000         skipped: tea two 5000
   egg 10 2000          egg x10 @ 2000 = 20000
                        ----------
                        items 2, units 12
                        subtotal 45000
                        discount 0
                        total 45000
                        biggest rice 25000
   ```
   '''),
  tests=[
   ('Warung Sari\nrice 2 12500\ntea two 5000\negg 10 2000\n',
    'WARUNG SARI\nrice x2 @ 12500 = 25000\nskipped: tea two 5000\negg x10 @ 2000 = 20000\n----------\nitems 2, units 12\nsubtotal 45000\ndiscount 0\ntotal 45000\nbiggest rice 25000\n'),
   ('Toko Budi\nlaptop 1 95000\nmouse 2 5000\n',
    'TOKO BUDI\nlaptop x1 @ 95000 = 95000\nmouse x2 @ 5000 = 10000\n----------\nitems 2, units 3\nsubtotal 105000\ndiscount 10500\ntotal 94500\nbiggest laptop 95000\n'),
   ('kios\npen 0 3000\nbook 2\ncup -1 500\n',
    'KIOS\nskipped: pen 0 3000\nskipped: book 2\nskipped: cup -1 500\n----------\nitems 0, units 0\nsubtotal 0\ndiscount 0\ntotal 0\nbiggest -\n'),
   ('Pasar Pagi\na 1 50000\n\nb 2 25000\n',
    'PASAR PAGI\na x1 @ 50000 = 50000\nb x2 @ 25000 = 50000\n----------\nitems 2, units 3\nsubtotal 100000\ndiscount 10000\ntotal 90000\nbiggest a 50000\n'),
  ],
  explain=('''
   **Theory.** The program is one pass over the input. Everything the summary needs (how many lines, how many units, the subtotal, the biggest line) is kept in variables declared before the loop and updated once per valid line, so nothing has to be stored or read twice. Checking a line in its own function keeps the rules in one place: the main loop only asks "is this line valid?" and either prints it or skips it. The discount is a pure function of the subtotal, which makes it easy to test on its own: 99999 gives 0, 100000 gives 10000.

   **Practice.** Split the line on spaces and check the number of words before looking at them, then check that the quantity and price contain only digits before converting them, so `two` or `-1` never reach the conversion. For the biggest line, compare with `>` rather than `>=`: then a later line with the same total does not replace the first one. Print the summary only after the loop has ended.
   ''', '''
   **Teori.** Program ini membaca input dalam satu putaran. Semua yang dibutuhkan ringkasan (berapa baris, berapa unit, subtotal, baris terbesar) disimpan di variabel yang dideklarasikan sebelum loop dan diperbarui sekali untuk setiap baris yang sah, jadi tidak ada yang perlu disimpan atau dibaca dua kali. Memeriksa baris di fungsi tersendiri menjaga aturannya di satu tempat: loop utama hanya bertanya "apakah baris ini sah?" lalu mencetaknya atau melewatinya. Diskon adalah fungsi murni dari subtotal, sehingga mudah diuji sendiri: 99999 menghasilkan 0, 100000 menghasilkan 10000.

   **Praktik.** Pecah baris berdasarkan spasi dan periksa banyaknya kata sebelum melihat isinya, lalu pastikan jumlah dan harga hanya berisi angka sebelum diubah menjadi bilangan, supaya `two` atau `-1` tidak pernah sampai ke konversi. Untuk baris terbesar, bandingkan dengan `>`, bukan `>=`: dengan begitu baris berikutnya yang totalnya sama tidak menggantikan baris pertama. Cetak ringkasan hanya setelah loop selesai.
   ''')),
 'intermediate': dict(
  module=gradebook,
  title=('Mini project: a gradebook', 'Proyek mini: buku nilai'),
  task=('Gradebook', 'Buku nilai'),
  intro=('''
   A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.
   ''', '''
   Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.
   '''),
  statement=('''
   Keep the scores of a class and answer commands, one per line (empty lines are ignored).

   **Commands.**

   - `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
   - `remove <name>` removes a student and prints `removed <name>`.
   - `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
   - `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

   After the last command print `students <how many>`.

   **Ranking.** Highest average first; equal averages in alphabetical order of name.

   **Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

   **Errors** print one line, and the program carries on with the next command:

   - `error: bad score <x>` when the score is not a whole number from 0 to 100,
   - `error: no student <name>` when `remove` names an unknown student,
   - `error: bad number <k>` when k is not a whole number of at least 1,
   - `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
   - `error: unknown command <word>` for anything else.

   `top` and `report` print `(no students)` when the gradebook is empty.

   Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.
   ''', '''
   Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

   **Perintah.**

   - `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
   - `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
   - `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
   - `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

   Setelah perintah terakhir, cetak `students <banyak siswa>`.

   **Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

   **Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

   **Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

   - `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
   - `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
   - `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
   - `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
   - `error: unknown command <kata>` untuk perintah lainnya.

   `top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

   Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.
   '''),
  tests=[
   ('add sari 90\nadd budi 70\nadd sari 81\nadd budi 75\nreport\n',
    'sari avg 85.5 best 90 n 2\nbudi avg 72.5 best 75 n 2\nstudents 2\n'),
   ('add cici 101\nadd cici abc\nadd cici 60\nremove dedi\nremove cici\nreport\ndance\n',
    'error: bad score 101\nerror: bad score abc\nerror: no student dedi\nremoved cici\n(no students)\nerror: unknown command dance\nstudents 0\n'),
   ('add ana 80\nadd zed 80\nadd bob 95\nadd bob 64\ntop 2\nreport\n',
    'top: ana, zed\nana avg 80.0 best 80 n 1\nzed avg 80.0 best 80 n 1\nbob avg 79.5 best 95 n 2\nstudents 3\n'),
   ('add x 1\nadd x 2\nadd x 2\ntop 0\ntop 5\nreport\nadd\n',
    'error: bad number 0\ntop: x\nx avg 1.7 best 2 n 3\nerror: usage: add <name> <score>\nstudents 1\n'),
  ],
  explain=('''
   **Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

   **Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
   ''', '''
   **Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

   **Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
   ''')), 'advanced': dict(
  module=ledger,
  title=('Mini project: a ledger with undo', 'Proyek mini: buku kas dengan undo'),
  task=('Ledger with undo', 'Buku kas dengan undo'),
  intro=('''
   A complete program that uses what the Advanced chapters teach: functions as values, references and copies, and keeping data correct when something goes wrong. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.
   ''', '''
   Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.
   '''),
  statement=('''
   Keep the accounts of a small shop and answer commands, one per line (empty lines are ignored). Every account is a list of signed changes; its balance is their sum.

   **Commands.**

   - `open <name> <amount>` opens an account whose first change is `+amount`.
   - `deposit <name> <amount>` adds `+amount`; `withdraw <name> <amount>` adds `-amount`.
   - `transfer <from> <to> <amount>` adds `-amount` to the first account and `+amount` to the second.
   - `undo` takes back the last command that changed something and prints `undone <that command>`, its words joined by single spaces. Several `undo` in a row go further back.
   - `history <name>` prints `<name>: ` and the changes with their sign, joined by `, `, for example `sari: +100, -30, +20`.
   - `report` prints `<name> <balance>` for every account, highest balance first and equal balances in alphabetical order, then `total <sum of all balances>`. With no accounts it prints `(no accounts)`.

   The changing commands (open, deposit, withdraw, transfer) print nothing. After the last command print `accounts <how many>`.

   **Errors** print one line, change nothing, and cannot be undone. Check in this order:

   1. `error: unknown command <word>`,
   2. `error: usage: <command and its words>` when the number of words is wrong, for example `usage: transfer <from> <to> <amount>` or `usage: undo`,
   3. `error: bad amount <x>` when the amount is not a whole number from 1 to 999999 written with digits only,
   4. `error: account exists <name>` (open), `error: no account <name>` (every other command, the first name first),
   5. `error: same account` when a transfer names one account twice,
   6. `error: insufficient funds <name>` when a withdraw or transfer would make a balance negative,
   7. `error: nothing to undo`.

   Build `undo` from snapshots: before a command changes anything, keep a copy of all accounts together with the command, and `undo` puts the last copy back. The copy must be deep (copy the lists, not only the map), or later changes will leak into it. Use your language's functional tools (map, filter, sum, sort with a key) for `history` and `report`.
   ''', '''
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
   '''),
  tests=[
   ('open sari 100\nopen budi 50\ndeposit budi 70\nwithdraw sari 30\ntransfer budi sari 20\nhistory sari\nhistory budi\nreport\n',
    'sari: +100, -30, +20\nbudi: +50, +70, -20\nbudi 100\nsari 90\ntotal 190\naccounts 2\n'),
   ('open ana 10\nwithdraw ana 11\ntransfer ana ana 5\ntransfer ana zed 5\ndeposit zed 1\nopen ana 5\ndeposit ana -3\ndeposit ana 0\nwithdraw  ana  4\nhistory ana\nfly away\n',
    'error: insufficient funds ana\nerror: same account\nerror: no account zed\nerror: no account zed\nerror: account exists ana\nerror: bad amount -3\nerror: bad amount 0\nana: +10, -4\nerror: unknown command fly\naccounts 1\n'),
   ('undo\nopen x 5\nopen y 5\ndeposit x 10\nundo\nundo\nreport\nhistory y\nundo\nreport\nundo\n',
    'error: nothing to undo\nundone deposit x 10\nundone open y 5\nx 5\ntotal 5\nerror: no account y\nundone open x 5\n(no accounts)\nerror: nothing to undo\naccounts 0\n'),
   ('open a 7\nopen b 9\nopen c 7\ntransfer b c 2\nreport\nundo extra\nreport now\nhistory\ntransfer a b\nundo\nreport\n',
    'c 9\na 7\nb 7\ntotal 23\nerror: usage: undo\nerror: usage: report\nerror: usage: history <name>\nerror: usage: transfer <from> <to> <amount>\nundone transfer b c 2\nb 9\na 7\nc 7\ntotal 23\naccounts 3\n'),
  ],
  explain=('''
   **Theory.** `undo` works because every change is preceded by a snapshot of the whole ledger, and a snapshot is only safe when it shares nothing with the live data. A map holds references to its lists: copying only the map gives a new map that points at the same lists, so the next deposit would change the "old" copy too, and `undo` would bring back a state that already contains the change. A deep copy copies every list as well. (In C the arrays live inside the struct, so copying the struct is already deep; in PHP arrays are copied when assigned; in Rust `clone` copies everything it owns.) The second idea is to check everything before changing anything: a transfer that fails half way would leave money missing, so every check runs first and the two changes happen together at the end.

   **Practice.** Keep the order of the checks exactly as listed; the tests depend on it, and it is the order a reader expects (is this a command, is it complete, is the amount sensible, do the accounts exist, does the money cover it). Take the snapshot before the first change but push it only after the command succeeded, so a failed command can never be undone. A balance is `sum` over the changes, `history` is a `map` from each change to its signed text joined with `, `, and the ranking is one sort with two keys: the negative balance, then the name.
   ''', '''
   **Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

   **Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
   ''')),
}

for level, p in PROJECTS.items():
    for lang, (starter, solution) in p['module'].S.items():
        os.makedirs(f'content/{lang}/mini', exist_ok=True)
        for i, loc in enumerate(('en', 'id')):
            st = d(starter).replace('@TODO@', f'{COMMENT[lang]} {TODO[loc]}')
            if lang == 'python':
                compile(st, 'starter', 'exec')
            out = ['---', f"title: {p['title'][i]}", '---', '', d(p['intro'][i]), '', '<!-- task -->', f"## {p['task'][i]}", '', d(p['statement'][i]), '',
                   f'```{FENCE[lang]} starter', st, '```', '', f'```{FENCE[lang]} solution', d(solution), '```', '', '```tests']
            for k, (tin, tout) in enumerate(p['tests']):
                if k:
                    out.append('---')
                out += ['in:', tin.rstrip('\n'), 'out:', tout.rstrip('\n')]
            out += ['```', '', '<!-- explain -->', d(p['explain'][i]), '<!-- /task -->', '']
            text = '\n'.join(out)
            assert '—' not in text, (lang, level)
            open(f'content/{lang}/mini/{level}.{loc}.md', 'w').write(text)
print('wrote', sum(len(p['module'].S) for p in PROJECTS.values()) * 2, 'files')
