---
title: Linked lists and trees
level: dsa
minutes: 30
summary: Building data structures out of small objects that point to each other: a linked list, a binary tree, walking a tree with recursion, and a binary search tree that finds values in O(log n).
---

## Nodes that point to each other

A Python list stores its items side by side. Another way to build a collection is out of small objects, **nodes**, where each node holds a value and a reference to the next node. That chain is a **linked list**.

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

Step through it: the variable `node` moves along the chain, and the numbers next to the objects show that `head` and `node` start out pointing at the same node.

## Inserting without shifting

Adding at the front of a linked list is O(1): make a new node that points at the old head. Inserting in the middle only changes two references, nothing moves. The price is that reaching item i takes i steps, because there is no index.

```python run
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out

head = Node(7, Node(9))
head = Node(3, head)                 # add at the front
print(to_list(head))

second = head.next
second.next = Node(8, second.next)   # insert 8 after 7
print(to_list(head))
```
```output
[3, 7, 9]
[3, 7, 8, 9]
```

In everyday Python you use `list` or `deque`, but linked structures are how deques, file systems and many interview questions work, and they lead straight to trees.

## Trees

A **tree** is a node with several children instead of one next. In a **binary tree** every node has at most two children, `left` and `right`. Trees are naturally recursive: each child is itself the root of a smaller tree, so functions on trees call themselves.

```python run
class Tree:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

#        8
#      /   \
#     3     10
#    / \      \
#   1   6      14
root = Tree(8, Tree(3, Tree(1), Tree(6)), Tree(10, None, Tree(14)))

def size(t):
    return 0 if t is None else 1 + size(t.left) + size(t.right)

def height(t):
    return 0 if t is None else 1 + max(height(t.left), height(t.right))

def in_order(t):
    return [] if t is None else in_order(t.left) + [t.value] + in_order(t.right)

print("nodes:", size(root), " height:", height(root))
print("in order:", in_order(root))
```
```output
nodes: 6  height: 3
in order: [1, 3, 6, 8, 10, 14]
```

`None` is the empty tree, which is where every recursion stops. Step through `size` to see the call stack grow down the left side and shrink again.

## Binary search trees

The tree above is a **binary search tree** (BST): everything in a node's left subtree is smaller, everything in the right subtree is larger. That is why visiting it in order gave sorted numbers. Searching goes left or right at each node, like binary search, so a balanced BST finds a value in O(log n).

<!-- diagram: bst -->

```python run
class Tree:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

def insert(t, value):
    if t is None:
        return Tree(value)
    if value < t.value:
        t.left = insert(t.left, value)
    else:
        t.right = insert(t.right, value)
    return t

def contains(t, value):
    steps = 0
    while t is not None:
        steps += 1
        if value == t.value:
            return True, steps
        t = t.left if value < t.value else t.right
    return False, steps

root = None
for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    root = insert(root, v)
print(contains(root, 7))
print(contains(root, 5))
```
```output
(True, 4)
(False, 4)
```

Insert the numbers in sorted order and the "tree" becomes one long chain, O(n) again. Real libraries use self-balancing trees for this reason; in Python, `dict`, `set` and `bisect` usually cover what you need.

<!-- quiz -->
1. What does inserting at the front of a linked list cost?
   - [x] O(1): one new node that points at the old head
   - [ ] O(n): every node moves one place
   - [ ] O(log n)
   > No items move; only one reference is set.
2. Why is reaching the 1000th item of a linked list slow?
   - [ ] Nodes are stored in random order
   - [x] There is no index; you follow `next` 999 times
   - [ ] Python limits linked lists
   > A list jumps to position i directly; a linked list has to walk there.
3. In a binary search tree, where are the values smaller than a node?
   - [x] In its left subtree
   - [ ] In its right subtree
   - [ ] Anywhere
   > Left is smaller, right is larger, at every node.
4. What does an in-order walk (left, node, right) of a BST produce?
   - [ ] The values in the order they were inserted
   - [x] The values in sorted order
   - [ ] Only the leaves
   > All smaller values come first, then the node, then the larger ones, at every level.
<!-- /quiz -->
