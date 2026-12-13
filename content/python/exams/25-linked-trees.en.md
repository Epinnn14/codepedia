---
title: Exam: Linked lists and trees
---

<!-- quiz -->
1. In `head = Node(1, Node(2, Node(3)))`, what is `head.next.next.value`?
   - [ ] 1
   - [ ] 2
   - [x] 3
   > Each `.next` moves one node along the chain: 1, then 2, then 3.
2. Which tree is a valid binary search tree?
   - [x] Root 5, left child 3, right child 8
   - [ ] Root 5, left child 8, right child 3
   - [ ] Root 5, left child 6, right child 9
   > Smaller values go left, larger values go right.
3. What is the height of a BST after inserting 1, 2, 3, 4, 5 in that order?
   - [ ] 3
   - [x] 5
   - [ ] 1
   > Each value is larger than all before it, so every node becomes the right child of the last: a chain of 5.
4. Where does a recursive function on a tree usually stop?
   - [x] At `None`, the empty tree
   - [ ] At the root
   - [ ] After 1000 calls
   > Every path down the tree ends in a missing child, and that is the base case.
<!-- /quiz -->

<!-- task -->
## Reverse a linked list

The first line holds numbers separated by spaces; the starter builds a linked list from them. Write `reverse(head)` that reverses the list by changing the `next` references (no Python lists inside it) and returns the new head. The starter prints the result, or `empty` for an empty line.

```python starter
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def reverse(head):
    # your code here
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
**Theory.** Reversing turns every arrow around. Walking the list once and flipping one `next` per node is O(n) time and O(1) extra memory.

**Practice.** Save `head.next` in `nxt` before overwriting it, or the rest of the list is lost. When the loop ends, `prev` points at the old last node, the new head.
<!-- /task -->

<!-- task -->
## Tree report

The first line holds distinct numbers; the starter inserts them in that order into a binary search tree (duplicates are ignored). Write the functions so the program prints `in order: ...` (the values left, node, right), `height: H` (an empty tree has height 0, one node has height 1) and `leaves: L` (nodes with no children).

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
    # your code here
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
**Theory.** Each function is the answer for the left subtree combined with the answer for the right subtree, and `None` is the base case. In order on a BST gives sorted values; inserting sorted values builds a chain whose height equals the number of nodes.

**Practice.** Check the leaf case (no left and no right) before recursing, otherwise every node counts as a leaf at the bottom.
<!-- /task -->
