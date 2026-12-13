"""Writes the chapter exams of the Python data track (content/python/exams/28..33), English and
Indonesian. Expected outputs are not typed in: every solution is run in Pyodide with NumPy, pandas
and matplotlib (tools/content/run-python.mjs) and its output becomes the test. Run from the
repository root after `npm run python-packages`:  python3 tools/content/datagen.py"""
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


# ---------------------------------------------------------------- 28 NumPy arrays
exam(28, 'numpy-arrays', ('Exam: NumPy arrays', 'Ujian: Array NumPy'), [
    q(('What is `np.arange(2, 10, 3)`?', 'Apa hasil `np.arange(2, 10, 3)`?'),
      [('`[2 5 8]`', '`[2 5 8]`'), ('`[2 5 8 11]`', '`[2 5 8 11]`'), ('`[2 3 4 5 6 7 8 9]`', '`[2 3 4 5 6 7 8 9]`')], 0,
      ('Like `range`, `arange` starts at 2, steps by 3 and stops before 10.', 'Seperti `range`, `arange` mulai dari 2, melangkah 3, dan berhenti sebelum 10.')),
    q(('An array has shape `(4, 5)`. How many elements does it hold?', 'Sebuah array ber-shape `(4, 5)`. Berapa banyak elemennya?'),
      [('9', '9'), ('20', '20'), ('45', '45')], 1,
      ('4 rows of 5 columns: 4 × 5 = 20, which is also `a.size`.', '4 baris dengan 5 kolom: 4 × 5 = 20, sama dengan `a.size`.')),
    q(('After `b = a[1:3]` and `b[0] = 0`, what happens to `a`?', 'Setelah `b = a[1:3]` lalu `b[0] = 0`, apa yang terjadi pada `a`?'),
      [('Nothing, `b` is a copy', 'Tidak ada, `b` adalah salinan'), ('`a[1]` becomes 0, because a slice is a view', '`a[1]` menjadi 0, karena slice adalah view'), ('An error', 'Error')], 1,
      ('NumPy slices share memory with the original. Use `.copy()` for an independent array.', 'Slice NumPy berbagi memori dengan aslinya. Pakai `.copy()` untuk array yang terpisah.')),
    q(('Which expression keeps the even numbers of an integer array `a`?', 'Ekspresi mana yang menyisakan bilangan genap dari array bilangan bulat `a`?'),
      [('`a[a % 2 == 0]`', '`a[a % 2 == 0]`'), ('`a[::2]`', '`a[::2]`'), ('`a.even()`', '`a.even()`')], 0,
      ('The comparison gives a boolean mask, one value per element; indexing with it keeps the Trues. `a[::2]` takes every second position, whatever the values.', 'Perbandingan menghasilkan mask boolean, satu nilai per elemen; mengindeks dengannya menyisakan yang True. `a[::2]` mengambil setiap posisi kedua, apa pun nilainya.')),
], [
    task(('Hot days', 'Hari panas'),
         (d('''
          The first line holds daily temperatures separated by spaces, the second line a threshold. Using a NumPy boolean mask, print how many days were **above** the threshold as `hot days: N`, then the hot temperatures in their original order separated by spaces, or `none` if there were none.
          '''), d('''
          Baris pertama berisi suhu harian dipisah spasi, baris kedua sebuah batas. Dengan mask boolean NumPy, cetak berapa hari yang **di atas** batas sebagai `hot days: N`, lalu suhu-suhu panas itu sesuai urutan aslinya dipisah spasi, atau `none` jika tidak ada.
          ''')),
         d('''
          import numpy as np

          temps = np.array(input().split(), dtype=int)
          limit = int(input())
          @TODO@
          '''),
         d('''
          import numpy as np

          temps = np.array(input().split(), dtype=int)
          limit = int(input())
          hot = temps[temps > limit]
          print(f"hot days: {hot.size}")
          print(" ".join(map(str, hot)) if hot.size else "none")
          '''),
         ['31 24 33 28 35 22\n30\n', '20 21 22\n25\n', '30 30 31\n30\n', '40\n39\n'],
         (d('''
          **Theory.** `temps > limit` compares every element at once and gives an array of True and False. Indexing with that mask keeps exactly the elements where it is True, in their original order.

          **Practice.** "Above" means `>`, so a day equal to the threshold is not hot. `hot.size` counts the kept elements, and an empty result needs its own branch for `none`.
          '''), d('''
          **Teori.** `temps > limit` membandingkan semua elemen sekaligus dan menghasilkan array berisi True dan False. Mengindeks dengan mask itu menyisakan tepat elemen yang True, sesuai urutan aslinya.

          **Praktik.** "Di atas" berarti `>`, jadi hari yang sama dengan batas tidak termasuk panas. `hot.size` menghitung elemen yang tersisa, dan hasil kosong perlu cabang sendiri untuk `none`.
          '''))),
    task(('Find the maximum in a grid', 'Cari nilai terbesar di grid'),
         (d('''
          The first line holds two numbers, rows and columns. Then come that many rows of whole numbers. Print `shape R C`, then the second column (column index 1) separated by spaces, then `max V at row I col J` for the largest value (the first one in reading order if it appears more than once).
          '''), d('''
          Baris pertama berisi dua angka, banyak baris dan kolom. Lalu datang baris-baris bilangan bulat sebanyak itu. Cetak `shape R C`, lalu kolom kedua (indeks kolom 1) dipisah spasi, lalu `max V at row I col J` untuk nilai terbesar (yang pertama dalam urutan baca jika muncul lebih dari sekali).
          ''')),
         d('''
          import numpy as np

          r, c = map(int, input().split())
          grid = np.array([input().split() for _ in range(r)], dtype=int)
          @TODO@
          '''),
         d('''
          import numpy as np

          r, c = map(int, input().split())
          grid = np.array([input().split() for _ in range(r)], dtype=int)
          print("shape", *grid.shape)
          print(" ".join(map(str, grid[:, 1])))
          i, j = np.unravel_index(grid.argmax(), grid.shape)
          print(f"max {grid[i, j]} at row {i} col {j}")
          '''),
         ['2 3\n80 92 75\n68 85 90\n', '3 2\n1 2\n3 4\n5 6\n', '2 2\n7 7\n1 7\n'],
         (d('''
          **Theory.** A list of rows becomes a 2-D array whose `shape` is (rows, columns). `grid[:, 1]` takes column 1 from every row. `argmax` returns the position in the flattened array, and `np.unravel_index` turns it back into (row, column).

          **Practice.** `argmax` returns the first largest value in reading order, which is exactly the tie rule asked for. `print("shape", *grid.shape)` unpacks the tuple so the numbers are printed with spaces.
          '''), d('''
          **Teori.** List berisi baris-baris menjadi array 2-D dengan `shape` (baris, kolom). `grid[:, 1]` mengambil kolom 1 dari setiap baris. `argmax` mengembalikan posisi di array yang diratakan, dan `np.unravel_index` mengubahnya kembali menjadi (baris, kolom).

          **Praktik.** `argmax` mengembalikan nilai terbesar pertama dalam urutan baca, tepat seperti aturan yang diminta. `print("shape", *grid.shape)` membongkar tuple sehingga angkanya tercetak dengan spasi.
          '''))),
])

