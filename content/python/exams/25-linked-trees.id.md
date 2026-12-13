---
title: Ujian: Linked list dan tree
---

<!-- quiz -->
1. Pada `head = Node(1, Node(2, Node(3)))`, berapa `head.next.next.value`?
   - [ ] 1
   - [ ] 2
   - [x] 3
   > Setiap `.next` bergerak satu node di sepanjang rantai: 1, lalu 2, lalu 3.
2. Tree mana yang merupakan binary search tree yang sah?
   - [x] Akar 5, anak kiri 3, anak kanan 8
   - [ ] Akar 5, anak kiri 8, anak kanan 3
   - [ ] Akar 5, anak kiri 6, anak kanan 9
   > Nilai lebih kecil ke kiri, nilai lebih besar ke kanan.
3. Berapa tinggi BST setelah menyisipkan 1, 2, 3, 4, 5 dengan urutan itu?
   - [ ] 3
   - [x] 5
   - [ ] 1
   > Setiap nilai lebih besar dari semua sebelumnya, jadi setiap node menjadi anak kanan node terakhir: rantai sepanjang 5.
4. Di mana fungsi rekursif pada tree biasanya berhenti?
   - [x] Di `None`, tree kosong
   - [ ] Di akar
   - [ ] Setelah 1000 panggilan
   > Setiap jalur ke bawah tree berakhir di anak yang tidak ada, dan itulah base case-nya.
<!-- /quiz -->

<!-- task -->
## Membalik linked list

Baris pertama berisi angka-angka dipisah spasi; kode awal membangun linked list darinya. Tulis `reverse(head)` yang membalik list dengan mengubah referensi `next` (tanpa list Python di dalamnya) lalu mengembalikan head yang baru. Kode awal mencetak hasilnya, atau `empty` untuk baris kosong.

```python starter
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def reverse(head):
    # tulis kodemu di sini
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
```

```python solution
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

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
```

```tests
in:
1 2 3 4
out:
4 -> 3 -> 2 -> 1
---
in:
7
out:
7
---
in:
9 8
out:
8 -> 9
---
in:
5 5 9
out:
9 -> 5 -> 5
```

<!-- explain -->
**Teori.** Membalik berarti memutar setiap panah. Menelusuri list sekali dan membalik satu `next` per node itu O(n) waktu dan O(1) memori tambahan.

**Praktik.** Simpan `head.next` di `nxt` sebelum menimpanya, atau sisa list akan hilang. Ketika loop selesai, `prev` menunjuk node terakhir yang lama, yaitu head yang baru.
<!-- /task -->

<!-- task -->
## Laporan tree

Baris pertama berisi angka-angka; kode awal menyisipkannya dengan urutan itu ke binary search tree (duplikat diabaikan). Tulis fungsi-fungsinya agar program mencetak `in order: ...` (nilai kiri, node, kanan), `height: H` (tree kosong tingginya 0, satu node tingginya 1), dan `leaves: L` (node tanpa anak).

```python starter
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

def in_order(t):
    # tulis kodemu di sini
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
```

```python solution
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
```

```tests
in:
8 3 10 1 6 14 4 7 13
out:
in order: 1 3 4 6 7 8 10 13 14
height: 4
leaves: 4
---
in:
1 2 3 4 5
out:
in order: 1 2 3 4 5
height: 5
leaves: 1
---
in:
42
out:
in order: 42
height: 1
leaves: 1
---
in:
5 3 3 8 5
out:
in order: 3 5 8
height: 2
leaves: 2
```

<!-- explain -->
**Teori.** Setiap fungsi adalah jawaban untuk subtree kiri digabung dengan jawaban untuk subtree kanan, dan `None` adalah base case-nya. In order pada BST memberi nilai terurut; menyisipkan nilai terurut membangun rantai yang tingginya sama dengan banyaknya node.

**Praktik.** Periksa kasus daun (tanpa kiri dan tanpa kanan) sebelum rekursi, jika tidak setiap node terhitung sebagai daun di paling bawah.
<!-- /task -->
