from gen import *
L = 'python'

exam(L, 'functional', [
  Q(('What does `map(f, items)` return in Python 3?', 'Apa yang dikembalikan `map(f, items)` di Python 3?'),
    [('A list', 'List'), ('A lazy iterator', 'Iterator malas'), ('A tuple', 'Tuple')], 1,
    ('`map` and `filter` compute values on demand; wrap them in `list(...)` to see them all.', '`map` dan `filter` menghitung nilai sesuai permintaan; bungkus dengan `list(...)` untuk melihat semuanya.')),
  Q(('What happens when you loop over the same generator twice?', 'Apa yang terjadi saat melakukan loop dua kali atas generator yang sama?'),
    [('The second loop sees the values again', 'Loop kedua melihat nilainya lagi'), ('The second loop sees nothing', 'Loop kedua tidak melihat apa pun'), ('An error', 'Error')], 1,
    ('A generator is used up after one pass; call the generator function again for a fresh one.', 'Generator habis setelah satu kali jalan; panggil lagi fungsi generatornya untuk mendapat yang baru.')),
  Q(('What does a closure remember?', 'Apa yang diingat sebuah closure?'),
    [('Nothing', 'Tidak ada'), ('The variables of the function call that created it', 'Variabel dari panggilan fungsi yang membuatnya'), ('Every global variable at the time', 'Semua variabel global saat itu')], 1,
    ('An inner function keeps access to the enclosing call’s variables even after that call returns.', 'Fungsi di dalam tetap bisa mengakses variabel panggilan yang membungkusnya, bahkan setelah panggilan itu selesai.')),
  Q(('`@timer` above `def work():` is shorthand for…', '`@timer` di atas `def work():` adalah singkatan dari…'),
    [('`work = timer(work)`', '`work = timer(work)`'), ('`timer = work(timer)`', '`timer = work(timer)`'), ('`work.timer = True`', '`work.timer = True`')], 0,
    ('A decorator receives the function and its return value replaces it.', 'Decorator menerima fungsinya dan nilai kembaliannya menggantikan fungsi itu.')),
], [
  T(('Sort people', 'Mengurutkan orang'),
    ('''
    Each input line holds a name and an age (`name age`). Print the people sorted by age from oldest to youngest, and by name A to Z when ages are equal, as `name (age)`. Then print the names of everyone under 18, separated by commas and spaces, using `filter` and `map` (print `-` if there are none).
    ''', '''
    Setiap baris input berisi nama dan umur (`nama umur`). Cetak orang-orangnya diurutkan menurut umur dari tertua ke termuda, dan menurut nama A sampai Z jika umurnya sama, sebagai `nama (umur)`. Lalu cetak nama semua yang berumur di bawah 18, dipisah koma dan spasi, memakai `filter` dan `map` (cetak `-` jika tidak ada).
    '''),
    '''
    import sys

    people = [(name, int(age)) for name, age in (line.split() for line in sys.stdin if line.strip())]
    @TODO@
    ''',
    '''
    import sys

    people = [(name, int(age)) for name, age in (line.split() for line in sys.stdin if line.strip())]
    for name, age in sorted(people, key=lambda p: (-p[1], p[0])):
        print(f"{name} ({age})")
    young = list(map(lambda p: p[0], filter(lambda p: p[1] < 18, people)))
    print(", ".join(young) if young else "-")
    ''',
    [('Rina 17\nAndi 30\nBudi 30\nCici 9\n', 'Andi (30)\nBudi (30)\nRina (17)\nCici (9)\nRina, Cici\n'), ('Sam 40\n', 'Sam (40)\n-\n'), ('b 1\na 1\n', 'a (1)\nb (1)\nb, a\n')],
    ('''
    **Theory.** A `key` function turns each item into the value to compare; a tuple key `(-age, name)` sorts by age descending, then name ascending. `filter` keeps items that pass a test and `map` transforms each one; both are lazy until `list` or `join` consumes them.

    **Practice.** The under-18 list keeps the **input** order, because it filters `people`, not the sorted list. A list comprehension (`[n for n, a in people if a < 18]`) is the more common Python style; `map`/`filter` with `lambda` is shown here because the task asks for it.
    ''', '''
    **Teori.** Fungsi `key` mengubah setiap item menjadi nilai yang dibandingkan; kunci tuple `(-umur, nama)` mengurutkan umur menurun, lalu nama menaik. `filter` menyimpan item yang lolos uji dan `map` mengubah masing-masing; keduanya malas sampai `list` atau `join` memakainya.

    **Praktik.** Daftar di bawah 18 tahun mengikuti urutan **input**, karena yang difilter adalah `people`, bukan list yang sudah diurutkan. List comprehension (`[n for n, a in people if a < 18]`) adalah gaya Python yang lebih umum; `map`/`filter` dengan `lambda` dipakai di sini karena soal memintanya.
    ''')),
  T(('Fibonacci generator', 'Generator Fibonacci'),
    ('''
    Write a generator `fib()` that yields the Fibonacci numbers 0, 1, 1, 2, 3, 5, … forever. Read `n` and print the first `n` numbers on one line (use `itertools.islice`), then the sum of the even ones among them.
    ''', '''
    Tulis generator `fib()` yang menghasilkan bilangan Fibonacci 0, 1, 1, 2, 3, 5, … tanpa akhir. Baca `n` lalu cetak `n` bilangan pertama dalam satu baris (pakai `itertools.islice`), lalu jumlah bilangan genap di antaranya.
    '''),
    '''
    from itertools import islice


    def fib():
        @TODO@
        yield 0


    n = int(input())
    first = list(islice(fib(), n))
    print(" ".join(map(str, first)))
    print(sum(x for x in first if x % 2 == 0))
    ''',
    '''
    from itertools import islice


    def fib():
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b


    n = int(input())
    first = list(islice(fib(), n))
    print(" ".join(map(str, first)))
    print(sum(x for x in first if x % 2 == 0))
    ''',
    [('7\n', '0 1 1 2 3 5 8\n10\n'), ('1\n', '0\n0\n'), ('12\n', '0 1 1 2 3 5 8 13 21 34 55 89\n44\n'), ('0\n', '\n0\n')],
    ('''
    **Theory.** `yield` pauses the function and hands out one value; the next request resumes right after it. An infinite generator is safe because nothing is computed until asked, and `islice` asks for exactly `n` values.

    **Practice.** The tuple assignment `a, b = b, a + b` updates both numbers at once; writing `a = b` then `b = a + b` uses the new `a` and gives the wrong sequence. Turning the slice into a list lets you use it twice (print and sum).
    ''', '''
    **Teori.** `yield` menjeda fungsi dan memberikan satu nilai; permintaan berikutnya melanjutkan tepat setelahnya. Generator tak terbatas aman karena tidak ada yang dihitung sampai diminta, dan `islice` meminta tepat `n` nilai.

    **Praktik.** Penugasan tuple `a, b = b, a + b` memperbarui kedua angka sekaligus; menulis `a = b` lalu `b = a + b` memakai `a` yang baru dan memberi deret yang salah. Mengubah potongannya menjadi list membuatnya bisa dipakai dua kali (dicetak dan dijumlahkan).
    ''')),
])