# ---------------------------------------------------------------- 29 NumPy maths
exam(29, 'numpy-math', ('Exam: Calculating with NumPy', 'Ujian: Berhitung dengan NumPy'), [
    q(('For a `(3, 4)` array `a`, what shape is `a.mean(axis=1)`?', 'Untuk array `a` ber-shape `(3, 4)`, apa shape `a.mean(axis=1)`?'),
      [('`(3,)`', '`(3,)`'), ('`(4,)`', '`(4,)`'), ('`(3, 4)`', '`(3, 4)`')], 0,
      ('The named axis disappears: averaging across the 4 columns leaves one value per row.', 'Axis yang disebut akan hilang: merata-ratakan 4 kolom menyisakan satu nilai per baris.')),
    q(('Which pair of shapes can be broadcast together?', 'Pasangan shape mana yang bisa di-broadcast bersama?'),
      [('`(4, 3)` and `(4,)`', '`(4, 3)` dan `(4,)`'), ('`(4, 3)` and `(3,)`', '`(4, 3)` dan `(3,)`'), ('`(4, 3)` and `(2, 3)`', '`(4, 3)` dan `(2, 3)`')], 1,
      ('Lined up from the right, 3 matches 3 and the missing dimension counts as 1. `(4,)` would meet 3, and 2 and 4 differ.', 'Disejajarkan dari kanan, 3 cocok dengan 3 dan dimensi yang tidak ada dianggap 1. `(4,)` akan bertemu 3, dan 2 serta 4 berbeda.')),
    q(('What is the difference between `A * B` and `A @ B`?', 'Apa beda `A * B` dan `A @ B`?'),
      [('None', 'Tidak ada'), ('`*` multiplies element by element, `@` is the matrix product', '`*` mengalikan per elemen, `@` adalah perkalian matriks'), ('`@` is faster', '`@` lebih cepat')], 1,
      ('The matrix product combines rows of A with columns of B; `*` pairs elements in the same position.', 'Perkalian matriks menggabungkan baris A dengan kolom B; `*` memasangkan elemen di posisi yang sama.')),
    q(('Why write vectorised code instead of a Python loop over an array?', 'Mengapa menulis kode vektor daripada loop Python di atas array?'),
      [('It runs in compiled code and reads like the formula', 'Kode itu berjalan di kode terkompilasi dan terbaca seperti rumusnya'), ('Loops do not work on arrays', 'Loop tidak bisa dipakai untuk array'), ('It uses less precise numbers', 'Kode itu memakai angka yang kurang presisi')], 0,
      ('A loop works element by element in Python; one array expression hands the whole job to fast compiled code.', 'Loop bekerja elemen demi elemen di Python; satu ekspresi array menyerahkan seluruh pekerjaan ke kode terkompilasi yang cepat.')),
], [
    task(('Averages per test', 'Rata-rata per tes'),
         (d('''
          The first line holds the number of students. Each following line holds one student's three test scores. Print the average of each test (column), rounded to one decimal, separated by spaces. Then print `best student: I`, the index (from 0) of the student with the highest average; the first one if two are equal.
          '''), d('''
          Baris pertama berisi banyak siswa. Setiap baris berikutnya berisi tiga nilai tes satu siswa. Cetak rata-rata tiap tes (kolom), dibulatkan satu desimal, dipisah spasi. Lalu cetak `best student: I`, yaitu indeks (mulai 0) siswa dengan rata-rata tertinggi; yang pertama jika ada yang sama.
          ''')),
         d('''
          import numpy as np

          n = int(input())
          scores = np.array([input().split() for _ in range(n)], dtype=float)
          @TODO@
          '''),
         d('''
          import numpy as np

          n = int(input())
          scores = np.array([input().split() for _ in range(n)], dtype=float)
          print(" ".join(f"{m:.1f}" for m in scores.mean(axis=0)))
          print("best student:", scores.mean(axis=1).argmax())
          '''),
         ['3\n80 92 75\n68 85 90\n95 70 88\n', '1\n50 60 70\n', '2\n70 80 90\n90 80 70\n'],
         (d('''
          **Theory.** `axis=0` averages down the rows and gives one value per test; `axis=1` averages across and gives one value per student. `argmax` gives the position of the largest value, and the first one on a tie.

          **Practice.** Read the scores as floats so the averages are exact, and format each with `f"{m:.1f}"`, so every average shows exactly one decimal, `80.0` included.
          '''), d('''
          **Teori.** `axis=0` merata-ratakan ke bawah dan memberi satu nilai per tes; `axis=1` merata-ratakan ke samping dan memberi satu nilai per siswa. `argmax` memberi posisi nilai terbesar, dan yang pertama jika sama.

          **Praktik.** Baca nilai sebagai float supaya rata-ratanya tepat, dan format masing-masing dengan `f"{m:.1f}"`, sehingga setiap rata-rata tampil dengan tepat satu desimal, termasuk `80.0`.
          '''))),
    task(('Scale to 0 to 1', 'Skala ke 0 sampai 1'),
         (d('''
          Read numbers on one line. Scale them so the smallest becomes 0 and the largest becomes 1 (min-max scaling: `(x - min) / (max - min)`), with one expression on the whole array, and print them rounded to two decimals, separated by spaces. If all numbers are equal, print 0.00 for each.
          '''), d('''
          Baca angka-angka di satu baris. Skalakan sehingga yang terkecil menjadi 0 dan yang terbesar menjadi 1 (min-max scaling: `(x - min) / (max - min)`), dengan satu ekspresi untuk seluruh array, lalu cetak dibulatkan dua desimal, dipisah spasi. Jika semua angka sama, cetak 0.00 untuk masing-masing.
          ''')),
         d('''
          import numpy as np

          x = np.array(input().split(), dtype=float)
          @TODO@
          '''),
         d('''
          import numpy as np

          x = np.array(input().split(), dtype=float)
          span = x.max() - x.min()
          scaled = (x - x.min()) / span if span else np.zeros_like(x)
          print(" ".join(f"{v:.2f}" for v in scaled))
          '''),
         ['10 20 15 30\n', '5 5 5\n', '-2 0 2\n', '3.5\n'],
         (d('''
          **Theory.** Subtracting a single number from an array broadcasts it to every element, and so does dividing. One line scales the whole array, which is exactly how features are prepared for machine learning.

          **Practice.** When every value is the same, `max - min` is 0 and dividing would give `nan`. Check the span first and return zeros instead.
          '''), d('''
          **Teori.** Mengurangi array dengan satu angka akan mem-broadcast angka itu ke setiap elemen, begitu juga pembagian. Satu baris menskalakan seluruh array, persis cara fitur disiapkan untuk machine learning.

          **Praktik.** Jika semua nilai sama, `max - min` bernilai 0 dan pembagian akan menghasilkan `nan`. Periksa rentangnya dulu dan kembalikan nol sebagai gantinya.
          '''))),
])

