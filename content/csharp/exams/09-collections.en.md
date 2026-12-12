---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. What happens with `list[5]` on a 2-element List?
   - [x] ArgumentOutOfRangeException is thrown
   - [ ] It returns 0
   - [ ] It grows the list
   > Arrays throw IndexOutOfRangeException.
2. What is the difference between an array and a `List<T>`?
   - [x] An array has a fixed length; a List grows with Add
   - [ ] None
   - [ ] A List can only hold ints
   > Both index from 0.
3. What does `^1` mean in `items[^1]`?
   - [x] The last element
   - [ ] The first element
   - [ ] Bitwise xor
   > ^2 is the second to last.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).

```csharp starter
var players = new List<(string Name, int Score)>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    players.Add((p[0], int.Parse(p[1])));
}
// your code here
```

```csharp solution
var players = new List<(string Name, int Score)>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    players.Add((p[0], int.Parse(p[1])));
}
players.Sort((x, y) => x.Score != y.Score
    ? y.Score.CompareTo(x.Score)
    : string.CompareOrdinal(x.Name, y.Name));
int rank = 0;
for (int i = 0; i < players.Count; i++)
{
    if (i == 0 || players[i].Score != players[i - 1].Score)
        rank = i + 1;
    Console.WriteLine($"{rank}. {players[i].Name} {players[i].Score}");
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Theory.** `List<T>.Sort` takes a comparison that returns a negative number, zero or a positive number. Comparing `y` to `x` reverses the order for scores; names break ties. A rank changes only when the score changes, and then it jumps to the position `i + 1`, which skips the shared places.

**Practice.** A list of named tuples (`(string Name, int Score)`) holds pairs without declaring a class.
<!-- /task -->

<!-- task -->
## Rotate and window

The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.

```csharp starter
int[] nums = Console.ReadLine()!.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray();
int k = int.Parse(Console.ReadLine()!);
// your code here
```

```csharp solution
int[] nums = Console.ReadLine()!.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray();
int k = int.Parse(Console.ReadLine()!);
int n = nums.Length;
int shift = n == 0 ? 0 : k % n;
int[] rotated = [.. nums[shift..], .. nums[..shift]];
Console.WriteLine(string.Join(" ", rotated));
if (n < 3)
{
    Console.WriteLine("too short");
}
else
{
    int window = nums[0] + nums[1] + nums[2];
    int best = window;
    for (int i = 3; i < n; i++)
    {
        window += nums[i] - nums[i - 3];
        best = Math.Max(best, window);
    }
    Console.WriteLine(best);
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Theory.** `k % n` removes full turns, so rotating by 5 on 2 items is the same as rotating by 1. Ranges slice an array (`nums[shift..]` is from `shift` to the end) and a collection expression with spreads (`[.. a, .. b]`) joins the two parts into a new array, leaving `nums` unchanged. The sliding window adds the new number and removes the one that left, so each step is O(1).

**Practice.** Starting `best` from the first window, not from 0, handles lists of only negative numbers.
<!-- /task -->
