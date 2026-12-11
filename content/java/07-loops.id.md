---
title: Perulangan
level: beginner
minutes: 20
summary: for, enhanced for, while dan do-while, break, continue, dan label, mengiterasi koleksi dan map, serta mengubah list dengan aman sambil mengulang.
---

## for dan enhanced for

Loop `for (awal; kondisi; pembaruan)` yang menghitung memberimu indeks. **Enhanced for** (`for (String s : list)`) mengunjungi setiap elemen array atau koleksi tanpa indeks, dan biasanya itulah pilihannya.

```java run
import java.util.List;

public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            System.out.println(i + " x 7 = " + i * 7);
        }
        List<String> fruits = List.of("mango", "salak", "durian");
        for (String f : fruits) {
            System.out.print(f.toUpperCase() + " ");
        }
        System.out.println();
        for (int i = 0; i < fruits.size(); i++) {
            System.out.println((i + 1) + ". " + fruits.get(i));
        }
    }
}
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
MANGO SALAK DURIAN 
1. mango
2. salak
3. durian
```

## while dan do-while

`while` mengulang selama kondisinya benar dan bisa berjalan nol kali. `do { … } while (kondisi);` memeriksa setelah isinya, sehingga selalu berjalan minimal sekali, berguna untuk "tanya sampai jawabannya sah".

```java run stdin="-5\n-1\n30\n"
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = 27, steps = 0;
        while (n != 1) {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            steps++;
        }
        System.out.println("Collatz steps for 27: " + steps);

        Scanner in = new Scanner(System.in);
        int age;
        do {
            age = in.nextInt();
            if (age < 0) System.out.println(age + " is not valid, reading again");
        } while (age < 0);
        System.out.println("age " + age);
    }
}
```
```output
Collatz steps for 27: 111
-5 is not valid, reading again
-1 is not valid, reading again
age 30
```

## break, continue, dan label

`break` keluar dari loop terdalam, `continue` melompat ke putaran berikutnya. **Label** pada loop luar (`search:`) memungkinkan `break search` keluar dari kedua loop sekaligus.

```java run
public class Main {
    public static void main(String[] args) {
        int[][] grid = {{3, 8, 1}, {9, -2, 7}, {4, 6, 5}};
        int foundRow = -1, foundCol = -1;
        search:
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[r].length; c++) {
                if (grid[r][c] < 0) {
                    foundRow = r;
                    foundCol = c;
                    break search;
                }
            }
        }
        System.out.println("first negative at " + foundRow + "," + foundCol);

        for (int i = 1; i <= 10; i++) {
            if (i % 3 != 0) continue;
            System.out.print(i + " ");
        }
        System.out.println();
    }
}
```
```output
first negative at 1,1
3 6 9 
```

## Map dan menghapus dengan aman

Ulang atas `entrySet()` dari sebuah map untuk mendapat setiap kunci dan nilai. Menghapus elemen dari koleksi di dalam enhanced `for` melempar `ConcurrentModificationException`; pakai `removeIf`, atau `Iterator` eksplisit dengan method `remove()`-nya.

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> stock = new TreeMap<>(Map.of("rice", 25, "salt", 4, "coffee", 7));
        for (Map.Entry<String, Integer> e : stock.entrySet()) {
            System.out.printf("%-7s %d%n", e.getKey(), e.getValue());
        }

        List<Integer> nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        nums.removeIf(n -> n % 2 == 0);
        System.out.println(nums);

        Iterator<Integer> it = nums.iterator();
        while (it.hasNext()) {
            if (it.next() > 3) it.remove();
        }
        System.out.println(nums);
    }
}
```
```output
coffee  7
rice    25
salt    4
[1, 3, 5]
[1, 3]
```

`TreeMap` menjaga kuncinya terurut, sehingga urutan outputnya bisa ditebak; `HashMap` tidak menjamin urutan apa pun (pelajaran 10).

<!-- quiz -->
1. Loop mana yang selalu menjalankan isinya minimal sekali?
   - [ ] `while`
   - [x] `do-while`
   - [ ] `for`
   > Kondisinya diperiksa setelah isinya.
2. Apa yang dilakukan `break search`?
   - [x] Keluar dari loop berlabel `search`
   - [ ] Mencari di array
   - [ ] Mengulang loop
   > Label menamai loop untuk break dan continue.
3. Bagaimana menghapus bilangan genap dari ArrayList dengan aman?
   - [ ] `for (int n : list) list.remove(n)`
   - [x] `list.removeIf(n -> n % 2 == 0)`
   - [ ] Tidak mungkin
   > Menghapus di dalam enhanced for melempar error.
4. Mana yang mengulang kunci dan nilai sebuah map?
   - [x] `for (var e : map.entrySet())`
   - [ ] `for (var e : map)`
   - [ ] `map.forEachIndex`
   > Setiap entri punya getKey() dan getValue().
<!-- /quiz -->
