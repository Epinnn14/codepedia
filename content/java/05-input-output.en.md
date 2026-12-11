---
title: Input and output
level: beginner
minutes: 20
summary: printf and String.format, reading input with Scanner and BufferedReader, reading until the input ends, and handling bad numbers.
---

## Output

`System.out.println` prints a line; `System.out.printf` prints formatted text with the same specifiers as `String.format` (`%-10s`, `%8d`, `%.2f`, `%,d`). `System.err` is the error stream for diagnostics.

```java run
public class Main {
    public static void main(String[] args) {
        String[] names = {"Coffee", "Croissant", "Water"};
        int[] prices = {18000, 22500, 5000};
        int total = 0;
        for (int i = 0; i < names.length; i++) {
            System.out.printf("%-10s%,10d%n", names[i], prices[i]);
            total += prices[i];
        }
        System.out.printf("%-10s%,10d%n", "Total", total);
    }
}
```
```output
Coffee        18,000
Croissant     22,500
Water          5,000
Total         45,500
```

## Reading with Scanner

`Scanner` wraps an input source (here `System.in`, the box under the editor) and reads it piece by piece: `nextLine()` reads a whole line, `next()` one word, `nextInt()` and `nextDouble()` a number. `hasNextLine()` and `hasNextInt()` ask whether more input is available, which is how you read until the input ends.

```java run stdin="Sari Dewi\n24\n4 8 15\n16 23\n"
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Your name? ");
        String name = in.nextLine();
        System.out.print("Your age? ");
        int age = in.nextInt();
        System.out.println();
        System.out.println("Hi " + name + ", next year you will be " + (age + 1));

        int sum = 0, count = 0;
        while (in.hasNextInt()) {
            sum += in.nextInt();
            count++;
        }
        System.out.println(count + " more numbers, sum " + sum);
    }
}
```
```output
Your name? Your age? 
Hi Sari Dewi, next year you will be 25
5 more numbers, sum 66
```

A classic trap: after `nextInt()` the rest of that line (its newline) is still waiting, so a following `nextLine()` returns an empty string. Either read everything with `nextLine()` and convert, or call an extra `nextLine()` to skip the rest of the line.

## Reading lines with BufferedReader

For line-by-line processing, `BufferedReader.readLine()` is fast and simple: it returns `null` at the end of the input. It can throw `IOException`, so `main` declares `throws IOException` (lesson 13).

```java run stdin="hello world\n\nJava is  fun\n"
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String line;
        int lineNo = 0;
        while ((line = in.readLine()) != null) {
            lineNo++;
            String[] words = line.isBlank() ? new String[0] : line.strip().split("\\s+");
            System.out.printf("%d: %s (%d words)%n", lineNo, line.toUpperCase(), words.length);
        }
    }
}
```
```output
1: HELLO WORLD (2 words)
2:  (0 words)
3: JAVA IS  FUN (3 words)
```

## Handling bad numbers

`Integer.parseInt` throws a `NumberFormatException` when the text is not a number. Catch it to report the problem and continue with the next line.

```java run stdin="Sari 85 92 78\nBudi 70 x\nCici 100\n"
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] parts = in.nextLine().strip().split("\\s+");
            String name = parts[0];
            try {
                int total = 0;
                for (int i = 1; i < parts.length; i++) total += Integer.parseInt(parts[i]);
                System.out.printf("%s: %.1f%n", name, (double) total / (parts.length - 1));
            } catch (NumberFormatException e) {
                System.err.println("skipping " + name + ": not all scores are numbers");
            }
        }
    }
}
```
```output
Sari: 85.0
Cici: 100.0
skipping Budi: not all scores are numbers
```

<!-- quiz -->
1. Which reads a whole line from a Scanner?
   - [ ] `next()`
   - [x] `nextLine()`
   - [ ] `nextInt()`
   > `next()` reads one word.
2. What does `readLine()` return at the end of the input?
   - [ ] `""`
   - [x] `null`
   - [ ] It throws
   > Loop with `while ((line = in.readLine()) != null)`.
3. Why can `nextLine()` return "" right after `nextInt()`?
   - [ ] A bug in Java
   - [x] The rest of the number’s line is still waiting
   - [ ] Input is empty
   > Skip it with an extra nextLine().
4. What does `%,d` do?
   - [ ] Prints a comma
   - [x] Groups thousands
   - [ ] Rounds
   > `%,d` of 1250000 prints 1,250,000.
<!-- /quiz -->