# ---------------------------------------------------------------- 30 pandas DataFrames
exam(30, 'pandas-dataframes', ('Exam: pandas: tables of data', 'Ujian: pandas: tabel data'), [
    q(('What does `df["score"]` return?', 'Apa yang dikembalikan `df["score"]`?'),
      [('A Series', 'Sebuah Series'), ('A DataFrame', 'Sebuah DataFrame'), ('A list', 'Sebuah list')], 0,
      ('One column name gives a Series; a list of names, `df[["score"]]`, gives a DataFrame.', 'Satu nama kolom menghasilkan Series; list nama, `df[["score"]]`, menghasilkan DataFrame.')),
    q(('Which selects the first row whatever its label?', 'Mana yang memilih baris pertama apa pun labelnya?'),
      [('`df.loc[0]`', '`df.loc[0]`'), ('`df.iloc[0]`', '`df.iloc[0]`'), ('`df[0]`', '`df[0]`')], 1,
      ('`iloc` works by position. `loc[0]` looks for the label 0, which only exists with the default index.', '`iloc` bekerja berdasarkan posisi. `loc[0]` mencari label 0, yang hanya ada pada index bawaan.')),
    q(('How do you sort rows by `score`, highest first?', 'Bagaimana mengurutkan baris menurut `score`, tertinggi dulu?'),
      [('`df.sort_values("score", ascending=False)`', '`df.sort_values("score", ascending=False)`'), ('`df.sort("score")`', '`df.sort("score")`'), ('`sorted(df)`', '`sorted(df)`')], 0,
      ('`sort_values` sorts by one or more columns; `ascending=False` reverses the order.', '`sort_values` mengurutkan berdasarkan satu kolom atau lebih; `ascending=False` membalik urutannya.')),
    q(('What does `pd.read_csv` do with each column?', 'Apa yang dilakukan `pd.read_csv` pada setiap kolom?'),
      [('Keeps everything as text', 'Menyimpan semuanya sebagai teks'), ('Guesses a type such as int, float or text', 'Menebak tipenya, seperti int, float, atau teks'), ('Drops columns with text', 'Membuang kolom berisi teks')], 1,
      ('It infers a type per column, which is why checking `dtypes` after reading is a good habit.', 'Fungsi itu menebak tipe tiap kolom, karena itu memeriksa `dtypes` setelah membaca adalah kebiasaan yang baik.')),
], [
    task(('Who passed', 'Siapa yang lulus'),
         (d('''
          The input is a CSV with a header `name,city,score`. Read it with `pd.read_csv(sys.stdin)`. Print the students with a score of at least 70, one per line as `name score`, sorted by score from high to low and, for equal scores, by name. Then print `passed N of M`.
          '''), d('''
          Inputnya adalah CSV dengan header `name,city,score`. Baca dengan `pd.read_csv(sys.stdin)`. Cetak siswa dengan nilai minimal 70, satu per baris sebagai `name score`, diurutkan dari nilai tertinggi ke terendah dan, untuk nilai yang sama, menurut nama. Lalu cetak `passed N of M`.
          ''')),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          ok = df[df["score"] >= 70].sort_values(["score", "name"], ascending=[False, True])
          for row in ok.itertuples():
              print(row.name, row.score)
          print(f"passed {len(ok)} of {len(df)}")
          '''),
         ['name,city,score\nAna,Jakarta,82\nBudi,Bandung,64\nCici,Medan,91\nDedi,Jakarta,70\n',
          'name,city,score\nzed,A,75\namy,B,75\nbob,C,40\n', 'name,city,score\nx,A,10\n'],
         (d('''
          **Theory.** A condition on a column gives a boolean mask over the rows, and indexing with it keeps the matching rows. `sort_values` with a list of columns and a list for `ascending` sorts by score descending and then by name ascending.

          **Practice.** "At least 70" means `>=`. `itertuples` gives one row at a time with the columns as attributes, which is convenient for printing; `len` of a DataFrame is its number of rows.
          '''), d('''
          **Teori.** Kondisi pada sebuah kolom menghasilkan mask boolean untuk baris-barisnya, dan mengindeks dengannya menyisakan baris yang cocok. `sort_values` dengan list kolom dan list untuk `ascending` mengurutkan nilai menurun lalu nama menaik.

          **Praktik.** "Minimal 70" berarti `>=`. `itertuples` memberi satu baris setiap kali dengan kolom sebagai atribut, praktis untuk mencetak; `len` sebuah DataFrame adalah banyak barisnya.
          '''))),
    task(('Biggest order line', 'Baris pesanan terbesar'),
         (d('''
          The input is a CSV with a header `product,qty,price`. Add a column `total = qty * price`. Print `revenue R` (the sum of all totals), then `largest P T` for the line with the largest total (the first one if equal), then `lines over 20000: N`.
          '''), d('''
          Inputnya adalah CSV dengan header `product,qty,price`. Tambahkan kolom `total = qty * price`. Cetak `revenue R` (jumlah semua total), lalu `largest P T` untuk baris dengan total terbesar (yang pertama jika sama), lalu `lines over 20000: N`.
          ''')),
         d('''
          import sys
          import pandas as pd

          sales = pd.read_csv(sys.stdin)
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd

          sales = pd.read_csv(sys.stdin)
          sales["total"] = sales["qty"] * sales["price"]
          print("revenue", sales["total"].sum())
          top = sales.loc[sales["total"].idxmax()]
          print("largest", top["product"], top["total"])
          print("lines over 20000:", (sales["total"] > 20000).sum())
          '''),
         ['product,qty,price\ntea,2,5000\ncoffee,3,8000\ncake,1,18000\n', 'product,qty,price\nbook,1,50000\npen,10,5000\n', 'product,qty,price\nx,1,1\n'],
         (d('''
          **Theory.** Column arithmetic works on all rows at once, and assigning to a new name adds the column. `idxmax` returns the label of the largest value, and `loc` fetches that row.

          **Practice.** Summing a boolean Series counts the Trues, a short way to count rows that meet a condition. `idxmax` keeps the first row on a tie.
          '''), d('''
          **Teori.** Aritmetika kolom bekerja pada semua baris sekaligus, dan menetapkan nilai ke nama baru menambah kolom. `idxmax` mengembalikan label nilai terbesar, dan `loc` mengambil baris itu.

          **Praktik.** Menjumlahkan Series boolean menghitung banyak True, cara singkat menghitung baris yang memenuhi syarat. `idxmax` mempertahankan baris pertama jika sama.
          '''))),
])

# ---------------------------------------------------------------- 31 cleaning and summarising
exam(31, 'pandas-analysis', ('Exam: Cleaning and summarising data', 'Ujian: Membersihkan dan merangkum data'), [
    q(('What does `df.dropna()` do by default?', 'Apa yang dilakukan `df.dropna()` secara bawaan?'),
      [('Removes every row that has at least one missing value', 'Menghapus setiap baris yang punya minimal satu nilai kosong'), ('Fills missing values with 0', 'Mengisi nilai kosong dengan 0'), ('Removes empty columns only', 'Hanya menghapus kolom kosong')], 0,
      ('It drops rows with any NaN. `subset=[...]` limits the check to some columns.', 'Fungsi itu membuang baris yang berisi NaN apa pun. `subset=[...]` membatasi pemeriksaan ke beberapa kolom.')),
    q(('A price column was read as text. What does `pd.to_numeric(col, errors="coerce")` do with a cell saying `free`?', 'Kolom harga terbaca sebagai teks. Apa yang dilakukan `pd.to_numeric(col, errors="coerce")` pada sel berisi `free`?'),
      [('Raises an error', 'Memunculkan error'), ('Turns it into NaN', 'Mengubahnya menjadi NaN'), ('Turns it into 0', 'Mengubahnya menjadi 0')], 1,
      ('Coercing makes unreadable cells NaN, so you can find and handle them on purpose.', 'Coerce membuat sel yang tak terbaca menjadi NaN, sehingga kamu bisa menemukan dan menanganinya dengan sengaja.')),
    q(('What does `df["city"].value_counts()` return?', 'Apa yang dikembalikan `df["city"].value_counts()`?'),
      [('The number of different cities', 'Banyak kota yang berbeda'), ('How often each city appears, most common first', 'Seberapa sering setiap kota muncul, yang terbanyak dulu'), ('The cities in alphabetical order', 'Kota-kota menurut abjad')], 1,
      ('It counts each value and sorts from most to least common. `nunique()` would give the number of different values.', 'Fungsi itu menghitung setiap nilai dan mengurutkan dari yang terbanyak. `nunique()` akan memberi banyak nilai yang berbeda.')),
    q(('Why check for NaN after `merge(..., how="left")`?', 'Mengapa memeriksa NaN setelah `merge(..., how="left")`?'),
      [('A left join keeps unmatched rows with NaN in the other columns', 'Left join mempertahankan baris tanpa pasangan dengan NaN di kolom lainnya'), ('Merging always creates NaN', 'Merge selalu membuat NaN'), ('It is not needed', 'Tidak perlu')], 0,
      ('Rows without a match get NaN, and later `groupby` silently leaves them out.', 'Baris tanpa pasangan mendapat NaN, dan `groupby` berikutnya diam-diam melewatkannya.')),
], [
    task(('Fill the missing ages', 'Isi umur yang kosong'),
         (d('''
          The input is a CSV with a header `name,age`; some ages are empty. Replace each missing age with the median of the known ages, then print every row as `name age` with the age as a whole number (round the median half to even, as Python's `round` does). Finish with `filled N`, the number of ages you filled in.
          '''), d('''
          Inputnya adalah CSV dengan header `name,age`; sebagian umur kosong. Ganti setiap umur yang kosong dengan median dari umur yang diketahui, lalu cetak setiap baris sebagai `name age` dengan umur berupa bilangan bulat (bulatkan median dengan cara `round` Python, setengah ke genap). Akhiri dengan `filled N`, banyak umur yang kamu isi.
          ''')),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          missing = df["age"].isna().sum()
          df["age"] = df["age"].fillna(df["age"].median())
          for row in df.itertuples():
              print(row.name, round(row.age))
          print("filled", missing)
          '''),
         ['name,age\nAna,31\nBudi,\nCici,25\nDedi,40\n', 'name,age\nx,20\ny,30\nz,\n', 'name,age\na,5\nb,7\n'],
         (d('''
          **Theory.** `isna()` marks missing cells and summing counts them; do it before filling, or the count is gone. `fillna(median)` replaces only the missing values. The median is a safer fill than the mean when a few ages are extreme.

          **Practice.** A column with a missing value is read as floats, so ages print as `31.0` unless you round them. Count first, fill second, print last.
          '''), d('''
          **Teori.** `isna()` menandai sel kosong dan menjumlahkannya menghitung banyaknya; lakukan sebelum mengisi, kalau tidak hitungannya hilang. `fillna(median)` hanya mengganti nilai yang kosong. Median lebih aman daripada rata-rata jika ada beberapa umur yang ekstrem.

          **Praktik.** Kolom yang berisi nilai kosong terbaca sebagai float, jadi umur tercetak `31.0` kecuali dibulatkan. Hitung dulu, isi kemudian, cetak terakhir.
          '''))),
    task(('Totals per region', 'Total per region'),
         (d('''
          The input is a CSV with a header `region,amount`. Print one line per region as `region total`, sorted by total from high to low (by name if equal). Then print `top share: P%`, the top region's share of the grand total, rounded to a whole percent.
          '''), d('''
          Inputnya adalah CSV dengan header `region,amount`. Cetak satu baris per region sebagai `region total`, diurutkan dari total tertinggi ke terendah (menurut nama jika sama). Lalu cetak `top share: P%`, bagian region teratas dari total keseluruhan, dibulatkan ke persen bulat.
          ''')),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          totals = df.groupby("region")["amount"].sum().reset_index()
          totals = totals.sort_values(["amount", "region"], ascending=[False, True])
          for row in totals.itertuples():
              print(row.region, row.amount)
          share = totals["amount"].iloc[0] / totals["amount"].sum() * 100
          print(f"top share: {share:.0f}%")
          '''),
         ['region,amount\nnorth,10\nsouth,8\nnorth,24\nsouth,25\nnorth,18\n', 'region,amount\nb,5\na,5\n', 'region,amount\nwest,100\n'],
         (d('''
          **Theory.** `groupby("region")["amount"].sum()` splits the rows by region and adds up each group. `reset_index()` turns the result back into a table with a `region` column, which makes sorting by two columns easy.

          **Practice.** Sort by total descending and then by name ascending to make ties predictable. After sorting, the top region is the first row, `iloc[0]`.
          '''), d('''
          **Teori.** `groupby("region")["amount"].sum()` memisahkan baris per region dan menjumlahkan setiap grup. `reset_index()` mengubah hasilnya kembali menjadi tabel dengan kolom `region`, sehingga mengurutkan dengan dua kolom menjadi mudah.

          **Praktik.** Urutkan total menurun lalu nama menaik agar hasil yang sama bisa ditebak. Setelah diurutkan, region teratas adalah baris pertama, `iloc[0]`.
          '''))),
])

# ---------------------------------------------------------------- 32 matplotlib
exam(32, 'matplotlib', ('Exam: Charts with matplotlib', 'Ujian: Grafik dengan matplotlib'), [
    q(('You want to see whether delivery time depends on distance. Which chart?', 'Kamu ingin melihat apakah waktu antar bergantung pada jarak. Grafik apa?'),
      [('A scatter plot', 'Scatter plot'), ('A pie chart', 'Pie chart'), ('A histogram of times', 'Histogram waktu')], 0,
      ('One number on each axis and one dot per delivery shows whether the two move together.', 'Satu angka di setiap sumbu dan satu titik per pengiriman memperlihatkan apakah keduanya bergerak bersama.')),
    q(('What does `plt.hist(values, bins=10)` draw?', 'Apa yang digambar `plt.hist(values, bins=10)`?'),
      [('Ten bars, each counting the values in one range', 'Sepuluh batang, masing-masing menghitung nilai dalam satu rentang'), ('The first ten values', 'Sepuluh nilai pertama'), ('A line through ten points', 'Garis melalui sepuluh titik')], 0,
      ('The range of the values is cut into 10 equal bins and each bar is the count in one bin.', 'Rentang nilai dipotong menjadi 10 bin yang sama besar dan setiap batang adalah jumlah di satu bin.')),
    q(('Which line gives a chart its title in the object style?', 'Baris mana yang memberi judul grafik dalam gaya objek?'),
      [('`ax.set_title("Sales")`', '`ax.set_title("Sales")`'), ('`ax.title = "Sales"`', '`ax.title = "Sales"`'), ('`plt.figure("Sales")`', '`plt.figure("Sales")`')], 0,
      ('Axes objects use `set_` methods: `set_title`, `set_xlabel`, `set_ylabel`.', 'Objek axes memakai method `set_`: `set_title`, `set_xlabel`, `set_ylabel`.')),
    q(('Why label the axes of every chart?', 'Mengapa memberi label sumbu di setiap grafik?'),
      [('Without labels the reader has to guess what and which units are shown', 'Tanpa label pembaca harus menebak apa dan satuan apa yang ditampilkan'), ('matplotlib requires it', 'matplotlib mewajibkannya'), ('It makes the chart faster', 'Supaya grafiknya lebih cepat')], 0,
      ('A chart is for a reader; the labels say what the numbers mean.', 'Grafik dibuat untuk pembaca; labelnya menjelaskan arti angka-angkanya.')),
], [
    task(('Histogram counts', 'Hitungan histogram'),
         (d('''
          The first line holds numbers, the second line the number of bins `k`. Draw a histogram of the numbers with `k` bins, and print the count in each bin, separated by spaces, using `np.histogram` with the same bins. The chart is for you; the tests check the counts.
          '''), d('''
          Baris pertama berisi angka-angka, baris kedua banyak bin `k`. Gambar histogram angka-angka itu dengan `k` bin, dan cetak jumlah di setiap bin, dipisah spasi, memakai `np.histogram` dengan bin yang sama. Grafiknya untukmu; tesnya memeriksa hitungannya.
          ''')),
         d('''
          import numpy as np
          import matplotlib.pyplot as plt

          values = np.array(input().split(), dtype=float)
          k = int(input())
          @TODO@
          '''),
         d('''
          import numpy as np
          import matplotlib.pyplot as plt

          values = np.array(input().split(), dtype=float)
          k = int(input())
          counts, edges = np.histogram(values, bins=k)
          plt.hist(values, bins=k)
          plt.title("Histogram")
          print(" ".join(map(str, counts)))
          '''),
         ['1 2 2 3 3 3 4 4 5\n4\n', '10 20 30 40\n2\n', '5 5 5 5\n3\n'],
         (d('''
          **Theory.** A histogram cuts the range from the smallest to the largest value into equal bins and counts the values in each. `np.histogram` returns those counts and the bin edges; `plt.hist` draws the same thing.

          **Practice.** The last bin includes its right edge, so the largest value is counted. When all values are equal NumPy builds a small range around them; just trust `np.histogram` rather than computing bins by hand.
          '''), d('''
          **Teori.** Histogram memotong rentang dari nilai terkecil sampai terbesar menjadi bin yang sama besar dan menghitung nilai di setiap bin. `np.histogram` mengembalikan hitungan itu dan tepi-tepi bin; `plt.hist` menggambar hal yang sama.

          **Praktik.** Bin terakhir mencakup tepi kanannya, jadi nilai terbesar ikut terhitung. Jika semua nilai sama, NumPy membuat rentang kecil di sekitarnya; percayakan saja pada `np.histogram` daripada menghitung bin sendiri.
          '''))),
    task(('Biggest rise', 'Kenaikan terbesar'),
         (d('''
          The input is a CSV with a header `month,value`. Draw a line chart of value per month with a title. Print `biggest rise: MONTH +N`, the month whose value rose most compared with the month before (the first one if equal), or `no rise` if no month rose.
          '''), d('''
          Inputnya adalah CSV dengan header `month,value`. Gambar grafik garis nilai per bulan dengan judul. Cetak `biggest rise: MONTH +N`, bulan yang nilainya paling naik dibanding bulan sebelumnya (yang pertama jika sama), atau `no rise` jika tidak ada bulan yang naik.
          ''')),
         d('''
          import sys
          import pandas as pd
          import matplotlib.pyplot as plt

          df = pd.read_csv(sys.stdin)
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd
          import matplotlib.pyplot as plt

          df = pd.read_csv(sys.stdin)
          plt.plot(df["month"], df["value"], marker="o")
          plt.title("Value per month")
          change = df["value"].diff()
          if change.max() > 0:
              i = change.idxmax()
              print(f"biggest rise: {df.loc[i, 'month']} +{int(change[i])}")
          else:
              print("no rise")
          '''),
         ['month,value\nJan,120\nFeb,135\nMar,160\nApr,150\nMay,190\n', 'month,value\nJan,50\nFeb,40\nMar,30\n', 'month,value\nA,1\nB,6\nC,11\n'],
         (d('''
          **Theory.** `diff()` subtracts each value from the one before it; the first row has no previous value and becomes NaN. The largest difference is the biggest rise, and `idxmax` finds its row (skipping NaN).

          **Practice.** If no difference is positive there was no rise at all, so check `change.max() > 0` before using `idxmax`. The difference is a float because of the NaN, so convert it with `int` for printing.
          '''), d('''
          **Teori.** `diff()` mengurangi setiap nilai dengan nilai sebelumnya; baris pertama tidak punya nilai sebelumnya dan menjadi NaN. Selisih terbesar adalah kenaikan terbesar, dan `idxmax` menemukan barisnya (melewati NaN).

          **Praktik.** Jika tidak ada selisih yang positif, berarti tidak ada kenaikan sama sekali, jadi periksa `change.max() > 0` sebelum memakai `idxmax`. Selisihnya bertipe float karena ada NaN, jadi ubah dengan `int` untuk dicetak.
          '''))),
])

# ---------------------------------------------------------------- 33 data project
exam(33, 'data-project', ('Exam: From data to an answer', 'Ujian: Dari data menjadi jawaban'), [
    q(('What comes first in an analysis?', 'Apa yang datang pertama dalam sebuah analisis?'),
      [('A question the data should answer', 'Pertanyaan yang harus dijawab data'), ('A machine learning model', 'Model machine learning'), ('A chart', 'Grafik')], 0,
      ('The question decides what to load, how to clean it and what to summarise.', 'Pertanyaan menentukan apa yang dimuat, bagaimana membersihkannya, dan apa yang dirangkum.')),
    q(('When is filling a missing value reasonable?', 'Kapan mengisi nilai kosong masuk akal?'),
      [('When the true value is known from elsewhere, such as a fixed price', 'Ketika nilai sebenarnya diketahui dari tempat lain, misalnya harga tetap'), ('Always, with 0', 'Selalu, dengan 0'), ('Never', 'Tidak pernah')], 0,
      ('Filling is fine when you know the value; guessing the very thing you measure distorts the answer.', 'Mengisi wajar jika kamu tahu nilainya; menebak hal yang justru diukur akan merusak jawabannya.')),
    q(('One week of data shows Saturday as the busiest day. What is the honest conclusion?', 'Data satu minggu menunjukkan Sabtu sebagai hari tersibuk. Apa kesimpulan yang jujur?'),
      [('Saturday looks busiest; check again with more weeks', 'Sabtu tampak paling sibuk; periksa lagi dengan lebih banyak minggu'), ('Saturday is always the busiest', 'Sabtu selalu paling sibuk'), ('The data is useless', 'Datanya tidak berguna')], 0,
      ('A short period can make chance look like a pattern; say what the data shows and what it cannot.', 'Periode singkat bisa membuat kebetulan tampak seperti pola; katakan apa yang ditunjukkan data dan apa yang tidak.')),
    q(('What does ml-atlas, the next step after this track, add?', 'Apa yang ditambahkan ml-atlas, langkah setelah track ini?'),
      [('Letting the computer learn patterns from data: machine learning, deep learning and AI', 'Membuat komputer belajar pola dari data: machine learning, deep learning, dan AI'), ('More Python syntax', 'Lebih banyak sintaks Python'), ('Web design', 'Desain web')], 0,
      ('It builds on NumPy and the data habits from this track and teaches models that learn from data.', 'Situs itu dibangun di atas NumPy dan kebiasaan data dari track ini, dan mengajarkan model yang belajar dari data.')),
], [
    task(('Clean, then total', 'Bersihkan, lalu jumlahkan'),
         (d('''
          The input is a CSV with a header `product,qty`. Some quantities are not numbers. Turn `qty` into numbers with `pd.to_numeric(..., errors="coerce")`, drop the rows that could not be read, and print `rows kept N of M`. Then print the total quantity per product, one line per product as `product total`, in alphabetical order, with whole numbers.
          '''), d('''
          Inputnya adalah CSV dengan header `product,qty`. Sebagian jumlah bukan angka. Ubah `qty` menjadi angka dengan `pd.to_numeric(..., errors="coerce")`, buang baris yang tidak terbaca, lalu cetak `rows kept N of M`. Kemudian cetak total jumlah per produk, satu baris per produk sebagai `product total`, urut abjad, dengan bilangan bulat.
          ''')),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin)
          total_rows = len(df)
          df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
          df = df.dropna(subset=["qty"])
          print(f"rows kept {len(df)} of {total_rows}")
          for product, qty in df.groupby("product")["qty"].sum().items():
              print(product, int(qty))
          '''),
         ['product,qty\ncoffee,12\ntea,7\ncoffee,five\ncake,4\ntea,11\n', 'product,qty\nx,?\ny,2\n', 'product,qty\nb,1\na,2\nb,3\n'],
         (d('''
          **Theory.** Coercing turns unreadable text into NaN, and `dropna(subset=["qty"])` removes exactly those rows. `groupby` sorts its groups by key, so the products come out in alphabetical order without an extra sort.

          **Practice.** Count the rows before dropping, or the "of M" part is lost. After coercing, the column is float, so print the totals with `int`.
          '''), d('''
          **Teori.** Coerce mengubah teks yang tak terbaca menjadi NaN, dan `dropna(subset=["qty"])` menghapus tepat baris-baris itu. `groupby` mengurutkan grupnya menurut kunci, jadi produk keluar urut abjad tanpa pengurutan tambahan.

          **Praktik.** Hitung baris sebelum membuang, kalau tidak bagian "of M" hilang. Setelah coerce, kolomnya bertipe float, jadi cetak totalnya dengan `int`.
          '''))),
    task(('Busiest weekday', 'Hari tersibuk'),
         (d('''
          The input is a CSV with a header `date,amount` (dates like 2026-05-09). Print `busiest: DAY TOTAL`, the weekday name with the largest total amount (the first in alphabetical order if equal), and `days seen: N`, the number of different weekdays in the data.
          '''), d('''
          Inputnya adalah CSV dengan header `date,amount` (tanggal seperti 2026-05-09). Cetak `busiest: DAY TOTAL`, nama hari dengan total amount terbesar (yang pertama menurut abjad jika sama), dan `days seen: N`, banyak hari berbeda dalam data.
          ''')),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin, parse_dates=["date"])
          @TODO@
          '''),
         d('''
          import sys
          import pandas as pd

          df = pd.read_csv(sys.stdin, parse_dates=["date"])
          df["weekday"] = df["date"].dt.day_name()
          by_day = df.groupby("weekday")["amount"].sum()
          best = by_day.idxmax()
          print("busiest:", best, by_day[best])
          print("days seen:", by_day.size)
          '''),
         ['date,amount\n2026-05-08,215\n2026-05-09,362\n2026-05-10,176\n2026-05-16,100\n', 'date,amount\n2026-01-05,10\n2026-01-06,10\n', 'date,amount\n2026-03-01,5\n'],
         (d('''
          **Theory.** `parse_dates` reads the column as dates, and `.dt.day_name()` gives the weekday of each. Grouping by that name and summing gives one total per weekday; `idxmax` names the largest.

          **Practice.** Groups come out sorted by name, and `idxmax` keeps the first maximum, so a tie goes to the alphabetically first day, as asked. `by_day.size` is the number of groups.
          '''), d('''
          **Teori.** `parse_dates` membaca kolom sebagai tanggal, dan `.dt.day_name()` memberi nama hari masing-masing. Mengelompokkan menurut nama itu lalu menjumlahkan memberi satu total per hari; `idxmax` menyebut yang terbesar.

          **Praktik.** Grup keluar terurut menurut nama, dan `idxmax` mempertahankan maksimum pertama, jadi jika sama, yang dipilih adalah hari pertama menurut abjad, sesuai permintaan. `by_day.size` adalah banyak grup.
          '''))),
])

# ---------------------------------------------------------------- run solutions, write files
jobs = [dict(code=d(t['solution']), stdin=inp) for e in EXAMS for t in e['tasks'] for inp in t['inputs']]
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
        # the starter must run without crashing on the first input (it prints nothing useful)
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
            out += ['<!-- task -->', f"## {t['title'][li]}", '', t['statement'][li], '', '```python starter',
                    d(t['starter']).replace('@TODO@', TODO[loc]), '```', '', '```python solution', d(t['solution']), '```', '', '```tests']
            for n, (inp, o) in enumerate(zip(t['inputs'], t['outputs'])):
                if n:
                    out.append('---')
                out += ['in:', inp.rstrip('\n'), 'out:', o.rstrip('\n')]
            out += ['```', '', '<!-- explain -->', t['explain'][li], '<!-- /task -->', '']
        text = '\n'.join(out)
        assert '—' not in text
        open(f"content/python/exams/{e['num']}-{e['slug']}.{loc}.md", 'w').write(text)
print('wrote', len(EXAMS) * 2, 'exams,', len(jobs), 'tests')
