"""Writes the chapter exams of the Python data structures and algorithms track
(content/python/exams/21..27), English and Indonesian. Expected outputs are not typed in: every
solution is run in Pyodide (tools/content/run-python.mjs) and its output becomes the test.
Run from the repository root:  python3 tools/content/dsagen.py"""
import json, subprocess, textwrap

d = lambda s: textwrap.dedent(s).strip('\n')
TODO = {'en': '# your code here', 'id': '# tulis kodemu di sini'}

EXAMS = []


def exam(num, slug, title, quiz, tasks):
    EXAMS.append(dict(num=num, slug=slug, title=title, quiz=quiz, tasks=tasks))


def q(prompt, options, right, explain):
    return dict(prompt=prompt, options=options, right=right, explain=explain)


def task(title, statement, starter, solution, inputs, explain):
    return dict(title=title, statement=statement, starter=starter, solution=solution, inputs=inputs, explain=explain)


same = lambda *xs: [(x, x) for x in xs]

# ---------------------------------------------------------------- 21 complexity
exam(21, 'complexity', ('Exam: How fast is it? Big O', 'Ujian: Seberapa cepat? Notasi Big O'), [
    q(('A function has a loop over n items with another loop over the same n items inside it. What is its Big O?', 'Sebuah fungsi punya loop atas n item dengan loop lain atas n item yang sama di dalamnya. Berapa Big O-nya?'),
      same('O(n)', 'O(n²)', 'O(2n)'), 1,
      ('The inner loop runs n times for each of the n outer steps: n × n.', 'Loop dalam berjalan n kali untuk setiap n langkah loop luar: n × n.')),
    q(('Which operation is O(1) on average?', 'Operasi mana yang rata-rata O(1)?'),
      same('`x in a_list`', '`key in a_dict`', '`max(a_list)`'), 1,
      ('A dict finds a key through its hash; the other two look at every item.', 'Dict menemukan kunci lewat hash-nya; dua yang lain melihat setiap item.')),
    q(('An O(n) program takes 2 seconds for 1 million items. About how long for 3 million?', 'Program O(n) butuh 2 detik untuk 1 juta item. Kira-kira berapa lama untuk 3 juta?'),
      [('2 seconds', '2 detik'), ('6 seconds', '6 detik'), ('18 seconds', '18 detik')], 1,
      ('Linear time grows in proportion to n: three times the items, three times the time.', 'Waktu linear tumbuh sebanding dengan n: item tiga kali lipat, waktu tiga kali lipat.')),
    q(('Why turn a list into a set before checking many values against it?', 'Mengapa mengubah list menjadi set sebelum memeriksa banyak nilai terhadapnya?'),
      [('A set keeps the items in order', 'Set menjaga urutan item'), ('Building the set costs one pass, and then every check is O(1) instead of O(n)', 'Membuat set butuh satu kali lewat, lalu setiap pemeriksaan O(1), bukan O(n)'), ('Sets use less memory', 'Set memakai memori lebih sedikit')], 1,
      ('Paying O(n) once to save O(n) on every lookup is the classic trade of space for time.', 'Membayar O(n) sekali untuk menghemat O(n) di setiap pencarian adalah pertukaran klasik memori dengan waktu.')),
], [
    task(('Duplicates, fast', 'Duplikat, dengan cepat'),
         (d('''
          The first line holds numbers separated by spaces. Print the numbers that appear more than once, each once, in the order their **second** appearance happens, separated by spaces, or `none`. Use a set so the program stays O(n), even for a million numbers.
          '''), d('''
          Baris pertama berisi angka-angka dipisah spasi. Cetak angka yang muncul lebih dari sekali, masing-masing sekali, sesuai urutan kemunculan **kedua**-nya, dipisah spasi, atau `none`. Pakai set agar program tetap O(n), bahkan untuk sejuta angka.
          ''')),
         d('''
          numbers = input().split()
          @TODO@
          '''),
         d('''
          numbers = input().split()
          seen, reported, out = set(), set(), []
          for x in numbers:
              if x in seen and x not in reported:
                  out.append(x)
                  reported.add(x)
              seen.add(x)
          print(" ".join(out) if out else "none")
          '''),
         ['4 7 4 2 7 4 9\n', '1 2 3\n', '5 5 5 5\n', '3 1 2 1 3\n'],
         (d('''
          **Theory.** Checking `x in numbers[:i]` inside the loop would make this O(n²). A set answers "seen before?" in O(1), so the whole program is one pass: O(n).

          **Practice.** Two sets do the work: `seen` for every value met so far, `reported` so a value printed once is not printed again on its third appearance.
          '''), d('''
          **Teori.** Memeriksa `x in numbers[:i]` di dalam loop akan membuatnya O(n²). Set menjawab "sudah pernah terlihat?" dalam O(1), jadi seluruh program cukup satu kali lewat: O(n).

          **Praktik.** Dua set mengerjakannya: `seen` untuk setiap nilai yang sudah ditemui, `reported` agar nilai yang sudah dicetak tidak dicetak lagi pada kemunculan ketiganya.
          '''))),
    task(('Two numbers that add up', 'Dua angka yang jumlahnya pas'),
         (d('''
          The first line holds numbers separated by spaces, the second a target. Print the positions (from 0) of the first pair of **different** positions whose numbers add up to the target, as `i j` with `i < j`; "first" means the smallest `j`, and for that `j` the smallest `i`. Print `none` if there is no such pair. Do it in one pass with a dictionary from value to its first position.
          '''), d('''
          Baris pertama berisi angka-angka dipisah spasi, baris kedua sebuah target. Cetak posisi (mulai 0) dari pasangan **posisi berbeda** pertama yang angkanya berjumlah sama dengan target, sebagai `i j` dengan `i < j`; "pertama" berarti `j` terkecil, dan untuk `j` itu `i` terkecil. Cetak `none` jika tidak ada pasangan seperti itu. Kerjakan dalam satu kali lewat dengan dictionary dari nilai ke posisi pertamanya.
          ''')),
         d('''
          numbers = [int(x) for x in input().split()]
          target = int(input())
          @TODO@
          '''),
         d('''
          numbers = [int(x) for x in input().split()]
          target = int(input())
          first = {}
          for j, x in enumerate(numbers):
              if target - x in first:
                  print(first[target - x], j)
                  break
              first.setdefault(x, j)
          else:
              print("none")
          '''),
         ['2 7 11 15\n9\n', '3 2 4\n6\n', '1 2 3\n7\n', '5 5 1\n10\n', '1 4 4 2 3\n5\n'],
         (d('''
          **Theory.** Trying every pair is O(n²). For each number you only need to know whether `target - x` appeared earlier, and a dictionary answers that in O(1): one pass, O(n).

          **Practice.** Check before you store, so a number is never paired with itself. `setdefault` keeps the first position of each value, which gives the smallest `i`. A `for` loop's `else` runs only when the loop did not `break`.
          '''), d('''
          **Teori.** Mencoba setiap pasangan itu O(n²). Untuk setiap angka kamu cukup tahu apakah `target - x` sudah muncul sebelumnya, dan dictionary menjawabnya dalam O(1): satu kali lewat, O(n).

          **Praktik.** Periksa sebelum menyimpan, agar sebuah angka tidak dipasangkan dengan dirinya sendiri. `setdefault` menyimpan posisi pertama setiap nilai, yang memberi `i` terkecil. `else` pada loop `for` hanya berjalan jika loop tidak di-`break`.
          '''))),
])