exam(L, 'memory', [
  Q(('After `b = a` with `a` a list, what does `b.append(1)` change?', 'Setelah `b = a` dengan `a` sebuah list, apa yang diubah `b.append(1)`?'),
    [('Only `b`', 'Hanya `b`'), ('The one list both names refer to', 'Satu list yang dirujuk kedua nama'), ('Nothing', 'Tidak ada')], 1,
    ('Assignment never copies; both names are aliases for one list.', 'Penugasan tidak pernah menyalin; kedua nama adalah alias untuk satu list.')),
  Q(('What does `copy.copy` (a shallow copy) of a list of lists share with the original?', 'Apa yang dipakai bersama antara `copy.copy` (salinan dangkal) dari list berisi list dengan aslinya?'),
    [('Nothing', 'Tidak ada'), ('The inner lists', 'List-list di dalamnya'), ('Only the first item', 'Hanya item pertama')], 1,
    ('Only the outer list is new. Use `copy.deepcopy` for full independence.', 'Hanya list luarnya yang baru. Pakai `copy.deepcopy` agar benar-benar mandiri.')),
  Q(('Why is `def add(item, items=[])` a bug?', 'Mengapa `def add(item, items=[])` adalah bug?'),
    [('The default list is created once and shared by every call', 'List bawaan dibuat sekali dan dipakai bersama oleh setiap panggilan'), ('Defaults cannot be lists', 'Nilai bawaan tidak boleh list'), ('It is not a bug', 'Bukan bug')], 0,
    ('Defaults are evaluated when `def` runs. Use `None` and create the list inside the function.', 'Nilai bawaan dievaluasi saat `def` dijalankan. Pakai `None` dan buat list-nya di dalam fungsi.')),
  Q(('When is an object freed in CPython?', 'Kapan sebuah objek dibebaskan di CPython?'),
    [('When `del` is called on any name', 'Saat `del` dipanggil pada nama mana pun'), ('When no references to it remain (or a cycle is collected)', 'Saat tidak ada lagi referensi kepadanya (atau siklusnya dikumpulkan)'), ('Only when the program ends', 'Hanya saat program selesai')], 1,
    ('Reference counting frees objects at once when the count reaches zero; the cycle collector handles groups that refer to each other.', 'Penghitungan referensi langsung membebaskan objek ketika hitungannya mencapai nol; pengumpul siklus menangani kelompok yang saling merujuk.')),
], [
  T(('Fix the shared default', 'Perbaiki nilai bawaan yang dipakai bersama'),
    ('''
    The starter's `add_tag` uses a mutable default argument, so tags leak from one call into the next. Fix the function (keep its name and parameters) so each call without `tags` starts with a fresh list. Each input line holds tags separated by spaces; the program prints the list built for each line.
    ''', '''
    `add_tag` pada kode awal memakai argumen bawaan yang mutable, sehingga tag bocor dari satu panggilan ke panggilan berikutnya. Perbaiki fungsinya (pertahankan nama dan parameternya) agar setiap panggilan tanpa `tags` dimulai dengan list baru. Setiap baris input berisi tag dipisah spasi; program mencetak list yang dibuat untuk setiap baris.
    '''),
    '''
    import sys


    def add_tags(new, tags=[]):
        @TODO@
        for t in new:
            tags.append(t)
        return tags


    for line in sys.stdin:
        print(add_tags(line.split()))
    ''',
    '''
    import sys


    def add_tags(new, tags=None):
        if tags is None:
            tags = []
        for t in new:
            tags.append(t)
        return tags


    for line in sys.stdin:
        print(add_tags(line.split()))
    ''',
    [('a b\nc\n', "['a', 'b']\n['c']\n"), ('x\ny\nz\n', "['x']\n['y']\n['z']\n"), ('one two three\n', "['one', 'two', 'three']\n")],
    ('''
    **Theory.** A default value is evaluated once, when `def` runs, and stored with the function. A mutable default (a list) is therefore one shared object that every call keeps appending to.

    **Practice.** The standard fix is `tags=None` plus `if tags is None: tags = []` inside the function, which creates a new list on each call. Compare with `is None`, not `== None` or `not tags`: an empty list passed on purpose should still be used.
    ''', '''
    **Teori.** Nilai bawaan dievaluasi sekali, ketika `def` dijalankan, lalu disimpan bersama fungsinya. Karena itu nilai bawaan yang mutable (list) adalah satu objek bersama yang terus ditambahi oleh setiap panggilan.

    **Praktik.** Perbaikan standarnya adalah `tags=None` ditambah `if tags is None: tags = []` di dalam fungsi, yang membuat list baru di setiap panggilan. Bandingkan dengan `is None`, bukan `== None` atau `not tags`: list kosong yang sengaja dioper tetap harus dipakai.
    ''')),
  T(('Independent copies', 'Salinan yang mandiri'),
    ('''
    The first line holds `rows cols`. Build a grid of zeros with that size, make a **deep** copy and a **shallow** copy of it, then set `deep[0][0] = 1`, `shallow[0][0] = 2` and append a new row of 9s to `shallow`. Print the original grid, the deep copy and the shallow copy, one per line, using `print`.
    ''', '''
    Baris pertama berisi `baris kolom`. Buat grid berisi nol dengan ukuran itu, buat salinan **dalam** dan salinan **dangkal**, lalu set `deep[0][0] = 1`, `shallow[0][0] = 2`, dan tambahkan baris baru berisi angka 9 ke `shallow`. Cetak grid asli, salinan dalam, dan salinan dangkal, masing-masing satu baris, memakai `print`.
    '''),
    '''
    import copy

    rows, cols = map(int, input().split())
    @TODO@
    ''',
    '''
    import copy

    rows, cols = map(int, input().split())
    grid = [[0] * cols for _ in range(rows)]
    deep = copy.deepcopy(grid)
    shallow = copy.copy(grid)
    deep[0][0] = 1
    shallow[0][0] = 2
    shallow.append([9] * cols)
    print(grid)
    print(deep)
    print(shallow)
    ''',
    [('2 2\n', '[[2, 0], [0, 0]]\n[[1, 0], [0, 0]]\n[[2, 0], [0, 0], [9, 9]]\n'), ('1 3\n', '[[2, 0, 0]]\n[[1, 0, 0]]\n[[2, 0, 0], [9, 9, 9]]\n'), ('3 1\n', '[[2], [0], [0]]\n[[1], [0], [0]]\n[[2], [0], [0], [9]]\n')],
    ('''
    **Theory.** A shallow copy creates a new outer list whose items are the **same** inner lists, so `shallow[0][0] = 2` also changes `grid`. Appending to `shallow` changes only the new outer list. A deep copy duplicates every level, so `deep` is fully independent.

    **Practice.** Build the grid with a comprehension (`[[0] * cols for _ in range(rows)]`). `[[0] * cols] * rows` would put the **same** row object in every position, and a change to one row would appear in all of them.
    ''', '''
    **Teori.** Salinan dangkal membuat list luar baru yang item-itemnya adalah list dalam yang **sama**, sehingga `shallow[0][0] = 2` juga mengubah `grid`. Menambah baris ke `shallow` hanya mengubah list luar yang baru. Salinan dalam menduplikasi setiap tingkat, sehingga `deep` benar-benar mandiri.

    **Praktik.** Bangun grid dengan comprehension (`[[0] * cols for _ in range(rows)]`). `[[0] * cols] * rows` akan menaruh objek baris yang **sama** di setiap posisi, dan perubahan pada satu baris akan muncul di semuanya.
    ''')),
])

