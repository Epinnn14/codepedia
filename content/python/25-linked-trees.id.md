---
title: Linked list dan tree
level: dsa
minutes: 30
summary: Membangun struktur data dari objek-objek kecil yang saling menunjuk: linked list, binary tree, menelusuri tree dengan rekursi, dan binary search tree yang menemukan nilai dalam O(log n).
---

## Node yang saling menunjuk

List Python menyimpan itemnya berdampingan. Cara lain membangun koleksi adalah dari objek-objek kecil, **node**, yang masing-masing menyimpan nilai dan referensi ke node berikutnya. Rantai itu disebut **linked list**.

```python run
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# 3 -> 7 -> 9
head = Node(3, Node(7, Node(9)))

node = head
while node is not None:
    print(node.value)
    node = node.next
```
```output
3
7
9
```

Jalankan per langkah: variabel `node` bergerak di sepanjang rantai, dan nomor di samping objek menunjukkan bahwa `head` dan `node` awalnya menunjuk node yang sama.

## Menyisipkan tanpa menggeser

Menambah di depan linked list itu O(1): buat node baru yang menunjuk head lama. Menyisipkan di tengah hanya mengubah dua referensi, tidak ada yang bergeser. Harganya, mencapai item ke-i butuh i langkah, karena tidak ada indeks.

```python run
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ke_list(head):
    hasil = []
    while head:
        hasil.append(head.value)
        head = head.next
    return hasil

head = Node(7, Node(9))
head = Node(3, head)                 # tambah di depan
print(ke_list(head))

kedua = head.next
kedua.next = Node(8, kedua.next)     # sisipkan 8 setelah 7
print(ke_list(head))
```
```output
[3, 7, 9]
[3, 7, 8, 9]
```

Dalam Python sehari-hari kamu memakai `list` atau `deque`, tetapi struktur bertaut adalah cara kerja deque, sistem file, dan banyak soal wawancara, dan langsung membawa ke tree.

## Tree

**Tree** adalah node dengan beberapa anak, bukan satu next. Dalam **binary tree** setiap node punya paling banyak dua anak, `left` dan `right`. Tree secara alami rekursif: setiap anak adalah akar dari tree yang lebih kecil, jadi fungsi pada tree memanggil dirinya sendiri.

```python run
class Tree:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

#        8
#      /   \
#     3     10
#    / \      \
#   1   6      14
akar = Tree(8, Tree(3, Tree(1), Tree(6)), Tree(10, None, Tree(14)))

def ukuran(t):
    return 0 if t is None else 1 + ukuran(t.left) + ukuran(t.right)

def tinggi(t):
    return 0 if t is None else 1 + max(tinggi(t.left), tinggi(t.right))

def in_order(t):
    return [] if t is None else in_order(t.left) + [t.value] + in_order(t.right)

print("node:", ukuran(akar), " tinggi:", tinggi(akar))
print("in order:", in_order(akar))
```
```output
node: 6  tinggi: 3
in order: [1, 3, 6, 8, 10, 14]
```

`None` adalah tree kosong, tempat setiap rekursi berhenti. Jalankan `ukuran` per langkah untuk melihat call stack tumbuh menuruni sisi kiri lalu menyusut lagi.

## Binary search tree

Tree di atas adalah **binary search tree** (BST): semua yang ada di subtree kiri sebuah node lebih kecil, semua yang di subtree kanan lebih besar. Karena itulah menelusurinya secara in order menghasilkan angka terurut. Pencarian belok kiri atau kanan di setiap node, seperti binary search, jadi BST yang seimbang menemukan nilai dalam O(log n).

<!-- diagram: bst -->

```python run
class Tree:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

def sisipkan(t, value):
    if t is None:
        return Tree(value)
    if value < t.value:
        t.left = sisipkan(t.left, value)
    else:
        t.right = sisipkan(t.right, value)
    return t

def berisi(t, value):
    langkah = 0
    while t is not None:
        langkah += 1
        if value == t.value:
            return True, langkah
        t = t.left if value < t.value else t.right
    return False, langkah

akar = None
for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    akar = sisipkan(akar, v)
print(berisi(akar, 7))
print(berisi(akar, 5))
```
```output
(True, 4)
(False, 4)
```

Sisipkan angka-angka dalam urutan terurut dan "tree"-nya menjadi satu rantai panjang, O(n) lagi. Pustaka sungguhan memakai tree yang menyeimbangkan diri karena alasan ini; di Python, `dict`, `set`, dan `bisect` biasanya sudah mencukupi.

<!-- quiz -->
1. Berapa biaya menyisipkan di depan linked list?
   - [x] O(1): satu node baru yang menunjuk head lama
   - [ ] O(n): setiap node bergeser satu tempat
   - [ ] O(log n)
   > Tidak ada item yang bergeser; hanya satu referensi yang diatur.
2. Mengapa mencapai item ke-1000 di linked list lambat?
   - [ ] Node disimpan dalam urutan acak
   - [x] Tidak ada indeks; kamu mengikuti `next` sebanyak 999 kali
   - [ ] Python membatasi linked list
   > List melompat langsung ke posisi i; linked list harus berjalan ke sana.
3. Di binary search tree, di mana nilai-nilai yang lebih kecil dari sebuah node?
   - [x] Di subtree kirinya
   - [ ] Di subtree kanannya
   - [ ] Di mana saja
   > Kiri lebih kecil, kanan lebih besar, di setiap node.
4. Apa hasil penelusuran in order (kiri, node, kanan) pada BST?
   - [ ] Nilai-nilai sesuai urutan disisipkan
   - [x] Nilai-nilai dalam urutan terurut
   - [ ] Hanya daun-daunnya
   > Semua nilai yang lebih kecil lebih dulu, lalu node-nya, lalu yang lebih besar, di setiap tingkat.
<!-- /quiz -->