# ---------------------------------------------------------------- 22 searching
exam(22, 'searching', ('Exam: Searching: linear and binary', 'Ujian: Pencarian: linear dan biner'), [
    q(('Binary search on `[2, 5, 8, 12, 16, 23, 38]` for 23 first looks at which value?', 'Binary search pada `[2, 5, 8, 12, 16, 23, 38]` untuk 23 pertama kali melihat nilai apa?'),
      same('2', '12', '23'), 1,
      ('`mid = (0 + 6) // 2 = 3`, and position 3 holds 12; then the search continues to the right.', '`mid = (0 + 6) // 2 = 3`, dan posisi 3 berisi 12; lalu pencarian berlanjut ke kanan.')),
    q(('What happens if you run binary search on an unsorted list?', 'Apa yang terjadi jika binary search dijalankan pada list yang tidak terurut?'),
      [('Python raises an error', 'Python memunculkan error'), ('It may give a wrong answer without any error', 'Ia bisa memberi jawaban salah tanpa error apa pun'), ('It sorts the list first', 'Ia mengurutkan list lebih dulu')], 1,
      ('Nothing checks the order; the halving simply throws away the half that holds the target.', 'Tidak ada yang memeriksa urutannya; pembagian dua itu membuang separuh yang berisi target.')),
    q(('Which is the right loop condition when both `lo` and `hi` are positions that may hold the target?', 'Kondisi loop mana yang benar jika `lo` dan `hi` sama-sama posisi yang mungkin berisi target?'),
      same('`while lo < hi`', '`while lo <= hi`', '`while hi - lo > 1`'), 1,
      ('When `lo == hi` one position is still left to check.', 'Ketika `lo == hi` masih ada satu posisi yang harus diperiksa.')),
    q(('`bisect_right([1, 3, 3, 3, 7], 3)` returns what?', '`bisect_right([1, 3, 3, 3, 7], 3)` mengembalikan apa?'),
      same('1', '3', '4'), 2,
      ('The position after the last 3: there are 4 values that are 3 or smaller.', 'Posisi setelah 3 yang terakhir: ada 4 nilai yang 3 atau lebih kecil.')),
], [
    task(('Binary search, counted', 'Binary search, dihitung'),
         (d('''
          The first line holds a sorted list of numbers, the second the number to find. Write the binary search yourself (no `bisect`, no `in`, no `index`) with `mid = (lo + hi) // 2`. Print `found at P after K comparisons` or `not found after K comparisons`, where a comparison is one look at `items[mid]`.
          '''), d('''
          Baris pertama berisi list angka yang terurut, baris kedua angka yang dicari. Tulis binary search sendiri (tanpa `bisect`, `in`, atau `index`) dengan `mid = (lo + hi) // 2`. Cetak `found at P after K comparisons` atau `not found after K comparisons`, dengan satu perbandingan berarti satu kali melihat `items[mid]`.
          ''')),
         d('''
          items = [int(x) for x in input().split()]
          target = int(input())
          @TODO@
          '''),
         d('''
          items = [int(x) for x in input().split()]
          target = int(input())
          lo, hi, k = 0, len(items) - 1, 0
          while lo <= hi:
              mid = (lo + hi) // 2
              k += 1
              if items[mid] == target:
                  print(f"found at {mid} after {k} comparisons")
                  break
              if items[mid] < target:
                  lo = mid + 1
              else:
                  hi = mid - 1
          else:
              print(f"not found after {k} comparisons")
          '''),
         ['3 8 12 19 25 31 40 52\n40\n', '3 8 12 19 25 31 40 52\n20\n', '7\n7\n', '1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16\n1\n', '10 20\n30\n'],
         (d('''
          **Theory.** Each comparison halves the range from `lo` to `hi`, so 16 items need at most 5 comparisons. The search ends when the range is empty, `lo > hi`.

          **Practice.** Count right after computing `mid`, before comparing. Move to `mid + 1` or `mid - 1`, never `mid`, and use the loop's `else` for "not found".
          '''), d('''
          **Teori.** Setiap perbandingan membagi dua rentang dari `lo` ke `hi`, jadi 16 item butuh paling banyak 5 perbandingan. Pencarian selesai ketika rentangnya kosong, `lo > hi`.

          **Praktik.** Hitung tepat setelah menghitung `mid`, sebelum membandingkan. Pindah ke `mid + 1` atau `mid - 1`, jangan ke `mid`, dan pakai `else` pada loop untuk "tidak ketemu".
          '''))),
    task(('Grade bands', 'Rentang huruf mutu'),
         (d('''
          The first line holds scores separated by spaces. Using `bisect`, print the letter of each score, separated by spaces: below 50 is `E`, from 50 `D`, from 65 `C`, from 75 `B`, from 85 `A`. Then print `A: n` for the number of A grades.
          '''), d('''
          Baris pertama berisi nilai-nilai dipisah spasi. Dengan `bisect`, cetak huruf mutu setiap nilai dipisah spasi: di bawah 50 `E`, mulai 50 `D`, mulai 65 `C`, mulai 75 `B`, mulai 85 `A`. Lalu cetak `A: n`, banyaknya nilai A.
          ''')),
         d('''
          from bisect import bisect_right

          scores = [int(x) for x in input().split()]
          LIMITS = [50, 65, 75, 85]
          LETTERS = "EDCBA"
          @TODO@
          '''),
         d('''
          from bisect import bisect_right

          scores = [int(x) for x in input().split()]
          LIMITS = [50, 65, 75, 85]
          LETTERS = "EDCBA"
          grades = [LETTERS[bisect_right(LIMITS, s)] for s in scores]
          print(" ".join(grades))
          print("A:", grades.count("A"))
          '''),
         ['49 50 64 65 74 75 84 85 100\n', '90 91\n', '0\n'],
         (d('''
          **Theory.** `bisect_right(LIMITS, s)` counts how many limits are at or below `s`: 0 for a score under 50, 4 for 85 and above. That count is exactly the position of the letter, found in O(log k) instead of a chain of `if`s.

          **Practice.** Use `bisect_right`, not `bisect_left`, so a score equal to a limit (50, 65, ...) moves up into the higher band.
          '''), d('''
          **Teori.** `bisect_right(LIMITS, s)` menghitung berapa batas yang sama dengan atau di bawah `s`: 0 untuk nilai di bawah 50, 4 untuk 85 ke atas. Hitungan itu tepat posisi hurufnya, ditemukan dalam O(log k) tanpa rangkaian `if`.

          **Praktik.** Pakai `bisect_right`, bukan `bisect_left`, agar nilai yang sama dengan batas (50, 65, ...) naik ke rentang yang lebih tinggi.
          '''))),
])