exam(L, 'concurrency', [
  Q(('Which kind of work does `asyncio` speed up?', 'Jenis pekerjaan apa yang dipercepat `asyncio`?'),
    [('CPU-bound number crunching', 'Pengolahan angka yang CPU-bound'), ('I/O-bound waiting, such as network requests', 'Penantian I/O-bound, seperti permintaan jaringan'), ('Both equally', 'Keduanya sama')], 1,
    ('Tasks take turns on one thread; overlapping waits saves time, but heavy computation still runs one at a time.', 'Task bergiliran dalam satu thread; menumpuk waktu tunggu menghemat waktu, tetapi komputasi berat tetap berjalan satu per satu.')),
  Q(('In what order does `asyncio.gather(a(), b())` return results?', 'Dalam urutan apa `asyncio.gather(a(), b())` mengembalikan hasil?'),
    [('The order they finish', 'Urutan selesainya'), ('The order they were passed', 'Urutan saat dioper'), ('Random', 'Acak')], 1,
    ('Results line up with the arguments, whatever order the tasks finish in.', 'Hasilnya sesuai urutan argumen, apa pun urutan selesainya task.')),
  Q(('Why is `time.sleep(1)` inside an `async def` a problem?', 'Mengapa `time.sleep(1)` di dalam `async def` bermasalah?'),
    [('It blocks the whole event loop', 'Ia memblokir seluruh event loop'), ('It raises an error', 'Ia memunculkan error'), ('It only sleeps 0.5 s', 'Ia hanya tidur 0.5 detik')], 0,
    ('Tasks switch only at `await`. Use `await asyncio.sleep(1)`.', 'Task hanya berganti di `await`. Pakai `await asyncio.sleep(1)`.')),
  Q(('For CPU-heavy pure-Python work on a standard CPython build, what helps most?', 'Untuk pekerjaan Python murni yang berat di CPU pada build CPython standar, apa yang paling membantu?'),
    [('Threads', 'Thread'), ('Processes (`ProcessPoolExecutor`)', 'Proses (`ProcessPoolExecutor`)'), ('More `await`', 'Lebih banyak `await`')], 1,
    ('The GIL lets one thread run Python at a time; separate processes each have their own interpreter.', 'GIL hanya mengizinkan satu thread menjalankan Python pada satu waktu; proses terpisah masing-masing punya interpreternya sendiri.')),
], [
  T(('Finish order', 'Urutan selesai'),
    ('''
    Each input line holds a task name and a delay in milliseconds (all delays differ by at least 30 ms). Run all tasks **concurrently** with `asyncio`: each waits its delay with `asyncio.sleep` and then prints `done <name>`. After all finish, print the names in input order on one line, as returned by `asyncio.gather`.
    ''', '''
    Setiap baris input berisi nama task dan jeda dalam milidetik (semua jeda berbeda minimal 30 ms). Jalankan semua task **bersamaan** dengan `asyncio`: masing-masing menunggu jedanya dengan `asyncio.sleep` lalu mencetak `done <nama>`. Setelah semua selesai, cetak nama-namanya sesuai urutan input dalam satu baris, seperti yang dikembalikan `asyncio.gather`.
    '''),
    '''
    import asyncio
    import sys

    jobs = [(name, int(ms)) for name, ms in (line.split() for line in sys.stdin if line.strip())]


    async def task(name: str, ms: int) -> str:
        @TODO@
        return name


    async def main():
        results = await asyncio.gather(*(task(n, ms) for n, ms in jobs))
        print(" ".join(results))


    asyncio.run(main())
    ''',
    '''
    import asyncio
    import sys

    jobs = [(name, int(ms)) for name, ms in (line.split() for line in sys.stdin if line.strip())]


    async def task(name: str, ms: int) -> str:
        await asyncio.sleep(ms / 1000)
        print("done", name)
        return name


    async def main():
        results = await asyncio.gather(*(task(n, ms) for n, ms in jobs))
        print(" ".join(results))


    asyncio.run(main())
    ''',
    [('slow 120\nfast 30\nmid 70\n', 'done fast\ndone mid\ndone slow\nslow fast mid\n'), ('a 40\nb 80\n', 'done a\ndone b\na b\n'), ('only 10\n', 'done only\nonly\n')],
    ('''
    **Theory.** `asyncio.gather` starts all coroutines at once; while one waits in `asyncio.sleep`, the event loop runs the others, so "done" lines appear in order of delay. `gather` still returns the results in the order you passed the coroutines.

    **Practice.** The sleep must be awaited (`await asyncio.sleep(...)`); calling `time.sleep` would block the loop and make the tasks finish in input order. Convert milliseconds to seconds with `/ 1000`.
    ''', '''
    **Teori.** `asyncio.gather` memulai semua coroutine sekaligus; selagi satu menunggu di `asyncio.sleep`, event loop menjalankan yang lain, sehingga baris "done" muncul sesuai urutan jeda. `gather` tetap mengembalikan hasilnya sesuai urutan coroutine yang kamu oper.

    **Praktik.** Sleep-nya harus di-await (`await asyncio.sleep(...)`); memanggil `time.sleep` akan memblokir loop dan membuat task selesai sesuai urutan input. Ubah milidetik ke detik dengan `/ 1000`.
    ''')),
  T(('Workers and a queue', 'Pekerja dan antrean'),
    ('''
    The input holds whole numbers, one per line. Put them all in an `asyncio.Queue`, start 3 worker tasks that take numbers from the queue and add their **squares** to a shared total, wait with `queue.join()` until every number is processed, then print the total and how many numbers each worker handled, sorted from most to fewest (for example `4 3 3`).

    Each worker must `await asyncio.sleep(0)` after each number so that the others get a turn.
    ''', '''
    Inputnya berisi bilangan bulat, satu per baris. Masukkan semuanya ke `asyncio.Queue`, jalankan 3 task pekerja yang mengambil angka dari antrean dan menambahkan **kuadratnya** ke total bersama, tunggu dengan `queue.join()` sampai setiap angka diproses, lalu cetak totalnya dan berapa angka yang ditangani setiap pekerja, diurutkan dari terbanyak ke tersedikit (misalnya `4 3 3`).

    Setiap pekerja harus `await asyncio.sleep(0)` setelah setiap angka agar pekerja lain mendapat giliran.
    '''),
    '''
    import asyncio
    import sys

    numbers = [int(line) for line in sys.stdin if line.strip()]


    async def main():
        queue: asyncio.Queue[int] = asyncio.Queue()
        total = 0
        handled = [0, 0, 0]
        @TODO@
        print(total)
        print(" ".join(map(str, sorted(handled, reverse=True))))


    asyncio.run(main())
    ''',
    '''
    import asyncio
    import sys

    numbers = [int(line) for line in sys.stdin if line.strip()]


    async def main():
        queue: asyncio.Queue[int] = asyncio.Queue()
        total = 0
        handled = [0, 0, 0]

        async def worker(i: int):
            nonlocal total
            while True:
                n = await queue.get()
                total += n * n
                handled[i] += 1
                queue.task_done()
                await asyncio.sleep(0)

        for n in numbers:
            queue.put_nowait(n)
        workers = [asyncio.create_task(worker(i)) for i in range(3)]
        await queue.join()
        for w in workers:
            w.cancel()
        print(total)
        print(" ".join(map(str, sorted(handled, reverse=True))))


    asyncio.run(main())
    ''',
    [('1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n', '385\n4 3 3\n'), ('3\n4\n', '25\n1 1 0\n'), ('-2\n2\n-2\n', '12\n1 1 1\n')],
    ('''
    **Theory.** A queue hands work to whichever worker is free. `task_done()` marks one item finished, and `queue.join()` waits until every item put in has been marked. Workers loop forever, so cancel them afterwards. Only one task runs at a time in asyncio, so updating `total` between awaits is safe without a lock.

    **Practice.** `await asyncio.sleep(0)` yields to the loop so the three workers take turns and share the numbers; without it the first worker would take them all. `nonlocal total` lets the inner function update the variable of `main`.
    ''', '''
    **Teori.** Antrean memberikan pekerjaan ke pekerja mana pun yang sedang bebas. `task_done()` menandai satu item selesai, dan `queue.join()` menunggu sampai setiap item yang dimasukkan sudah ditandai. Pekerja berulang tanpa akhir, jadi batalkan setelahnya. Di asyncio hanya satu task yang berjalan pada satu waktu, jadi memperbarui `total` di antara await aman tanpa lock.

    **Praktik.** `await asyncio.sleep(0)` menyerahkan giliran ke loop sehingga ketiga pekerja bergantian dan berbagi angka; tanpanya pekerja pertama akan mengambil semuanya. `nonlocal total` membuat fungsi di dalam bisa memperbarui variabel milik `main`.
    ''')),
])

