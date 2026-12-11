---
title: Functions
level: beginner
minutes: 25
summary: Static methods, parameters and return types, overloading, varargs, pass-by-value of primitives and references, recursion, and lambdas as values.
---

## Methods

Java has no free-standing functions: every function is a **method** inside a class. A `static` method belongs to the class and is called directly (`area(2, 3)` inside `Main`, `Math.max(…)` from elsewhere). Each parameter has a type, and the return type comes before the name; `void` returns nothing.

<!-- diagram: call-stack -->

```java run
public class Main {
    static double bmi(double weightKg, double heightM) {
        return weightKg / (heightM * heightM);
    }

    static void printLine(String label, double value) {
        System.out.printf("%-6s %.1f%n", label, value);
    }

    public static void main(String[] args) {
        printLine("BMI", bmi(60, 1.65));
        printLine("BMI", bmi(80, 1.80));
    }
}
```
```output
BMI    22.0
BMI    24.7
```

## Overloading and varargs

Several methods can share a name if their parameter lists differ (**overloading**); Java picks the one that matches the arguments. Java has no default parameter values, so overloading is how you offer shorter calls. A **varargs** parameter `int... nums` accepts any number of arguments as an array.

```java run
public class Main {
    static String greet(String name) {
        return greet(name, "Hello");
    }

    static String greet(String name, String greeting) {
        return greeting + ", " + name + "!";
    }

    static int sum(int... nums) {
        int total = 0;
        for (int n : nums) total += n;
        return total;
    }

    public static void main(String[] args) {
        System.out.println(greet("Sari") + " " + greet("Budi", "Hi"));
        System.out.println(sum() + " " + sum(1, 2) + " " + sum(new int[] {5000, 12500, 2500}));
    }
}
```
```output
Hello, Sari! Hi, Budi!
0 3 20000
```

## Java passes copies

Arguments are always passed **by value**. For a primitive that means the method gets a copy of the number. For an object it gets a copy of the **reference**: it can change the object the reference points to, but reassigning the parameter does not affect the caller.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static void doubleIt(int n) {
        n *= 2;
    }

    static void addItem(List<String> list) {
        list.add("rice");          // changes the shared list
        list = new ArrayList<>();   // only changes the local copy of the reference
        list.add("ignored");
    }

    public static void main(String[] args) {
        int x = 5;
        doubleIt(x);
        List<String> cart = new ArrayList<>(List.of("tea"));
        addItem(cart);
        System.out.println(x + " " + cart);
    }
}
```
```output
5 [tea, rice]
```

## Recursion

A method may call itself. Each call gets its own parameters on the call stack; a **base case** stops the recursion. Very deep recursion overflows the stack (`StackOverflowError`), so loops are preferred for long sequences.

```java run
public class Main {
    static long factorial(int n) {
        return n <= 1 ? 1 : n * factorial(n - 1);
    }

    static int digitSum(int n) {
        if (n < 10) return n;
        return n % 10 + digitSum(n / 10);
    }

    public static void main(String[] args) {
        System.out.println(factorial(5) + " " + factorial(20) + " " + digitSum(98765));
    }
}
```
```output
120 2432902008176640000 35
```

## Lambdas: functions as values

A **lambda** `(a, b) -> a + b` is a short function you can store and pass around. Its type is a **functional interface**, an interface with one method, such as `Function<T, R>`, `BiFunction`, `Predicate<T>`, `Supplier<T>` or `Runnable`. A **method reference** such as `String::toUpperCase` is a lambda written as a name.

```java run
import java.util.function.*;

public class Main {
    static int applyTwice(IntUnaryOperator f, int x) {
        return f.applyAsInt(f.applyAsInt(x));
    }

    public static void main(String[] args) {
        Function<String, String> shout = s -> s.toUpperCase() + "!";
        BiFunction<Integer, Integer, Integer> add = Integer::sum;
        Predicate<String> isLong = s -> s.length() > 5;
        System.out.println(shout.apply("hai") + " " + add.apply(2, 3) + " " + isLong.test("banana"));
        System.out.println(applyTwice(n -> n * 3, 2));

        int[] counter = {0};
        Runnable tick = () -> counter[0]++;
        tick.run();
        tick.run();
        System.out.println(counter[0]);
    }
}
```
```output
HAI! 5 true
18
2
```

A lambda can read local variables only if they are **effectively final** (never reassigned). The one-element array is a common trick to keep a counter a lambda can change; a small class field is the cleaner alternative.

<!-- quiz -->
1. How do you give a Java method an "optional" parameter?
   - [ ] `int x = 5` in the parameter list
   - [x] Overload the method with fewer parameters
   - [ ] Use `?`
   > Java has no default parameter values.
2. A method sets its `List` parameter to a new list. Does the caller see it?
   - [ ] Yes
   - [x] No, only the local copy of the reference changes
   - [ ] Only for ArrayList
   > Changing the list’s contents would be visible.
3. What stops a recursive method?
   - [x] A base case
   - [ ] The garbage collector
   - [ ] A timeout
   > Without one it overflows the stack.
4. What is `Predicate<String>`?
   - [x] A function from String to boolean
   - [ ] A list of strings
   - [ ] A string pattern
   > Call it with `test(value)`.
<!-- /quiz -->