# ---------------------------------------------------------------- 23 sorting
exam(23, 'sorting', ('Exam: Sorting algorithms', 'Ujian: Algoritma pengurutan'), [
    q(('On which input does insertion sort do the least work?', 'Pada input apa insertion sort bekerja paling sedikit?'),
      [('A list in reverse order', 'List dengan urutan terbalik'), ('A list that is already sorted', 'List yang sudah terurut'), ('A random list', 'List acak')], 1,
      ('Each new item is compared once with its left neighbour and stays put: O(n).', 'Setiap item baru dibandingkan sekali dengan tetangga kirinya dan tidak bergeser: O(n).')),
    q(('What does `merge([1, 4, 9], [2, 3, 10])` produce?', 'Apa hasil `merge([1, 4, 9], [2, 3, 10])`?'),
      same('`[1, 4, 9, 2, 3, 10]`', '`[1, 2, 3, 4, 9, 10]`', '`[1, 2, 4, 3, 9, 10]`'), 1,
      ('Merging repeatedly takes the smaller of the two front items, so two sorted lists become one sorted list.', 'Penggabungan terus mengambil item depan yang lebih kecil, jadi dua list terurut menjadi satu list terurut.')),
    q(('Which call sorts people by age, oldest first?', 'Panggilan mana yang mengurutkan orang berdasarkan umur, tertua lebih dulu?'),
      same('`sorted(people, key=lambda p: p.age, reverse=True)`', '`sorted(people, reverse=p.age)`', '`people.sort(p.age)`'), 0,
      ('`key` says what to compare and `reverse=True` puts the largest first.', '`key` menentukan apa yang dibandingkan dan `reverse=True` menaruh yang terbesar lebih dulu.')),
    q(('Why does Python not use merge sort or insertion sort alone?', 'Mengapa Python tidak memakai merge sort atau insertion sort saja?'),
      [('Timsort combines them: merge sort for O(n log n), insertion sort for short or nearly sorted runs', 'Timsort menggabungkan keduanya: merge sort untuk O(n log n), insertion sort untuk potongan pendek atau hampir terurut'), ('Both are too slow for lists', 'Keduanya terlalu lambat untuk list'), ('It uses bubble sort', 'Python memakai bubble sort')], 0,
      ('Real data often has sorted stretches, which Timsort finds and uses.', 'Data nyata sering punya bagian yang sudah terurut, yang ditemukan dan dimanfaatkan Timsort.')),
], [
    task(('Insertion sort, shift by shift', 'Insertion sort, geser demi geser'),
         (d('''
          The first line holds numbers separated by spaces. Sort them with insertion sort written yourself (no `sorted` or `sort`). After placing each item from the second one on, print the list, items separated by spaces. Finally print `shifts: S`, the total number of times an item moved one place to the right.
          '''), d('''
          Baris pertama berisi angka-angka dipisah spasi. Urutkan dengan insertion sort yang kamu tulis sendiri (tanpa `sorted` atau `sort`). Setelah menempatkan setiap item mulai dari yang kedua, cetak list-nya dengan item dipisah spasi. Terakhir cetak `shifts: S`, total berapa kali sebuah item bergeser satu tempat ke kanan.
          ''')),
         d('''
          a = [int(x) for x in input().split()]
          shifts = 0
          @TODO@
          '''),
         d('''
          a = [int(x) for x in input().split()]
          shifts = 0
          for i in range(1, len(a)):
              current = a[i]
              j = i - 1
              while j >= 0 and a[j] > current:
                  a[j + 1] = a[j]
                  shifts += 1
                  j -= 1
              a[j + 1] = current
              print(" ".join(map(str, a)))
          print("shifts:", shifts)
          '''),
         ['5 2 9 1 6\n', '1 2 3 4\n', '4 3 2 1\n', '7\n'],
         (d('''
          **Theory.** The number of shifts equals the number of pairs that are in the wrong order. A sorted list has none (O(n) work); a reversed list of n items has n(n - 1)/2, which is why the worst case is O(n²).

          **Practice.** Hold the item in `current` while bigger items shift right, then drop it into the gap at `j + 1`. Use `>`, not `>=`, so equal items keep their order and the sort stays stable.
          '''), d('''
          **Teori.** Banyaknya geseran sama dengan banyaknya pasangan yang urutannya salah. List terurut tidak punya satu pun (O(n) pekerjaan); list terbalik berisi n item punya n(n - 1)/2, karena itulah kasus terburuknya O(n²).

          **Praktik.** Simpan item di `current` selagi item yang lebih besar bergeser ke kanan, lalu taruh di celah `j + 1`. Pakai `>`, bukan `>=`, agar item yang sama tetap pada urutannya dan pengurutannya stabil.
          '''))),
    task(('Leaderboard', 'Papan peringkat'),
         (d('''
          The first line holds the number of players n, then n lines `name points minutes`. Print the leaderboard: most points first; on equal points, fewer minutes first; on equal points and minutes, by name A to Z. Print each as `rank. name points`.
          '''), d('''
          Baris pertama berisi banyaknya pemain n, lalu n baris `nama poin menit`. Cetak papan peringkatnya: poin terbanyak lebih dulu; jika poin sama, menit lebih sedikit lebih dulu; jika poin dan menit sama, berdasarkan nama A sampai Z. Cetak masing-masing sebagai `peringkat. nama poin`.
          ''')),
         d('''
          n = int(input())
          players = []
          for _ in range(n):
              name, points, minutes = input().split()
              players.append((name, int(points), int(minutes)))
          @TODO@
          '''),
         d('''
          n = int(input())
          players = []
          for _ in range(n):
              name, points, minutes = input().split()
              players.append((name, int(points), int(minutes)))
          ranked = sorted(players, key=lambda p: (-p[1], p[2], p[0]))
          for i, (name, points, _) in enumerate(ranked, start=1):
              print(f"{i}. {name} {points}")
          '''),
         ['4\nSari 30 12\nBudi 45 20\nAna 30 10\nDewi 45 20\n', '1\nEko 0 5\n', '3\nCitra 10 5\nBayu 10 5\nAdi 10 5\n'],
         (d('''
          **Theory.** A tuple key compares its first element, then the next on ties, so one sort handles all three rules. Negating the points sorts them from high to low while minutes and names still go from low to high.

          **Practice.** `key=lambda p: (-p[1], p[2], p[0])` replaces three nested comparisons, and `enumerate(..., start=1)` numbers the ranks from 1.
          '''), d('''
          **Teori.** Kunci tuple membandingkan elemen pertamanya, lalu elemen berikutnya jika seri, jadi satu kali pengurutan menangani ketiga aturan. Menegatifkan poin mengurutkannya dari besar ke kecil sementara menit dan nama tetap dari kecil ke besar.

          **Praktik.** `key=lambda p: (-p[1], p[2], p[0])` menggantikan tiga perbandingan bertingkat, dan `enumerate(..., start=1)` memberi nomor peringkat mulai dari 1.
          '''))),
])

