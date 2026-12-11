---
title: Exam: Files and data formats
---

<!-- quiz -->
1. Which call reads all lines of a file into a list?
   - [x] `Files.readAllLines(path)`
   - [ ] `new File(path).lines()`
   - [ ] `System.in.read()`
   > It throws IOException.
2. Why write processing code against `BufferedReader` instead of a file name?
   - [ ] Speed
   - [x] The same code then works for files, stdin and StringReader in tests
   - [ ] Files are deprecated
   > The source becomes interchangeable.
3. Which libraries are usual for JSON in Java?
   - [x] Jackson or Gson
   - [ ] java.json
   - [ ] JUnit
   > The JDK has no JSON parser.
<!-- /quiz -->

<!-- task -->
## CSV report

The input is CSV with the header `item,qty,price`. Parse rows into records, skipping rows with a wrong field count or non-numeric values and printing `skip line <n>` (1-based input line). Then print `item,total` rows sorted by total descending (input order on ties).

```java starter
import java.io.*;
import java.util.*;

public class Main {
    record Row(String item, int total) {}

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        in.readLine(); // header
        List<Row> rows = new ArrayList<>();
        String line;
        int n = 1;
        while ((line = in.readLine()) != null) {
            n++;
            // your code here
        }
    }
}
```

```java solution
import java.io.*;
import java.util.*;

public class Main {
    record Row(String item, int total) {}

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        in.readLine(); // header
        List<Row> rows = new ArrayList<>();
        String line;
        int n = 1;
        while ((line = in.readLine()) != null) {
            n++;
            String[] f = line.split(",");
            try {
                if (f.length != 3) throw new NumberFormatException();
                rows.add(new Row(f[0], Integer.parseInt(f[1]) * Integer.parseInt(f[2])));
            } catch (NumberFormatException e) {
                System.out.println("skip line " + n);
            }
        }
        rows.sort(Comparator.comparingInt(Row::total).reversed());
        for (Row r : rows) System.out.println(r.item() + "," + r.total());
    }
}
```

```tests
in:
item,qty,price
tea,2,5000
cake,1,18000
out:
cake,18000
tea,10000
---
in:
item,qty,price
rice,x,12000
milk,1
salt,3,1000
out:
skip line 2
skip line 3
salt,3000
---
in:
item,qty,price
out:

```

<!-- explain -->
**Theory.** `BufferedReader.readLine` returns `null` at the end, which ends the loop. A record gives each row a type, so the sorting code reads `Row::total` instead of array indexes. `List.sort` is stable: equal totals keep input order.

**Practice.** Count lines including the header so reported numbers match the file. Treat a wrong field count like a bad number by throwing the same exception, so one `catch` handles both.
<!-- /task -->

<!-- task -->
## Write JSON by hand

Each line is `name|age|tags` where tags are comma-separated (possibly empty). Print one JSON object per line: `{"name":"…","age":…,"tags":["…",…]}`. Escape `"` and `\` in names and tags with a backslash.

```java starter
import java.util.*;

public class Main {
    static String quote(String s) {
        // your code here
        return s;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] p = in.nextLine().split("\\|", -1);
            System.out.println(quote(p[0]) + p[1] + p[2]);
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    static String quote(String s) {
        return "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] p = in.nextLine().split("\\|", -1);
            List<String> tags = new ArrayList<>();
            if (!p[2].isEmpty()) for (String t : p[2].split(",")) tags.add(quote(t));
            System.out.println("{\"name\":" + quote(p[0]) + ",\"age\":" + Integer.parseInt(p[1]) + ",\"tags\":[" + String.join(",", tags) + "]}");
        }
    }
}
```

```tests
in:
Sari|24|admin,editor
out:
{"name":"Sari","age":24,"tags":["admin","editor"]}
---
in:
Budi|31|
out:
{"name":"Budi","age":31,"tags":[]}
---
in:
Ana "A"|5|x\y
out:
{"name":"Ana \"A\"","age":5,"tags":["x\\y"]}
```

<!-- explain -->
**Theory.** JSON strings are quoted, and a quote or backslash inside must be escaped with a backslash. Escape the backslash first, otherwise the escapes added for quotes would be doubled.

**Practice.** `split("\\|", -1)` splits on a literal `|` (it is special in regular expressions) and keeps a trailing empty field. Numbers are written without quotes. For real programs, let Jackson or Gson do this.
<!-- /task -->
