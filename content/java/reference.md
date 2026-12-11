# Java reference

One short, complete program per concept. The Reference page shows these side by side with other languages.

## hello
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("hello what can we build now?");
    }
}
```

## comment
```java
/** Javadoc documents a class or method. */
public class Main {
    // a comment runs to the end of the line
    /* a block comment
       can span lines */
    static int area(int w, int h) {
        return w * h; // it can follow code
    }

    public static void main(String[] args) {
        System.out.println(area(2, 3));
    }
}
```

## variable
```java
public class Main {
    public static void main(String[] args) {
        int count = 3;
        count = count + 1;
        String name = "Sari";
        var price = 12_500.0; // inferred double
        System.out.println(count + " " + name + " " + price);
    }
}
```

## constant
```java
public class Main {
    static final int MAX_USERS = 100;
    static final double TAX_RATE = 0.11;

    public static void main(String[] args) {
        final int limit = 5; // cannot be reassigned
        System.out.println(MAX_USERS + " " + TAX_RATE + " " + limit);
    }
}
```

## types
```java
public class Main {
    public static void main(String[] args) {
        int age = 25;              // also long, short, byte
        double price = 4.5;        // also float
        boolean ok = true;
        char initial = 'S';
        String name = "Sari";      // a reference type
        Integer boxed = null;      // wrapper types can be null
        System.out.println(age + " " + price + " " + ok + " " + initial + " " + name + " " + boxed);
    }
}
```

## convert
```java
public class Main {
    public static void main(String[] args) {
        int n = Integer.parseInt("42");
        double x = Double.parseDouble("3.5");
        String s = String.valueOf(99);
        int whole = (int) 7.9;
        System.out.println((n + 1) + " " + (x * 2) + " " + s + "! " + whole + " " + Math.round(7.9));
    }
}
```

## arithmetic
```java
public class Main {
    public static void main(String[] args) {
        System.out.println((7 + 2) + " " + (7 - 2) + " " + (7 * 2));
        System.out.println((7 / 2) + " " + (7 % 2) + " " + (7.0 / 2) + " " + Math.pow(2, 10));
    }
}
```

## logic
```java
public class Main {
    public static void main(String[] args) {
        int a = 5, b = 9;
        System.out.println((a < b) + " " + (a == b) + " " + (a != b));
        System.out.println((a > 0 && b > 0) + " " + (a > 6 || b > 6) + " " + !(a > 0));
        String s = "java";
        System.out.println(s.equals("java") + " " + (a > b ? "a" : "b"));
    }
}
```

## format
```java
public class Main {
    public static void main(String[] args) {
        String name = "tea";
        double price = 4500.5;
        System.out.println(String.format("%-8s|%10.2f|", name, price));
        System.out.println("%,d %05d %.1f%%".formatted(1_250_000, 42, 25.7));
    }
}
```

## string-ops
```java
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        String t = "  Hello, World  ".strip();
        System.out.println(t.toLowerCase() + " " + t.toUpperCase() + " " + t.length());
        System.out.println(Arrays.toString(t.split(", ")) + " " + String.join("-", "a", "b"));
        System.out.println(t.replace("World", "Java") + " " + t.contains("World") + " " + t.substring(0, 5));
    }
}
```

## read-line
```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Name: ");
        String name = in.nextLine();
        System.out.print("Age: ");
        int age = in.nextInt();
        System.out.println("Hi " + name + ", next year you will be " + (age + 1));
    }
}
```

## if
```java
public class Main {
    public static void main(String[] args) {
        int score = 72;
        String grade;
        if (score >= 80) {
            grade = "A";
        } else if (score >= 70) {
            grade = "B";
        } else {
            grade = "C";
        }
        System.out.println(grade);
    }
}
```

## match
```java
public class Main {
    public static void main(String[] args) {
        String command = "stop";
        String result = switch (command) {
            case "start", "go" -> "starting";
            case "stop" -> "stopping";
            default -> "unknown";
        };
        System.out.println(result);
    }
}
```

## for-range
```java
public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) System.out.print(i + " ");
        System.out.println();
        for (int i = 10; i > 0; i -= 3) System.out.print(i + " ");
        System.out.println();
    }
}
```

## for-each
```java
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> fruits = List.of("mango", "salak", "durian");
        for (String fruit : fruits) System.out.println(fruit);
        for (int i = 0; i < fruits.size(); i++) System.out.println((i + 1) + " " + fruits.get(i));
    }
}
```

## while
```java
public class Main {
    public static void main(String[] args) {
        int n = 1;
        while (n < 100) {
            n *= 2;
        }
        System.out.println(n);
    }
}
```

## function
```java
public class Main {
    static String greet(String name) {
        return greet(name, "Hello"); // overloading instead of default values
    }