# ---------------------------------------------------------------- 24 stacks and queues
exam(24, 'stacks-queues', ('Exam: Stacks, queues and heaps', 'Ujian: Stack, queue, dan heap'), [
    q(('A queue receives A, B, C in that order. What does the second removal return?', 'Sebuah queue menerima A, B, C berurutan. Apa yang dikembalikan pengambilan kedua?'),
      same('A', 'B', 'C'), 1,
      ('First in, first out: A leaves first, then B.', 'Pertama masuk, pertama keluar: A keluar lebih dulu, lalu B.')),
    q(('Which structure gives you "undo the most recent action"?', 'Struktur mana yang memberi "batalkan aksi terakhir"?'),
      [('A stack', 'Stack'), ('A queue', 'Queue'), ('A set', 'Set')], 0,
      ('The most recent action is on top of the stack and comes off first.', 'Aksi terakhir ada di puncak stack dan diambil lebih dulu.')),
    q(('After `heappush` of 5, 1, 8, 3 into an empty heap `h`, what is `h[0]`?', 'Setelah `heappush` 5, 1, 8, 3 ke heap kosong `h`, berapa `h[0]`?'),
      same('5', '1', '3'), 1,
      ('A heap always keeps its smallest item at index 0; the rest is not fully sorted.', 'Heap selalu menyimpan item terkecilnya di indeks 0; sisanya tidak sepenuhnya terurut.')),
    q(('How do you get the largest item first from `heapq`?', 'Bagaimana mendapat item terbesar lebih dulu dari `heapq`?'),
      [('Push negated values and negate them again when popping', 'Masukkan nilai yang dinegatifkan dan negatifkan lagi saat mengambil'), ('Call `heapq.reverse()`', 'Panggil `heapq.reverse()`'), ('Use `heappop(h, -1)`', 'Pakai `heappop(h, -1)`')], 0,
      ('`heapq` is a min-heap only; the biggest number becomes the smallest negative.', '`heapq` hanya min-heap; angka terbesar menjadi negatif terkecil.')),
], [
    task(('Bracket checker', 'Pemeriksa kurung'),
         (d('''
          Each line of input is one piece of text (read until the input ends). For each line print `ok` if the brackets `()`, `[]` and `{}` are balanced and correctly nested, otherwise `error at P`, where P is the position (from 0) of the first closing bracket with no matching opener, or the length of the line if brackets are still open at the end.
          '''), d('''
          Setiap baris input adalah satu potong teks (baca sampai input habis). Untuk setiap baris cetak `ok` jika kurung `()`, `[]`, dan `{}` seimbang dan bersarang dengan benar, selain itu `error at P`, dengan P posisi (mulai 0) kurung tutup pertama yang tidak punya pasangan buka, atau panjang baris jika masih ada kurung terbuka di akhir.
          ''')),
         d('''
          import sys

          PAIRS = {")": "(", "]": "[", "}": "{"}
          for line in sys.stdin.read().splitlines():
              @TODO@
              pass
          '''),
         d('''
          import sys

          PAIRS = {")": "(", "]": "[", "}": "{"}
          for line in sys.stdin.read().splitlines():
              stack = []
              error = None
              for i, ch in enumerate(line):
                  if ch in "([{":
                      stack.append(ch)
                  elif ch in PAIRS:
                      if not stack or stack.pop() != PAIRS[ch]:
                          error = i
                          break
              if error is None and stack:
                  error = len(line)
              print("ok" if error is None else f"error at {error}")
          '''),
         ['(a[1] + b) * {c}\n(]\n((x)\nf(g(h()))\n)\n', 'no brackets here\n[{()}]\n{[}]\n', 'print(len([1, 2]))\n{"a": [1, 2}\n'],
         (d('''
          **Theory.** The most recently opened bracket must close first: last in, first out, a stack. Anything still on the stack at the end was never closed.

          **Practice.** `stack.pop()` both removes and returns the top, so the comparison checks the pair in one step. Test `not stack` first, or popping an empty list raises an error on a stray `)`.
          '''), d('''
          **Teori.** Kurung yang paling akhir dibuka harus ditutup lebih dulu: terakhir masuk, pertama keluar, sebuah stack. Apa pun yang masih ada di stack di akhir tidak pernah ditutup.

          **Praktik.** `stack.pop()` sekaligus menghapus dan mengembalikan puncaknya, jadi perbandingan memeriksa pasangannya dalam satu langkah. Uji `not stack` lebih dulu, atau pop dari list kosong akan memunculkan error pada `)` yang nyasar.
          '''))),
    task(('Help desk', 'Meja bantuan'),
         (d('''
          Each line is a command until the input ends: `arrive NAME PRIORITY` adds a customer (priority 1 is the most urgent), `serve` serves the most urgent customer, and among equal priorities the one who arrived first. For each `serve` print `serving NAME`, or `nobody waiting`. At the end print `waiting: N`.
          '''), d('''
          Setiap baris adalah perintah sampai input habis: `arrive NAMA PRIORITAS` menambah pelanggan (prioritas 1 paling mendesak), `serve` melayani pelanggan paling mendesak, dan di antara prioritas yang sama yang datang lebih dulu. Untuk setiap `serve` cetak `serving NAMA`, atau `nobody waiting`. Di akhir cetak `waiting: N`.
          ''')),
         d('''
          import heapq
          import sys

          heap = []
          arrival = 0
          for line in sys.stdin.read().splitlines():
              @TODO@
              pass
          '''),
         d('''
          import heapq
          import sys

          heap = []
          arrival = 0
          for line in sys.stdin.read().splitlines():
              parts = line.split()
              if parts[0] == "arrive":
                  heapq.heappush(heap, (int(parts[2]), arrival, parts[1]))
                  arrival += 1
              elif heap:
                  print("serving", heapq.heappop(heap)[2])
              else:
                  print("nobody waiting")
          print("waiting:", len(heap))
          '''),
         ['arrive Ana 3\narrive Budi 1\narrive Citra 3\nserve\nserve\narrive Dewi 2\nserve\n', 'serve\narrive Eko 5\n', 'arrive Zed 2\narrive Amir 2\nserve\nserve\nserve\n'],
         (d('''
          **Theory.** A heap returns the smallest item in O(log n). Pushing `(priority, arrival, name)` makes ties fall back to the arrival number, so equal priorities are served first come, first served.

          **Practice.** The arrival counter matters: without it, two customers with the same priority would be compared by name, and Zed would wait behind Amir although he came first.
          '''), d('''
          **Teori.** Heap mengembalikan item terkecil dalam O(log n). Memasukkan `(prioritas, kedatangan, nama)` membuat yang seri jatuh ke nomor kedatangan, jadi prioritas yang sama dilayani sesuai siapa yang datang lebih dulu.

          **Praktik.** Penghitung kedatangan itu penting: tanpanya, dua pelanggan dengan prioritas sama akan dibandingkan berdasarkan nama, dan Zed harus menunggu di belakang Amir padahal ia datang lebih dulu.
          '''))),
])

