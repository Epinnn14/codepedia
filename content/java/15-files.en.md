---
title: Files and data formats
level: intermediate
minutes: 25
summary: Reading and writing files with java.nio.file, handling IOException, processing text through Reader interfaces, CSV parsing, and JSON with libraries.
---

## Files with java.nio.file

`Files` and `Path` are the modern file API. `Files.readString` and `Files.writeString` handle small text files in one call; `Files.readAllLines` returns a `List<String>`; `Files.lines` streams a big file lazily. All of them throw `IOException`. The browser build on this page has no file system, so this code is for reading; the rest of the lesson runs here.

```java
import java.io.IOException;
import java.nio.file.*;
import java.util.List;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) throws IOException {
        Path notes = Path.of("notes.txt");
        Files.writeString(notes, "first line\nsecond line\n");
        Files.writeString(notes, "third line\n", StandardOpenOption.APPEND);

        List<String> lines = Files.readAllLines(notes);
        System.out.println(lines.size() + " lines, first: " + lines.get(0));

        try (Stream<String> stream = Files.lines(notes)) {
            stream.filter(l -> l.contains("second")).forEach(System.out::println);
        }

        try {
            Files.readString(Path.of("missing.txt"));
        } catch (NoSuchFileException e) {
            System.out.println("no such file: " + e.getMessage());
        }
    }
}
```

`Files.lines` must be closed (here by try-with-resources) because it keeps the file open while the stream is used.

## Readers: one interface for every source

`BufferedReader` reads lines from any `Reader`: a file (`Files.newBufferedReader`), standard input, a network stream, or a `StringReader` in a test. Write your processing code against `BufferedReader` or `Reader` and it works for all of them.

```java run stdin="one two\nthree\n"
import java.io.*;

public class Main {
    static int[] count(BufferedReader in) throws IOException {
        int lines = 0, words = 0;
        String line;
        while ((line = in.readLine()) != null) {
            lines++;
            if (!line.isBlank()) words += line.strip().split("\\s+").length;
        }
        return new int[] {lines, words};
    }

    public static void main(String[] args) throws IOException {
        int[] fromText = count(new BufferedReader(new StringReader("Java is simple\nand Java is fast\n")));
        int[] fromInput = count(new BufferedReader(new InputStreamReader(System.in)));
        System.out.println(fromText[0] + " lines, " + fromText[1] + " words");
        System.out.println(fromInput[0] + " lines, " + fromInput[1] + " words");
    }
}
```
```output
2 lines, 7 words
2 lines, 3 words
```

## CSV

For simple CSV (no quoted commas) split each line and convert the fields, reporting bad rows with their line numbers. Quoted fields with commas inside need a real parser such as Apache Commons CSV or OpenCSV.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    record Sale(String date, String item, int qty, int price) {
        int total() { return qty * price; }
    }

    public static void main(String[] args) {
        String csv = """
            date,item,qty,price
            2026-08-01,tea,3,5000
            2026-08-01,cake,1,18000
            2026-08-02,tea,two,5000
            2026-08-02,rice,2,12000
            """;
        List<Sale> sales = new ArrayList<>();
        String[] lines = csv.strip().split("\n");
        for (int i = 1; i < lines.length; i++) {
            String[] f = lines[i].split(",");
            try {
                sales.add(new Sale(f[0], f[1], Integer.parseInt(f[2]), Integer.parseInt(f[3])));
            } catch (NumberFormatException e) {
                System.out.println("line " + (i + 1) + ": bad number in " + lines[i]);
            }
        }
        int revenue = sales.stream().mapToInt(Sale::total).sum();
        System.out.printf("%d rows, revenue %,d%n", sales.size(), revenue);
    }
}
```
```output
line 4: bad number in 2026-08-02,tea,two,5000
3 rows, revenue 57,000
```

## JSON

The JDK has no JSON parser. The usual libraries are **Jackson** and **Gson**: they map JSON objects to your classes and records automatically. Here is how it looks with Jackson (it needs the `jackson-databind` dependency, so it cannot run on this page):

```java
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.List;

public class Main {
    record Book(String title, int year, List<String> tags) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper json = new ObjectMapper();
        String text = json.writeValueAsString(new Book("Laskar Pelangi", 2005, List.of("novel")));
        System.out.println(text); // {"title":"Laskar Pelangi","year":2005,"tags":["novel"]}

        Book back = json.readValue(text, Book.class);
        System.out.println(back.title());
    }
}
```

Producing simple JSON by hand is possible with `String.format` and escaping, which the exam practises; parsing it by hand is error-prone, so use a library for that.

<!-- quiz -->
1. What do `Files.readString` and `Files.writeString` throw?
   - [ ] Nothing
   - [x] IOException (checked)
   - [ ] NullPointerException
   > Callers must catch it or declare it.
2. Why close the stream from `Files.lines`?
   - [x] It keeps the file open while in use
   - [ ] It deletes the file
   - [ ] It is optional
   > Use try-with-resources.
3. How do you test code that reads a BufferedReader without a file?
   - [ ] Impossible
   - [x] Wrap a `StringReader`
   - [ ] Use System.out
   > Readers make the source interchangeable.
4. Does the JDK include a JSON parser?
   - [ ] Yes, java.json
   - [x] No; Jackson or Gson are the usual choices
   - [ ] Only in Java 21
   > They map JSON to records and classes.
<!-- /quiz -->