    static String greet(String name, String greeting) {
        return greeting + ", " + name + "!";
    }

    public static void main(String[] args) {
        System.out.println(greet("Sari"));
        System.out.println(greet("Budi", "Hi"));
    }
}
```

## lambda
```java
import java.util.*;
import java.util.function.Function;

public class Main {
    public static void main(String[] args) {
        Function<Integer, Integer> square = x -> x * x;
        List<String> words = new ArrayList<>(List.of("kiwi", "fig", "banana"));
        words.sort(Comparator.comparingInt(String::length));
        System.out.println(square.apply(7) + " " + words);
    }
}
```

## list
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> items = new ArrayList<>(List.of(3, 1, 2));
        items.add(5);
        items.add(0, 9);
        items.remove(Integer.valueOf(1));
        System.out.println(items + " " + items.get(0) + " " + items.get(items.size() - 1) + " " + items.size());
    }
}
```

## list-ops
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(List.of(5, 2, 8, 1));
        List<Integer> sorted = new ArrayList<>(nums);
        Collections.sort(sorted);
        System.out.println(sorted + " " + Collections.max(nums) + " " + nums.contains(8));
        System.out.println(nums.subList(1, 3) + " " + nums.indexOf(8) + " " + nums.stream().mapToInt(Integer::intValue).sum());
    }
}
```

## map
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> stock = new TreeMap<>(Map.of("rice", 25, "salt", 4));
        stock.put("coffee", 7);
        stock.merge("salt", -1, Integer::sum);
        System.out.println(stock.getOrDefault("tea", 0) + " " + stock.containsKey("rice"));
        for (Map.Entry<String, Integer> e : stock.entrySet()) System.out.println(e.getKey() + " " + e.getValue());
    }
}
```

## set
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Set<String> a = new TreeSet<>(List.of("red", "green", "blue"));
        Set<String> b = Set.of("blue", "yellow");
        a.add("black");
        Set<String> both = new TreeSet<>(a);
        both.retainAll(b);
        System.out.println(both + " " + a.contains("red"));
    }
}
```

## class
```java
public class Main {
    static class Account {
        private final String owner;
        private long balance;

        Account(String owner, long balance) {
            this.owner = owner;
            this.balance = balance;
        }

        void deposit(long amount) { balance += amount; }
        long getBalance() { return balance; }
        String getOwner() { return owner; }
    }

    record Point(int x, int y) {} // a data class in one line

    public static void main(String[] args) {
        Account a = new Account("Nina", 50_000);
        a.deposit(25_000);
        System.out.println(a.getOwner() + " " + a.getBalance() + " " + new Point(3, 4));
    }
}
```

## interface
```java
import java.util.List;

public class Main {
    interface Shape {
        double area();
    }

    record Square(double side) implements Shape {
        public double area() { return side * side; }
    }

    static double total(List<Shape> shapes) {
        return shapes.stream().mapToDouble(Shape::area).sum();
    }

    public static void main(String[] args) {
        System.out.println(total(List.of(new Square(2), new Square(3))));
    }
}
```

## generic
```java
import java.util.List;
import java.util.Optional;

public class Main {
    static <T> Optional<T> first(List<T> items) {
        return items.isEmpty() ? Optional.empty() : Optional.of(items.get(0));
    }