# ---------------------------------------------------------------- 25 linked lists and trees
NODE = '''
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
'''
TREE = '''
class Tree:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None


def insert(t, value):
    if t is None:
        return Tree(value)
    if value < t.value:
        t.left = insert(t.left, value)
    elif value > t.value:
        t.right = insert(t.right, value)
    return t
'''
exam(25, 'linked-trees', ('Exam: Linked lists and trees', 'Ujian: Linked list dan tree'), [
    q(('In `head = Node(1, Node(2, Node(3)))`, what is `head.next.next.value`?', 'Pada `head = Node(1, Node(2, Node(3)))`, berapa `head.next.next.value`?'),
      same('1', '2', '3'), 2,
      ('Each `.next` moves one node along the chain: 1, then 2, then 3.', 'Setiap `.next` bergerak satu node di sepanjang rantai: 1, lalu 2, lalu 3.')),
    q(('Which tree is a valid binary search tree?', 'Tree mana yang merupakan binary search tree yang sah?'),
      [('Root 5, left child 3, right child 8', 'Akar 5, anak kiri 3, anak kanan 8'), ('Root 5, left child 8, right child 3', 'Akar 5, anak kiri 8, anak kanan 3'), ('Root 5, left child 6, right child 9', 'Akar 5, anak kiri 6, anak kanan 9')], 0,
      ('Smaller values go left, larger values go right.', 'Nilai lebih kecil ke kiri, nilai lebih besar ke kanan.')),
    q(('What is the height of a BST after inserting 1, 2, 3, 4, 5 in that order?', 'Berapa tinggi BST setelah menyisipkan 1, 2, 3, 4, 5 dengan urutan itu?'),
      same('3', '5', '1'), 1,
      ('Each value is larger than all before it, so every node becomes the right child of the last: a chain of 5.', 'Setiap nilai lebih besar dari semua sebelumnya, jadi setiap node menjadi anak kanan node terakhir: rantai sepanjang 5.')),
    q(('Where does a recursive function on a tree usually stop?', 'Di mana fungsi rekursif pada tree biasanya berhenti?'),
      [('At `None`, the empty tree', 'Di `None`, tree kosong'), ('At the root', 'Di akar'), ('After 1000 calls', 'Setelah 1000 panggilan')], 0,
      ('Every path down the tree ends in a missing child, and that is the base case.', 'Setiap jalur ke bawah tree berakhir di anak yang tidak ada, dan itulah base case-nya.')),
], [
    task(('Reverse a linked list', 'Membalik linked list'),
         (d('''
          The first line holds numbers separated by spaces; the starter builds a linked list from them. Write `reverse(head)` that reverses the list by changing the `next` references (no Python lists inside it) and returns the new head. The starter prints the result, or `empty` for an empty line.
          '''), d('''
          Baris pertama berisi angka-angka dipisah spasi; kode awal membangun linked list darinya. Tulis `reverse(head)` yang membalik list dengan mengubah referensi `next` (tanpa list Python di dalamnya) lalu mengembalikan head yang baru. Kode awal mencetak hasilnya, atau `empty` untuk baris kosong.
          ''')),
         d(NODE) + '\n\n' + d('''
          def reverse(head):
              @TODO@
              return head


          head = None
          for x in reversed(input().split()):
              head = Node(int(x), head)
          head = reverse(head)
          out = []
          while head:
              out.append(str(head.value))
              head = head.next
          print(" -> ".join(out) if out else "empty")
          '''),
         d(NODE) + '\n\n' + d('''
          def reverse(head):
              prev = None
              while head is not None:
                  nxt = head.next
                  head.next = prev
                  prev = head
                  head = nxt
              return prev


          head = None
          for x in reversed(input().split()):
              head = Node(int(x), head)
          head = reverse(head)
          out = []
          while head:
              out.append(str(head.value))
              head = head.next
          print(" -> ".join(out) if out else "empty")
          '''),
         ['1 2 3 4\n', '7\n', '9 8\n', '5 5 9\n'],
         (d('''
          **Theory.** Reversing turns every arrow around. Walking the list once and flipping one `next` per node is O(n) time and O(1) extra memory.

          **Practice.** Save `head.next` in `nxt` before overwriting it, or the rest of the list is lost. When the loop ends, `prev` points at the old last node, the new head.
          '''), d('''
          **Teori.** Membalik berarti memutar setiap panah. Menelusuri list sekali dan membalik satu `next` per node itu O(n) waktu dan O(1) memori tambahan.

          **Praktik.** Simpan `head.next` di `nxt` sebelum menimpanya, atau sisa list akan hilang. Ketika loop selesai, `prev` menunjuk node terakhir yang lama, yaitu head yang baru.
          '''))),
    task(('Tree report', 'Laporan tree'),
         (d('''
          The first line holds distinct numbers; the starter inserts them in that order into a binary search tree (duplicates are ignored). Write the functions so the program prints `in order: ...` (the values left, node, right), `height: H` (an empty tree has height 0, one node has height 1) and `leaves: L` (nodes with no children).
          '''), d('''
          Baris pertama berisi angka-angka; kode awal menyisipkannya dengan urutan itu ke binary search tree (duplikat diabaikan). Tulis fungsi-fungsinya agar program mencetak `in order: ...` (nilai kiri, node, kanan), `height: H` (tree kosong tingginya 0, satu node tingginya 1), dan `leaves: L` (node tanpa anak).
          ''')),
         d(TREE) + '\n\n' + d('''
          def in_order(t):
              @TODO@
              return []


          def height(t):
              return 0


          def leaves(t):
              return 0


          root = None
          for x in input().split():
              root = insert(root, int(x))
          print("in order:", " ".join(map(str, in_order(root))))
          print("height:", height(root))
          print("leaves:", leaves(root))
          '''),
         d(TREE) + '\n\n' + d('''
          def in_order(t):
              return [] if t is None else in_order(t.left) + [t.value] + in_order(t.right)


          def height(t):
              return 0 if t is None else 1 + max(height(t.left), height(t.right))


          def leaves(t):
              if t is None:
                  return 0
              if t.left is None and t.right is None:
                  return 1
              return leaves(t.left) + leaves(t.right)


          root = None
          for x in input().split():
              root = insert(root, int(x))
          print("in order:", " ".join(map(str, in_order(root))))
          print("height:", height(root))
          print("leaves:", leaves(root))
          '''),
         ['8 3 10 1 6 14 4 7 13\n', '1 2 3 4 5\n', '42\n', '5 3 3 8 5\n'],
         (d('''
          **Theory.** Each function is the answer for the left subtree combined with the answer for the right subtree, and `None` is the base case. In order on a BST gives sorted values; inserting sorted values builds a chain whose height equals the number of nodes.

          **Practice.** Check the leaf case (no left and no right) before recursing, otherwise every node counts as a leaf at the bottom.
          '''), d('''
          **Teori.** Setiap fungsi adalah jawaban untuk subtree kiri digabung dengan jawaban untuk subtree kanan, dan `None` adalah base case-nya. In order pada BST memberi nilai terurut; menyisipkan nilai terurut membangun rantai yang tingginya sama dengan banyaknya node.

          **Praktik.** Periksa kasus daun (tanpa kiri dan tanpa kanan) sebelum rekursi, jika tidak setiap node terhitung sebagai daun di paling bawah.
          '''))),
])

