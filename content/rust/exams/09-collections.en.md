---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. What does `v.get(i)` return?
   - [x] `Option<&T>`
   - [ ] `T`
   - [ ] `Result<T, String>`
   > None when i is out of range.
2. What does `v.dedup()` remove?
   - [ ] All duplicates anywhere
   - [x] Consecutive duplicates only
   - [ ] The last item
   > Sort first to remove all duplicates.
3. Which call sorts by a key, keeping equal items in their order?
   - [x] `sort_by_key`
   - [ ] `sort_unstable_by_key`
   - [ ] `reverse`
   > Stable sorts keep ties in order.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score`. Print the players sorted by score from high to low; equal scores keep alphabetical order by name. Each line is `<rank>. <name> <score>`; players with equal scores share the same rank, and the next rank skips accordingly (1, 2, 2, 4).

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut players: Vec<(String, u32)> = Vec::new();
    for line in input.lines() {
        let (name, score) = line.split_once(' ').unwrap();
        players.push((name.to_string(), score.trim().parse().unwrap()));
    }
    // your code here
    println!("{players:?}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut players: Vec<(String, u32)> = Vec::new();
    for line in input.lines() {
        let (name, score) = line.split_once(' ').unwrap();
        players.push((name.to_string(), score.trim().parse().unwrap()));
    }
    players.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
    let mut rank = 0;
    for (i, (name, score)) in players.iter().enumerate() {
        if i == 0 || players[i - 1].1 != *score {
            rank = i + 1;
        }
        println!("{rank}. {name} {score}");
    }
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
**Theory.** `sort_by` takes a comparison returning `Ordering`; `b.1.cmp(&a.1)` reverses the order for high-to-low, and `then_with` breaks ties by name. Shared ranks ("competition ranking") only change the rank when the score differs from the previous player, and then jump to the position `i + 1`.

**Practice.** `split_once(' ')` splits the line in two at the first space.
<!-- /task -->

<!-- task -->
## Rotate and window

The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let nums: Vec<i64> = lines
        .next()
        .unwrap()
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let k: usize = lines.next().unwrap().trim().parse().unwrap();
    // your code here
    println!("{nums:?} {k}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let nums: Vec<i64> = lines
        .next()
        .unwrap()
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let k: usize = lines.next().unwrap().trim().parse().unwrap();
    let mut rotated = nums.clone();
    if !rotated.is_empty() {
        let len = rotated.len();
        rotated.rotate_left(k % len);
    }
    println!("{rotated:?}");
    match nums.windows(3).map(|w| w.iter().sum::<i64>()).max() {
        Some(best) => println!("{best}"),
        None => println!("too short"),
    }
}
```

```tests
in:
1 2 3 4 5
2
out:
[3, 4, 5, 1, 2]
12
---
in:
4 -1
5
out:
[-1, 4]
too short
---
in:
-3 -2 -9 -1
4
out:
[-3, -2, -9, -1]
-12
```

<!-- explain -->
**Theory.** `rotate_left(k % len)` shifts in place; the remainder handles `k` larger than the length, and an empty list is skipped because `% 0` would panic. `windows(3)` yields every run of three neighbours as a slice; on a list shorter than 3 it yields nothing, so `max()` returns `None`.

**Practice.** Clone before rotating so the window sums still use the original order.
<!-- /task -->