exam(L, 'testing', [
  Q(('A test fails. What do you know for sure?', 'Sebuah tes gagal. Apa yang pasti kamu ketahui?'),
    [('The code is wrong', 'Kodenya salah'), ('The code and the test disagree', 'Kode dan tesnya tidak sepakat'), ('The test is wrong', 'Tesnya salah')], 1,
    ('Either side can be wrong; read the expected and actual values and decide.', 'Kedua sisi bisa salah; baca nilai yang diharapkan dan yang sebenarnya lalu putuskan.')),
  Q(('Why should `assert` not validate user input in real programs?', 'Mengapa `assert` tidak boleh dipakai memvalidasi input pengguna di program sungguhan?'),
    [('It is slow', 'Lambat'), ('Python skips asserts when run with `-O`', 'Python melewati assert saat dijalankan dengan `-O`'), ('It cannot compare strings', 'Tidak bisa membandingkan string')], 1,
    ('Raise `ValueError` for bad input; keep `assert` for checks during development and in tests.', 'Munculkan `ValueError` untuk input yang salah; simpan `assert` untuk pemeriksaan saat pengembangan dan di tes.')),
  Q(('What does `pytest.mark.parametrize` do?', 'Apa yang dilakukan `pytest.mark.parametrize`?'),
    [('Runs one test function with many input sets', 'Menjalankan satu fungsi tes dengan banyak set input'), ('Makes tests run in parallel', 'Membuat tes berjalan paralel'), ('Skips a test', 'Melewati tes')], 0,
    ('Each parameter set becomes its own test case with its own pass or fail.', 'Setiap set parameter menjadi kasus tes tersendiri dengan hasil lolos atau gagalnya sendiri.')),
  Q(('What should you mock in a unit test?', 'Apa yang sebaiknya di-mock dalam unit test?'),
    [('Everything the function calls', 'Semua yang dipanggil fungsi'), ('Things outside your control: network, clock, randomness', 'Hal di luar kendalimu: jaringan, jam, keacakan'), ('Nothing ever', 'Tidak pernah apa pun')], 1,
    ('Mock the boundaries so results are repeatable, but keep your own logic real.', 'Mock batas-batasnya agar hasilnya bisa diulang, tetapi biarkan logika milikmu tetap asli.')),
], [
  T(('Make the tests pass', 'Buat tesnya lolos'),
    ('''
    The starter has a function `slugify(title)` with a bug, plus tests written with `assert`. A slug is the title in lower case, with every run of characters that are not letters or digits replaced by one `-`, and no `-` at the start or end. Fix the function so all tests pass; the program then prints `all tests pass` and the slug of the input line.
    ''', '''
    Kode awal berisi fungsi `slugify(title)` yang punya bug, ditambah tes yang ditulis dengan `assert`. Slug adalah judul dalam huruf kecil, dengan setiap rangkaian karakter yang bukan huruf atau angka diganti satu `-`, dan tanpa `-` di awal atau akhir. Perbaiki fungsinya agar semua tes lolos; program lalu mencetak `all tests pass` dan slug dari baris input.
    '''),
    '''
    import re


    def slugify(title):
        @TODO@
        return title.lower().replace(" ", "-")


    assert slugify("Hello World") == "hello-world"
    assert slugify("  Python 3.14: what's new?  ") == "python-3-14-what-s-new"
    assert slugify("a--b") == "a-b"
    assert slugify("!!!") == ""
    print("all tests pass")
    print(slugify(input()))
    ''',
    '''
    import re


    def slugify(title):
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower())
        return slug.strip("-")


    assert slugify("Hello World") == "hello-world"
    assert slugify("  Python 3.14: what's new?  ") == "python-3-14-what-s-new"
    assert slugify("a--b") == "a-b"
    assert slugify("!!!") == ""
    print("all tests pass")
    print(slugify(input()))
    ''',
    [('Learn Rust in 2026!\n', 'all tests pass\nlearn-rust-in-2026\n'), ('?! ?!\n', 'all tests pass\n\n'), ('Café au lait\n', 'all tests pass\ncaf-au-lait\n')],
    ('''
    **Theory.** Tests written as `assert` lines describe the expected behaviour precisely; each failing assert points at a case the code does not handle yet. The edge cases (leading spaces, punctuation, repeated separators, nothing left) are where the original one-line version breaks.

    **Practice.** The regular expression `[^a-z0-9]+` matches one or more characters that are not lower-case letters or digits, and `re.sub` replaces each run with a single `-`; `strip("-")` removes dashes at both ends. Note that `é` is not in `a-z`, so it becomes a separator; supporting accents would be a new requirement with new tests.
    ''', '''
    **Teori.** Tes yang ditulis sebagai baris `assert` menjelaskan perilaku yang diharapkan dengan tepat; setiap assert yang gagal menunjuk kasus yang belum ditangani kode. Kasus tepian (spasi di awal, tanda baca, pemisah berulang, tidak ada yang tersisa) adalah tempat versi satu baris aslinya gagal.

    **Praktik.** Regular expression `[^a-z0-9]+` mencocokkan satu atau lebih karakter yang bukan huruf kecil atau angka, dan `re.sub` mengganti setiap rangkaian dengan satu `-`; `strip("-")` membuang tanda strip di kedua ujung. Perhatikan bahwa `é` tidak termasuk `a-z`, jadi ia menjadi pemisah; mendukung huruf beraksen adalah kebutuhan baru dengan tes baru.
    ''')),
  T(('Test with a fake clock', 'Menguji dengan jam palsu'),
    ('''
    `greeting(now)` must return `Good morning` from 05:00 to 11:59, `Good afternoon` from 12:00 to 17:59 and `Good evening` otherwise. It takes the current time as a parameter (a `datetime.time`), so it can be tested without the real clock. Implement it. The program reads times as `HH:MM`, one per line, and prints the greeting for each.
    ''', '''
    `greeting(now)` harus mengembalikan `Good morning` dari 05:00 sampai 11:59, `Good afternoon` dari 12:00 sampai 17:59, dan `Good evening` selain itu. Fungsi ini menerima waktu sekarang sebagai parameter (`datetime.time`), sehingga bisa diuji tanpa jam sungguhan. Implementasikan. Program membaca waktu sebagai `HH:MM`, satu per baris, lalu mencetak salam untuk masing-masing.
    '''),
    '''
    import sys
    from datetime import time


    def greeting(now: time) -> str:
        @TODO@
        return ""


    for line in sys.stdin:
        print(greeting(time.fromisoformat(line.strip())))
    ''',
    '''
    import sys
    from datetime import time


    def greeting(now: time) -> str:
        if time(5, 0) <= now < time(12, 0):
            return "Good morning"
        if time(12, 0) <= now < time(18, 0):
            return "Good afternoon"
        return "Good evening"


    for line in sys.stdin:
        print(greeting(time.fromisoformat(line.strip())))
    ''',
    [('07:30\n', 'Good morning\n'), ('11:59\n12:00\n17:59\n18:00\n', 'Good morning\nGood afternoon\nGood afternoon\nGood evening\n'), ('04:59\n05:00\n00:00\n', 'Good evening\nGood morning\nGood evening\n')],
    ('''
    **Theory.** A function that reads the clock itself gives a different answer every time it runs, so it cannot be tested reliably. Passing the time in as a parameter (dependency injection) makes the result depend only on the input, which tests can control.

    **Practice.** Write the ranges as half-open intervals (`start <= now < end`), so 11:59 and 12:00 fall on the correct sides with no gaps or overlaps. `datetime.time` objects compare in time order, which keeps the code readable.
    ''', '''
    **Teori.** Fungsi yang membaca jam sendiri memberi jawaban berbeda setiap kali dijalankan, sehingga tidak bisa diuji dengan andal. Mengoper waktu sebagai parameter (dependency injection) membuat hasilnya hanya bergantung pada input, yang bisa dikendalikan oleh tes.

    **Praktik.** Tulis rentangnya sebagai interval setengah terbuka (`awal <= now < akhir`), sehingga 11:59 dan 12:00 berada di sisi yang benar tanpa celah atau tumpang tindih. Objek `datetime.time` dibandingkan menurut urutan waktu, sehingga kodenya tetap mudah dibaca.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which is the Pythonic way to loop with an index?', 'Mana cara Pythonic untuk loop dengan indeks?'),
    [('`for i in range(len(items)):`', '`for i in range(len(items)):`'), ('`for i, item in enumerate(items):`', '`for i, item in enumerate(items):`'), ('`i = 0` and `while`', '`i = 0` dan `while`')], 1,
    ('`enumerate` gives the index and the item together.', '`enumerate` memberi indeks dan item sekaligus.')),
  Q(('What does `zip(a, b)` do when `a` is longer than `b`?', 'Apa yang dilakukan `zip(a, b)` ketika `a` lebih panjang dari `b`?'),
    [('Raises an error', 'Memunculkan error'), ('Stops at the shorter one', 'Berhenti di yang lebih pendek'), ('Fills with `None`', 'Mengisi dengan `None`')], 1,
    ('Pass `strict=True` when the lengths must match, or use `itertools.zip_longest` to fill.', 'Berikan `strict=True` jika panjangnya harus sama, atau pakai `itertools.zip_longest` untuk mengisi.')),
  Q(('What is a guard clause?', 'Apa itu guard clause?'),
    [('An early `return` or `raise` for a special case, so the main path is not nested', '`return` atau `raise` lebih awal untuk kasus khusus, agar jalur utama tidak bersarang'), ('A `try` around the whole function', '`try` di sekitar seluruh fungsi'), ('A private variable', 'Variabel privat')], 0,
    ('Handling special cases first keeps the main logic flat and readable.', 'Menangani kasus khusus lebih dulu membuat logika utama tetap rata dan mudah dibaca.')),
  Q(('What does `defaults | settings` do with two dicts?', 'Apa yang dilakukan `defaults | settings` pada dua dict?'),
    [('Keeps only common keys', 'Hanya menyimpan kunci yang sama'), ('Merges them; values from the right side win', 'Menggabungkannya; nilai dari sisi kanan menang'), ('Raises `TypeError`', 'Memunculkan `TypeError`')], 1,
    ('Dict union (Python 3.9+) builds a new dict.', 'Gabungan dict (Python 3.9+) membuat dict baru.')),
], [
  T(('Rewrite in Pythonic style', 'Tulis ulang dengan gaya Pythonic'),
    ('''
    The first line holds names, the second the matching scores (whole numbers), both separated by spaces. Print each name with its rank and score as `1. Ana 95`, from the highest score to the lowest (A to Z on ties). Then print `best: <name>` and `passed: <n>` (scores of 60 or more). Use `zip`, `enumerate`, `sorted` with a `key` and a generator expression; no index arithmetic.
    ''', '''
    Baris pertama berisi nama, baris kedua skor yang bersesuaian (bilangan bulat), keduanya dipisah spasi. Cetak setiap nama dengan peringkat dan skornya sebagai `1. Ana 95`, dari skor tertinggi ke terendah (A sampai Z jika seri). Lalu cetak `best: <nama>` dan `passed: <n>` (skor 60 ke atas). Pakai `zip`, `enumerate`, `sorted` dengan `key`, dan ekspresi generator; tanpa hitung-hitungan indeks.
    '''),
    '''
    names = input().split()
    scores = [int(x) for x in input().split()]
    @TODO@
    ''',
    '''
    names = input().split()
    scores = [int(x) for x in input().split()]
    ranked = sorted(zip(names, scores, strict=True), key=lambda p: (-p[1], p[0]))
    for rank, (name, score) in enumerate(ranked, start=1):
        print(f"{rank}. {name} {score}")
    print(f"best: {ranked[0][0]}")
    print(f"passed: {sum(1 for s in scores if s >= 60)}")
    ''',
    [('Ana Budi Cici\n95 58 95\n', '1. Ana 95\n2. Cici 95\n3. Budi 58\nbest: Ana\npassed: 2\n'), ('Solo\n60\n', '1. Solo 60\nbest: Solo\npassed: 1\n'), ('d c b a\n10 20 30 40\n', '1. a 40\n2. b 30\n3. c 20\n4. d 10\nbest: a\npassed: 0\n')],
    ('''
    **Theory.** `zip` pairs items from two sequences, `enumerate(..., start=1)` numbers them, and tuple unpacking in the `for` header names each part. `sum(1 for ...)` counts items that pass a test without building a list.

    **Practice.** `strict=True` turns a mismatched input into an error instead of silently dropping names. Sorting the pairs together keeps each score with its name; sorting the two lists separately would break the pairing.
    ''', '''
    **Teori.** `zip` memasangkan item dari dua urutan, `enumerate(..., start=1)` memberi nomor, dan unpacking tuple di kepala `for` menamai setiap bagian. `sum(1 for ...)` menghitung item yang lolos uji tanpa membuat list.

    **Praktik.** `strict=True` mengubah input yang tidak cocok menjadi error alih-alih diam-diam membuang nama. Mengurutkan pasangannya bersama menjaga setiap skor tetap dengan namanya; mengurutkan kedua list secara terpisah akan merusak pasangannya.
    ''')),
  T(('Group with a dict comprehension', 'Mengelompokkan dengan dict comprehension'),
    ('''
    Read words until the input ends (any number per line). Group them by their first letter (lower case) and print one line per letter in alphabetical order, as `letter: words`, with the words sorted and without duplicates, separated by commas and spaces. Use `defaultdict(set)` or a dict comprehension, and the walrus operator is welcome.
    ''', '''
    Baca kata sampai input habis (berapa pun per baris). Kelompokkan menurut huruf pertamanya (huruf kecil) lalu cetak satu baris per huruf sesuai urutan abjad, sebagai `huruf: kata-kata`, dengan kata diurutkan tanpa duplikat, dipisah koma dan spasi. Pakai `defaultdict(set)` atau dict comprehension; operator walrus boleh dipakai.
    '''),
    '''
    import sys
    from collections import defaultdict

    words = sys.stdin.read().lower().split()
    @TODO@
    ''',
    '''
    import sys
    from collections import defaultdict

    words = sys.stdin.read().lower().split()
    groups: defaultdict[str, set[str]] = defaultdict(set)
    for w in words:
        groups[w[0]].add(w)
    for letter in sorted(groups):
        print(f"{letter}: {', '.join(sorted(groups[letter]))}")
    ''',
    [('apple Avocado banana\ncherry apple\n', 'a: apple, avocado\nb: banana\nc: cherry\n'), ('zeta\n', 'z: zeta\n'), ('b a b a\n', 'a: a\nb: b\n')],
    ('''
    **Theory.** `defaultdict(set)` creates an empty set the first time a key is used, so grouping needs no `if key in d` check. Sets drop duplicates; sorting turns them into an ordered list for printing.

    **Practice.** Lower-case the text once, before splitting, so `Avocado` and `apple` land in the same group. Iterate over `sorted(groups)` to print letters in order; dictionaries keep insertion order, which is not alphabetical here.
    ''', '''
    **Teori.** `defaultdict(set)` membuat set kosong saat sebuah kunci pertama kali dipakai, sehingga pengelompokan tidak butuh pemeriksaan `if key in d`. Set membuang duplikat; mengurutkannya mengubahnya menjadi list berurutan untuk dicetak.

    **Praktik.** Ubah teks ke huruf kecil sekali saja, sebelum dipecah, agar `Avocado` dan `apple` masuk kelompok yang sama. Loop atas `sorted(groups)` untuk mencetak huruf secara berurutan; dictionary menyimpan urutan penambahan, yang di sini bukan urutan abjad.
    ''')),
])