# ---------------------------------------------------------------- 26 graphs
exam(26, 'graphs', ('Exam: Graphs: BFS and DFS', 'Ujian: Graf: BFS dan DFS'), [
    q(('How is a graph usually stored in Python?', 'Bagaimana graf biasanya disimpan di Python?'),
      [('A dictionary from each node to a list of its neighbours', 'Dictionary dari setiap node ke list tetangganya'), ('One long string', 'Satu string panjang'), ('A sorted list of nodes', 'List node yang terurut')], 0,
      ('An adjacency list gives the neighbours of any node in O(1).', 'Adjacency list memberi tetangga node mana pun dalam O(1).')),
    q(('BFS from A in the graph A–B, A–C, B–D, C–D, D–E. How many edges is the shortest path to E?', 'BFS dari A pada graf A–B, A–C, B–D, C–D, D–E. Berapa edge jalur terpendek ke E?'),
      same('2', '3', '4'), 1,
      ('A to B (or C), then D, then E: three edges.', 'A ke B (atau C), lalu D, lalu E: tiga edge.')),
    q(('What is DFS good for?', 'DFS cocok untuk apa?'),
      [('Finding everything reachable, groups and cycles', 'Menemukan semua yang bisa dicapai, kelompok, dan siklus'), ('The fewest edges between two nodes', 'Edge paling sedikit antara dua node'), ('Sorting the nodes', 'Mengurutkan node')], 0,
      ('DFS goes deep first, so the first path it finds is not necessarily the shortest; for that, use BFS.', 'DFS masuk dalam lebih dulu, jadi jalur pertama yang ditemukannya belum tentu terpendek; untuk itu pakai BFS.')),
    q(('Roads have lengths in kilometres. Which algorithm finds the shortest distance?', 'Jalan punya panjang dalam kilometer. Algoritma mana yang menemukan jarak terpendek?'),
      same('BFS', 'DFS', 'Dijkstra'), 2,
      ('BFS counts edges, not kilometres. Dijkstra uses a heap to always extend the nearest node first.', 'BFS menghitung edge, bukan kilometer. Dijkstra memakai heap untuk selalu memperluas node terdekat lebih dulu.')),
], [
    task(('Fewest transfers', 'Transit paling sedikit'),
         (d('''
          The first line holds the number of direct connections m, then m lines `A B` (each connection works both ways), then one line `START GOAL`. Print the route with the fewest connections as station names joined by ` -> `, or `no route`. When several routes are equally short, visit neighbours in the order their connections were listed.
          '''), d('''
          Baris pertama berisi banyaknya koneksi langsung m, lalu m baris `A B` (setiap koneksi berlaku dua arah), lalu satu baris `AWAL TUJUAN`. Cetak rute dengan koneksi paling sedikit sebagai nama stasiun digabung ` -> `, atau `no route`. Jika beberapa rute sama pendeknya, kunjungi tetangga sesuai urutan koneksinya dituliskan.
          ''')),
         d('''
          from collections import deque

          m = int(input())
          graph = {}
          for _ in range(m):
              a, b = input().split()
              graph.setdefault(a, []).append(b)
              graph.setdefault(b, []).append(a)
          start, goal = input().split()
          @TODO@
          '''),
         d('''
          from collections import deque

          m = int(input())
          graph = {}
          for _ in range(m):
              a, b = input().split()
              graph.setdefault(a, []).append(b)
              graph.setdefault(b, []).append(a)
          start, goal = input().split()
          came_from = {start: None}
          queue = deque([start])
          while queue:
              node = queue.popleft()
              if node == goal:
                  break
              for nxt in graph.get(node, []):
                  if nxt not in came_from:
                      came_from[nxt] = node
                      queue.append(nxt)
          if goal not in came_from:
              print("no route")
          else:
              path = []
              while goal is not None:
                  path.append(goal)
                  goal = came_from[goal]
              print(" -> ".join(reversed(path)))
          '''),
         ['6\nBogor Depok\nDepok Manggarai\nManggarai Sudirman\nBogor Citayam\nCitayam Manggarai\nSudirman Tanahabang\nBogor Tanahabang\n', '2\nA B\nC D\nA D\n', '1\nX Y\nX X\n', '4\nA B\nA C\nB D\nC D\nA D\n'],
         (d('''
          **Theory.** BFS reaches every station first along the fewest connections, because it explores ring by ring with a queue. Remembering where each station was reached from lets you rebuild the route backwards from the goal.

          **Practice.** Mark a station when it enters the queue (in `came_from`), not when it leaves, or it can be queued twice. Use `graph.get(node, [])` so a station with no connections does not raise `KeyError`.
          '''), d('''
          **Teori.** BFS mencapai setiap stasiun pertama kali lewat koneksi paling sedikit, karena menjelajah lingkaran demi lingkaran dengan queue. Mengingat dari mana setiap stasiun dicapai memungkinkanmu menyusun ulang rute mundur dari tujuan.

          **Praktik.** Tandai stasiun saat masuk queue (di `came_from`), bukan saat keluar, atau ia bisa masuk queue dua kali. Pakai `graph.get(node, [])` agar stasiun tanpa koneksi tidak memunculkan `KeyError`.
          '''))),
    task(('Islands on a map', 'Pulau di peta'),
         (d('''
          The first line holds the number of rows; each following row is a string of `#` (land) and `.` (water). Land cells that touch up, down, left or right belong to the same island. Print `islands: N` and then `largest: S`, the number of cells in the biggest island (0 if there is none).
          '''), d('''
          Baris pertama berisi banyaknya baris; setiap baris berikutnya adalah string berisi `#` (daratan) dan `.` (air). Sel daratan yang bersentuhan di atas, bawah, kiri, atau kanan termasuk pulau yang sama. Cetak `islands: N` lalu `largest: S`, banyaknya sel di pulau terbesar (0 jika tidak ada).
          ''')),
         d('''
          rows = int(input())
          grid = [input() for _ in range(rows)]
          @TODO@
          '''),
         d('''
          rows = int(input())
          grid = [input() for _ in range(rows)]
          seen = set()
          sizes = []
          for r in range(rows):
              for c in range(len(grid[r])):
                  if grid[r][c] != "#" or (r, c) in seen:
                      continue
                  stack = [(r, c)]
                  seen.add((r, c))
                  size = 0
                  while stack:
                      y, x = stack.pop()
                      size += 1
                      for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                          if 0 <= ny < rows and 0 <= nx < len(grid[ny]) and grid[ny][nx] == "#" and (ny, nx) not in seen:
                              seen.add((ny, nx))
                              stack.append((ny, nx))
                  sizes.append(size)
          print("islands:", len(sizes))
          print("largest:", max(sizes, default=0))
          '''),
         ['4\n##..#\n#...#\n..#..\n.###.\n', '2\n...\n...\n', '3\n#.#\n.#.\n#.#\n', '1\n#####\n'],
         (d('''
          **Theory.** A grid is a graph: each land cell is a node, and its land neighbours are its edges. Every DFS (or BFS) started from an unseen land cell explores exactly one island, so the number of searches is the number of islands.

          **Practice.** An explicit stack avoids Python's recursion limit on big maps. Check the borders before indexing, and `max(sizes, default=0)` handles a map with no land.
          '''), d('''
          **Teori.** Grid adalah graf: setiap sel daratan adalah node, dan tetangga daratannya adalah edge-nya. Setiap DFS (atau BFS) yang dimulai dari sel daratan yang belum terlihat menjelajah tepat satu pulau, jadi banyaknya pencarian adalah banyaknya pulau.

          **Praktik.** Stack eksplisit menghindari batas rekursi Python pada peta besar. Periksa batas tepi sebelum mengindeks, dan `max(sizes, default=0)` menangani peta tanpa daratan.
          '''))),
])

