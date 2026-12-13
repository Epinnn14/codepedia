---
title: Graphs: BFS and DFS
level: dsa
minutes: 30
summary: Graphs as dictionaries of neighbours, breadth-first search for the fewest steps between two places, depth-first search to explore everything reachable, and grids as graphs.
---

## A graph is things and connections

A **graph** has **nodes** (places, people, web pages) and **edges** between them (roads, friendships, links). In Python the usual way to store one is an **adjacency list**: a dictionary from each node to the list of its neighbours.

```python run
roads = {
    "Home":    ["Market", "School"],
    "Market":  ["Home", "Station", "Park"],
    "School":  ["Home", "Park"],
    "Park":    ["Market", "School", "Library"],
    "Station": ["Market"],
    "Library": ["Park"],
}
print("neighbours of Park:", roads["Park"])
print("roads:", sum(len(v) for v in roads.values()) // 2)
```
```output
neighbours of Park: ['Market', 'School', 'Library']
roads: 6
```

Here every road works both ways, so each one appears twice. In a **directed** graph, like "follows" on social media, an edge goes one way only.

## Breadth-first search

**Breadth-first search** (BFS) explores in rings: first all neighbours of the start, then their neighbours, and so on. It uses a queue, and a set of nodes already seen so it never visits a node twice. Because it goes ring by ring, the first time it reaches a node is along the **fewest edges**.

<!-- diagram: bfs -->

```python run
from collections import deque

roads = {
    "Home": ["Market", "School"], "Market": ["Home", "Station", "Park"],
    "School": ["Home", "Park"], "Park": ["Market", "School", "Library"],
    "Station": ["Market"], "Library": ["Park"],
}

def bfs(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:          # not seen yet
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist

print(bfs(roads, "Home"))
```
```output
{'Home': 0, 'Market': 1, 'School': 1, 'Station': 2, 'Park': 2, 'Library': 3}
```

Step through it and watch the queue: nodes leave from the front in the order they were found, one ring at a time.

## The shortest path itself

To get the route and not just its length, remember for every node where you came from, then walk back from the goal.

```python run
from collections import deque

roads = {
    "Home": ["Market", "School"], "Market": ["Home", "Station", "Park"],
    "School": ["Home", "Park"], "Park": ["Market", "School", "Library"],
    "Station": ["Market"], "Library": ["Park"],
}

def shortest_path(graph, start, goal):
    came_from = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            break
        for nxt in graph[node]:
            if nxt not in came_from:
                came_from[nxt] = node
                queue.append(nxt)
    if goal not in came_from:
        return None                      # unreachable
    path = []
    while goal is not None:
        path.append(goal)
        goal = came_from[goal]
    return path[::-1]

print(shortest_path(roads, "Home", "Library"))
print(shortest_path(roads, "Station", "School"))
```
```output
['Home', 'Market', 'Park', 'Library']
['Station', 'Market', 'Home', 'School']
```

BFS is O(V + E): every node (V) enters the queue once and every edge (E) is looked at once. When edges have different lengths, such as kilometres, the fewest edges is not the shortest distance; Dijkstra's algorithm handles that with a heap instead of a queue.

## Depth-first search

**Depth-first search** (DFS) follows one path as far as it goes before backing up, like exploring a maze with one hand on the wall. Written with recursion, the call stack remembers where to back up to. DFS answers "what can I reach?" and "is there a cycle?", and visits everything with the same O(V + E).

```python run
friends = {
    "Ana": ["Budi"], "Budi": ["Ana", "Citra"], "Citra": ["Budi"],
    "Dewi": ["Eko"], "Eko": ["Dewi"], "Fajar": [],
}

def dfs(graph, node, seen):
    seen.add(node)
    for nxt in graph[node]:
        if nxt not in seen:
            dfs(graph, nxt, seen)
    return seen

groups = []
done = set()
for person in friends:
    if person not in done:
        group = dfs(friends, person, set())
        done |= group
        groups.append(sorted(group))
print(groups)
```
```output
[['Ana', 'Budi', 'Citra'], ['Dewi', 'Eko'], ['Fajar']]
```

Each separate group is a **connected component**. A grid, like a maze or a map of pixels, is a graph too: each cell's neighbours are the cells above, below, left and right, and BFS on it finds the shortest way through the maze.

<!-- quiz -->
1. Why does BFS find the path with the fewest edges?
   - [x] It explores ring by ring, so it reaches every node first along the fewest edges
   - [ ] It tries every possible path and keeps the shortest
   - [ ] It always picks the neighbour with the smallest name
   > Nodes leave the queue in order of distance from the start.
2. What is the set of seen nodes for?
   - [ ] To sort the result
   - [x] So no node is visited twice, which also stops endless loops around cycles
   - [ ] To store the edges
   > Without it, two neighbours that point at each other would send the search back and forth forever.
3. Which data structure drives BFS?
   - [x] A queue
   - [ ] A stack
   - [ ] A heap
   > First in, first out keeps the rings in order. DFS uses a stack, often the call stack through recursion.
4. A graph has 1 000 nodes and 5 000 edges. Roughly how much work is a BFS?
   - [ ] 1 000 × 5 000 steps
   - [x] About 1 000 + 5 000 steps
   - [ ] 1 000² steps
   > O(V + E): each node and each edge is handled once.
<!-- /quiz -->
