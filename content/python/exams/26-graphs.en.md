---
title: Exam: Graphs: BFS and DFS
---

<!-- quiz -->
1. How is a graph usually stored in Python?
   - [x] A dictionary from each node to a list of its neighbours
   - [ ] One long string
   - [ ] A sorted list of nodes
   > An adjacency list gives the neighbours of any node in O(1).
2. BFS from A in the graph A–B, A–C, B–D, C–D, D–E. How many edges is the shortest path to E?
   - [ ] 2
   - [x] 3
   - [ ] 4
   > A to B (or C), then D, then E: three edges.
3. What is DFS good for?
   - [x] Finding everything reachable, groups and cycles
   - [ ] The fewest edges between two nodes
   - [ ] Sorting the nodes
   > DFS goes deep first, so the first path it finds is not necessarily the shortest; for that, use BFS.
4. Roads have lengths in kilometres. Which algorithm finds the shortest distance?
   - [ ] BFS
   - [ ] DFS
   - [x] Dijkstra
   > BFS counts edges, not kilometres. Dijkstra uses a heap to always extend the nearest node first.
<!-- /quiz -->

<!-- task -->
## Fewest transfers

The first line holds the number of direct connections m, then m lines `A B` (each connection works both ways), then one line `START GOAL`. Print the route with the fewest connections as station names joined by ` -> `, or `no route`. When several routes are equally short, visit neighbours in the order their connections were listed.

```python starter
from collections import deque

m = int(input())
graph = {}
for _ in range(m):
    a, b = input().split()
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)
start, goal = input().split()
# your code here
```

```python solution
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
```

```tests
in:
6
Bogor Depok
Depok Manggarai
Manggarai Sudirman
Bogor Citayam
Citayam Manggarai
Sudirman Tanahabang
Bogor Tanahabang
out:
Bogor -> Depok -> Manggarai -> Sudirman -> Tanahabang
---
in:
2
A B
C D
A D
out:
no route
---
in:
1
X Y
X X
out:
X
---
in:
4
A B
A C
B D
C D
A D
out:
A -> B -> D
```

<!-- explain -->
**Theory.** BFS reaches every station first along the fewest connections, because it explores ring by ring with a queue. Remembering where each station was reached from lets you rebuild the route backwards from the goal.

**Practice.** Mark a station when it enters the queue (in `came_from`), not when it leaves, or it can be queued twice. Use `graph.get(node, [])` so a station with no connections does not raise `KeyError`.
<!-- /task -->

<!-- task -->
## Islands on a map

The first line holds the number of rows; each following row is a string of `#` (land) and `.` (water). Land cells that touch up, down, left or right belong to the same island. Print `islands: N` and then `largest: S`, the number of cells in the biggest island (0 if there is none).

```python starter
rows = int(input())
grid = [input() for _ in range(rows)]
# your code here
```

```python solution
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
```

```tests
in:
4
##..#
#...#
..#..
.###.
out:
islands: 3
largest: 4
---
in:
2
...
...
out:
islands: 0
largest: 0
---
in:
3
#.#
.#.
#.#
out:
islands: 5
largest: 1
---
in:
1
#####
out:
islands: 1
largest: 5
```

<!-- explain -->
**Theory.** A grid is a graph: each land cell is a node, and its land neighbours are its edges. Every DFS (or BFS) started from an unseen land cell explores exactly one island, so the number of searches is the number of islands.

**Practice.** An explicit stack avoids Python's recursion limit on big maps. Check the borders before indexing, and `max(sizes, default=0)` handles a map with no land.
<!-- /task -->