# ---------------------------------------------------------------- 27 dynamic programming
exam(27, 'dynamic-programming', ('Exam: Recursion and dynamic programming', 'Ujian: Rekursi dan dynamic programming'), [
    q(('Which two properties make a problem a good fit for dynamic programming?', 'Dua sifat apa yang membuat sebuah masalah cocok untuk dynamic programming?'),
      [('Overlapping subproblems and a best answer built from best answers of smaller problems', 'Submasalah yang tumpang tindih dan jawaban terbaik yang dibangun dari jawaban terbaik masalah yang lebih kecil'), ('Sorted input and no duplicates', 'Input terurut dan tanpa duplikat'), ('A graph and a queue', 'Graf dan queue')], 0,
      ('If the smaller problems repeat, remembering their answers saves the repeated work.', 'Jika masalah-masalah kecil berulang, mengingat jawabannya menghemat pekerjaan yang berulang.')),
    q(('What does `@lru_cache(maxsize=None)` do to a function?', 'Apa yang dilakukan `@lru_cache(maxsize=None)` pada sebuah fungsi?'),
      [('Remembers the result for each argument and returns it on the next call', 'Mengingat hasil untuk setiap argumen dan mengembalikannya di panggilan berikutnya'), ('Runs it in parallel', 'Menjalankannya secara paralel'), ('Limits it to one call', 'Membatasinya ke satu panggilan')], 0,
      ('It is memoization done for you; the arguments must be hashable.', 'Itu memoization yang dikerjakan untukmu; argumennya harus bisa di-hash.')),
    q(('In the table for "ways to climb n stairs taking 1 or 2 steps", `table[i]` is built from which entries?', 'Di tabel untuk "cara menaiki n anak tangga dengan 1 atau 2 langkah", `table[i]` dibangun dari isian mana?'),
      same('`table[i + 1]` and `table[i + 2]`', '`table[i - 1]` and `table[i - 2]`', '`table[0]` only'), 1,
      ('The last move onto step i came from step i - 1 or step i - 2.', 'Langkah terakhir ke anak tangga i datang dari anak tangga i - 1 atau i - 2.')),
    q(('Coins 1, 5, 6 and amount 10. What does greedy (biggest coin first) give, and what is best?', 'Koin 1, 5, 6 dan jumlah 10. Apa hasil greedy (koin terbesar lebih dulu), dan apa yang terbaik?'),
      [('Greedy 5 coins (6 + 1 + 1 + 1 + 1), best 2 (5 + 5)', 'Greedy 5 koin (6 + 1 + 1 + 1 + 1), terbaik 2 (5 + 5)'), ('Both 2', 'Keduanya 2'), ('Greedy 2, best 5', 'Greedy 2, terbaik 5')], 0,
      ('Taking 6 first leaves 4, which only 1s can make. Dynamic programming tries every coin at every amount.', 'Mengambil 6 lebih dulu menyisakan 4, yang hanya bisa dibentuk dengan koin 1. Dynamic programming mencoba setiap koin di setiap jumlah.')),
], [
    task(('Paths through a grid', 'Jalur melewati grid'),
         (d('''
          The first line holds the number of rows; each following row is a string of `.` (open) and `#` (blocked). Starting at the top-left cell and moving only right or down, count the paths to the bottom-right cell. Print the count (0 if the start or the end is blocked).
          '''), d('''
          Baris pertama berisi banyaknya baris; setiap baris berikutnya adalah string berisi `.` (terbuka) dan `#` (terhalang). Mulai dari sel kiri atas dan hanya bergerak ke kanan atau ke bawah, hitung banyaknya jalur ke sel kanan bawah. Cetak hitungannya (0 jika sel awal atau akhir terhalang).
          ''')),
         d('''
          rows = int(input())
          grid = [input() for _ in range(rows)]
          @TODO@
          '''),
         d('''
          rows = int(input())
          grid = [input() for _ in range(rows)]
          cols = len(grid[0])
          ways = [[0] * cols for _ in range(rows)]
          for r in range(rows):
              for c in range(cols):
                  if grid[r][c] == "#":
                      continue
                  if r == 0 and c == 0:
                      ways[r][c] = 1
                  else:
                      ways[r][c] = (ways[r - 1][c] if r else 0) + (ways[r][c - 1] if c else 0)
          print(ways[-1][-1])
          '''),
         ['3\n...\n...\n...\n', '3\n...\n.#.\n...\n', '2\n.#\n#.\n', '1\n.....\n', '4\n....\n.#..\n...#\n#...\n'],
         (d('''
          **Theory.** A cell can only be entered from above or from the left, so its number of paths is the sum of those two. Filling the table row by row means both are ready when needed: O(rows × cols) instead of trying every path, which grows exponentially.

          **Practice.** Leave blocked cells at 0 so they add nothing. Treat the top row and left column carefully: `ways[r - 1]` with `r == 0` would wrap around to the last row in Python.
          '''), d('''
          **Teori.** Sebuah sel hanya bisa dimasuki dari atas atau dari kiri, jadi banyaknya jalur ke sel itu adalah jumlah keduanya. Mengisi tabel baris demi baris berarti keduanya sudah siap saat dibutuhkan: O(baris × kolom), bukan mencoba setiap jalur yang tumbuh eksponensial.

          **Praktik.** Biarkan sel terhalang bernilai 0 agar tidak menambah apa pun. Tangani baris atas dan kolom kiri dengan hati-hati: `ways[r - 1]` dengan `r == 0` di Python akan melompat ke baris terakhir.
          '''))),
    task(('Fewest coins', 'Koin paling sedikit'),
         (d('''
          The first line holds the coin values, the second the amount. Print the fewest coins that make the amount exactly (any coin may be used any number of times), then the coins used from largest to smallest separated by spaces; print `impossible` if it cannot be done, and `0` alone for an amount of 0. When several sets are equally small, pick the one found by trying the coins in the order given.
          '''), d('''
          Baris pertama berisi nilai-nilai koin, baris kedua jumlahnya. Cetak koin paling sedikit yang membentuk jumlah itu dengan tepat (setiap koin boleh dipakai berapa kali pun), lalu koin yang dipakai dari terbesar ke terkecil dipisah spasi; cetak `impossible` jika tidak bisa, dan `0` saja untuk jumlah 0. Jika beberapa kumpulan sama sedikitnya, pilih yang ditemukan dengan mencoba koin sesuai urutan yang diberikan.
          ''')),
         d('''
          coins = [int(x) for x in input().split()]
          amount = int(input())
          @TODO@
          '''),
         d('''
          coins = [int(x) for x in input().split()]
          amount = int(input())
          INF = float("inf")
          best = [0] + [INF] * amount
          last = [0] * (amount + 1)
          for a in range(1, amount + 1):
              for c in coins:
                  if c <= a and best[a - c] + 1 < best[a]:
                      best[a] = best[a - c] + 1
                      last[a] = c
          if best[amount] == INF:
              print("impossible")
          else:
              print(best[amount])
              used = []
              while amount > 0:
                  used.append(last[amount])
                  amount -= last[amount]
              if used:
                  print(" ".join(map(str, sorted(used, reverse=True))))
          '''),
         ['1 3 4\n6\n', '100 200 500 1000\n1800\n', '5 10\n3\n', '1 5 6\n10\n', '2\n0\n'],
         (d('''
          **Theory.** `best[a]` is the fewest coins for amount `a`, and the last coin used must be one of the coins, so `best[a] = 1 + min(best[a - c])`. Every amount is solved once from smaller ones: O(amount × coins).

          **Practice.** Store the coin that gave each best answer in `last`; walking back from the amount with it rebuilds the actual coins, the same way BFS rebuilds a path.
          '''), d('''
          **Teori.** `best[a]` adalah koin paling sedikit untuk jumlah `a`, dan koin terakhir yang dipakai pasti salah satu koin, jadi `best[a] = 1 + min(best[a - c])`. Setiap jumlah diselesaikan sekali dari yang lebih kecil: O(jumlah × koin).

          **Praktik.** Simpan koin yang memberi jawaban terbaik di `last`; berjalan mundur dari jumlahnya dengan itu menyusun ulang koin yang sebenarnya, sama seperti BFS menyusun ulang jalur.
          '''))),
])