    static <T extends Comparable<T>> T max(T a, T b) {
        return a.compareTo(b) >= 0 ? a : b;
    }

    public static void main(String[] args) {
        System.out.println(first(List.of(3, 4)).orElse(-1) + " " + first(List.<String>of()).orElse("none"));
        System.out.println(max("kiwi", "apple") + " " + max(2.5, 1.5));
    }
}
```

## error
```java
public class Main {
    public static void main(String[] args) {
        try {
            int n = Integer.parseInt("abc");
            System.out.println("got " + n);
        } catch (NumberFormatException e) {
            System.out.println("not a number");
        } finally {
            System.out.println("done");
        }
    }
}
```

## raise
```java
public class Main {
    static class OutOfStockException extends Exception {
        OutOfStockException(String message) { super(message); }
    }

    static int take(int stock, int n) throws OutOfStockException {
        if (n > stock) throw new OutOfStockException("only " + stock + " left");
        return stock - n;
    }

    public static void main(String[] args) {
        try {
            take(2, 5);
        } catch (OutOfStockException e) {
            System.out.println("error: " + e.getMessage());
        }
    }
}
```

## import
```java
import java.time.LocalDate;
import java.util.*;                       // every type in java.util
import static java.lang.Math.sqrt;         // a static member

import com.google.gson.Gson;               // a library added in build.gradle.kts

public class Main {
    public static void main(String[] args) {
        System.out.println(sqrt(16) + " " + LocalDate.of(2026, 8, 17).getYear() + " " + new Gson().toJson(List.of(1, 2)));
    }
}
```

## file
```java
import java.io.IOException;
import java.nio.file.*;

public class Main {
    public static void main(String[] args) throws IOException {
        Path notes = Path.of("notes.txt");
        Files.writeString(notes, "first line\nsecond line\n");
        for (String line : Files.readAllLines(notes)) System.out.println(line);
    }
}
```

## json
```java
import com.fasterxml.jackson.databind.ObjectMapper; // the JDK has no JSON parser
import java.util.List;

public class Main {
    record Profile(String name, List<String> tags, boolean active) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper json = new ObjectMapper();
        String text = json.writeValueAsString(new Profile("Sari", List.of("a", "b"), true));
        System.out.println(text);
        System.out.println(json.readValue(text, Profile.class).tags());
    }
}
```

## map-filter
```java
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = List.of(1, 2, 3, 4, 5, 6);
        System.out.println(nums.stream().filter(n -> n % 2 == 0).map(n -> n * n).toList());
        System.out.println(nums.stream().map(String::valueOf).toList() + " " + nums.stream().filter(n -> n > 3).toList());
        System.out.println(nums.stream().mapToInt(n -> n * n).sum());
    }
}
```

## reference
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<List<Integer>> a = new ArrayList<>(List.of(new ArrayList<>(List.of(1, 2)), new ArrayList<>(List.of(3))));
        List<List<Integer>> b = a;                 // shares the same list
        List<List<Integer>> c = new ArrayList<>(a); // new outer list, shared inner lists
        a.get(0).add(9);
        System.out.println(b + " " + c + " " + (a == b) + " " + (a == c));
    }
}
```

## concurrent
```java
import java.util.List;
import java.util.concurrent.*;

public class Main {
    static String fetch(String name, long ms) throws InterruptedException {
        Thread.sleep(ms);
        return name + " done";
    }

    public static void main(String[] args) throws Exception {
        try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {
            List<Future<String>> results = List.of(pool.submit(() -> fetch("a", 200)), pool.submit(() -> fetch("b", 100)));
            for (Future<String> f : results) System.out.println(f.get());
        }
    }
}
```

## assert
```java
public class Main {
    static int add(int a, int b) { return a + b; }

    public static void main(String[] args) {
        // checked only with "java -ea"; tests use JUnit's assertEquals
        assert add(2, 3) == 5 : "2 + 3 should be 5";
        if (add(-1, 1) != 0) throw new AssertionError("should cancel out");
        System.out.println("all checks pass");
    }
}
```
