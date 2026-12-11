---
title: Strings and text
level: beginner
minutes: 20
summary: Immutable strings, the most useful String methods, StringBuilder for building text, String.format and formatted, text blocks, and chars.
---

## Strings are immutable

A `String` never changes: methods such as `toUpperCase` return a **new** string. Characters are indexed from 0 with `charAt`, and `length()` counts UTF-16 units (an emoji takes two).

```java run
public class Main {
    public static void main(String[] args) {
        String name = "Sari";
        String loud = name.toUpperCase();
        System.out.println(name + " " + loud + " " + name.length());
        System.out.println(name.charAt(0) + " " + name.charAt(name.length() - 1));
        System.out.println(name.indexOf('r') + " " + name.contains("ar") + " " + name.isEmpty());
    }
}
```
```output
Sari SARI 4
S i
2 true false
```

## Useful methods

| Method | What it does |
| --- | --- |
| `trim()`, `strip()` | removes surrounding spaces (`strip` also handles Unicode spaces) |
| `toUpperCase()`, `toLowerCase()` | changes case |
| `contains`, `startsWith`, `endsWith` | tests for text |
| `indexOf(s)` | position, or -1 |
| `substring(start, end)` | part of the string |
| `split(regex)`, `String.join(sep, parts)` | text to array and back |
| `replace(a, b)` | substitutes text |
| `repeat(n)`, `isBlank()` | repeats text; tests for only spaces |

```java run
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        String raw = "  Nasi Goreng, Mie Ayam, Sate  ";
        String[] menu = raw.strip().split(", ");
        System.out.println(Arrays.toString(menu) + " " + menu.length);
        System.out.println(String.join(" | ", menu));
        System.out.println(raw.strip().substring(0, 4) + " " + menu[2].startsWith("Sa"));
        System.out.println("a-b-c".replace("-", "/") + " " + "ab".repeat(3) + " " + "   ".isBlank());
        System.out.println(Arrays.toString("a  b   c".split("\\s+")));
    }
}
```
```output
[Nasi Goreng, Mie Ayam, Sate] 3
Nasi Goreng | Mie Ayam | Sate
Nasi true
a/b/c ababab true
[a, b, c]
```

`split` takes a **regular expression**: `"\\s+"` (written with two backslashes in Java source) means "one or more spaces", which avoids empty pieces between repeated spaces.

## Building strings: StringBuilder

Joining with `+` in a loop creates a new string each time. `StringBuilder` collects pieces efficiently and turns them into a string at the end with `toString()`.

```java run
public class Main {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 3; i++) {
            sb.append("row ").append(i).append(';');
        }
        sb.append(" done");
        System.out.println(sb.toString());
        System.out.println(new StringBuilder("stressed").reverse());
    }
}
```
```output
row 1;row 2;row 3; done
desserts
```

## Formatting

`String.format(pattern, values…)` (or `pattern.formatted(values…)`) builds text from **format specifiers**: `%s` any value, `%d` integers, `%.2f` two decimals, `%,d` thousands separators, `%-10s` left-aligned in 10 characters. `System.out.printf` prints formatted text directly; end it with `\n`.

```java run
public class Main {
    public static void main(String[] args) {
        String line = String.format("%-8s|%10.2f|%,d", "tea", 4500.5, 1250000);
        System.out.println(line);
        System.out.println("%s scored %d%%".formatted("Ana", 92));
        System.out.printf("%05d %s%n", 42, true);

        String json = """
            {
              "name": "Sari",
              "age": 24
            }
            """;
        System.out.print(json);
    }
}
```
```output
tea     |   4500.50|1,250,000
Ana scored 92%
00042 true
{
  "name": "Sari",
  "age": 24
}
```

The triple-quoted **text block** keeps line breaks and removes the common indentation, handy for JSON, SQL and HTML inside code.

## Characters

A `char` is one UTF-16 unit in single quotes. `Character` has helpers such as `isDigit`, `isLetter` and `toUpperCase`. `toCharArray()` and `chars()` let you walk through a string.

```java run
public class Main {
    public static void main(String[] args) {
        String text = "Room 12B, floor 3";
        int digits = 0, letters = 0;
        for (char c : text.toCharArray()) {
            if (Character.isDigit(c)) digits++;
            else if (Character.isLetter(c)) letters++;
        }
        System.out.println(digits + " digits, " + letters + " letters");
        System.out.println(text.chars().filter(Character::isUpperCase).count() + " capitals");
        char next = (char) ('a' + 1);
        System.out.println(next + " " + (int) 'A');
    }
}
```
```output
3 digits, 10 letters
2 capitals
b 65
```

<!-- quiz -->
1. What does `"java".toUpperCase()` do to the original string?
   - [ ] Changes it
   - [x] Nothing; it returns a new string
   - [ ] Deletes it
   > Strings are immutable.
2. Why use StringBuilder in a loop?
   - [ ] `+` does not work in loops
   - [x] It avoids creating a new string on every append
   - [ ] It sorts text
   > Call `toString()` at the end.
3. What does `"%,d".formatted(1250000)` give?
   - [ ] `1250000`
   - [x] `1,250,000`
   - [ ] `1.25M`
   > The comma flag groups thousands.
4. What does `split` take as its argument?
   - [ ] A single character only
   - [x] A regular expression
   - [ ] A number
   > `"\\s+"` splits on runs of whitespace.
<!-- /quiz -->