# ---------------------------------------------------------------- run solutions, write files
jobs = [dict(code=t['solution'], stdin=inp) for e in EXAMS for t in e['tasks'] for inp in t['inputs']]
res = json.loads(subprocess.run(['node', 'tools/content/run-python.mjs'], input=json.dumps(jobs), capture_output=True, text=True, check=True).stdout)
k = 0
for e in EXAMS:
    for t in e['tasks']:
        t['outputs'] = []
        for inp in t['inputs']:
            r = res[k]
            k += 1
            assert r['ok'] and not r['stderr'], (e['slug'], t['title'], inp, r)
            t['outputs'].append(r['stdout'])
for li, loc in enumerate(('en', 'id')):
    for e in EXAMS:
        out = ['---', f"title: {e['title'][li]}", '---', '', '<!-- quiz -->']
        for i, qq in enumerate(e['quiz']):
            out.append(f"{i + 1}. {qq['prompt'][li]}")
            for j, o in enumerate(qq['options']):
                out.append(f"   - [{'x' if j == qq['right'] else ' '}] {o[li]}")
            out.append(f"   > {qq['explain'][li]}")
        out += ['<!-- /quiz -->', '']
        for t in e['tasks']:
            starter = t['starter'].replace('@TODO@', TODO[loc])
            out += ['<!-- task -->', f"## {t['title'][li]}", '', t['statement'][li], '', '```python starter',
                    starter, '```', '', '```python solution', t['solution'], '```', '', '```tests']
            for n, (inp, o) in enumerate(zip(t['inputs'], t['outputs'])):
                if n:
                    out.append('---')
                out += ['in:', inp.rstrip('\n'), 'out:', o.rstrip('\n')]
            out += ['```', '', '<!-- explain -->', t['explain'][li], '<!-- /task -->', '']
        text = '\n'.join(out)
        assert '—' not in text
        open(f"content/python/exams/{e['num']}-{e['slug']}.{loc}.md", 'w').write(text)
print('wrote', len(EXAMS) * 2, 'exams,', len(jobs), 'tests')
