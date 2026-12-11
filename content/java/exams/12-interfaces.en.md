---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. What does a `default` method in an interface provide?
   - [x] A body every implementer gets unless it overrides it
   - [ ] A constructor
   - [ ] A static field
   > Interfaces can evolve without breaking implementers.
2. What does `<T extends Comparable<T>>` allow inside the method?
   - [x] Calling compareTo on T values
   - [ ] Creating new T objects
   - [ ] Nothing
   > The bound guarantees the method exists.
3. Why return `Optional<T>` from `pop()`?
   - [x] To show in the type that the stack may be empty
   - [ ] For speed
   - [ ] Generics require it
   > Callers handle it with orElse.
<!-- /quiz -->

<!-- task -->
## Generic stack

Implement `class Stack<T>` with `push(T)`, `Optional<T> pop()`, `Optional<T> peek()` and `int size()`. Commands: `push x`, `pop`, `peek`, `size`. Print the result of every command except `push`, with `empty` when pop or peek finds nothing.

```java starter
import java.util.*;

public class Main {
    static class Stack<T> {
        // your code here
        void push(T item) {}
        Optional<T> pop() { return Optional.empty(); }
        Optional<T> peek() { return Optional.empty(); }
        int size() { return 0; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Stack<String> stack = new Stack<>();
        while (in.hasNext()) {
            switch (in.next()) {
                case "push" -> stack.push(in.next());
                case "pop" -> System.out.println(stack.pop().orElse("empty"));
                case "peek" -> System.out.println(stack.peek().orElse("empty"));
                default -> System.out.println(stack.size());
            }
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class Stack<T> {
        private final List<T> items = new ArrayList<>();
        void push(T item) { items.add(item); }
        Optional<T> pop() { return items.isEmpty() ? Optional.empty() : Optional.of(items.remove(items.size() - 1)); }
        Optional<T> peek() { return items.isEmpty() ? Optional.empty() : Optional.of(items.get(items.size() - 1)); }
        int size() { return items.size(); }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Stack<String> stack = new Stack<>();
        while (in.hasNext()) {
            switch (in.next()) {
                case "push" -> stack.push(in.next());
                case "pop" -> System.out.println(stack.pop().orElse("empty"));
                case "peek" -> System.out.println(stack.peek().orElse("empty"));
                default -> System.out.println(stack.size());
            }
        }
    }
}
```

```tests
in:
push a
push b
peek
pop
size
out:
b
b
1
---
in:
pop
peek
size
out:
empty
empty
0
---
in:
push x
pop
pop
out:
x
empty
```

<!-- explain -->
**Theory.** `Stack<T>` is written once for every element type; `new Stack<String>()` fixes `T`, so pushing an `Integer` would not compile. `Optional` puts "maybe empty" into the return type.

**Practice.** Delegate to a private `ArrayList`: the top of the stack is the last element. Check `isEmpty()` before removing so no exception is thrown.
<!-- /task -->

<!-- task -->
## Sealed payments

Define `sealed interface Payment` with records `Cash(long amount)`, `Card(long amount, String last4)` and `Transfer(long amount, String bank)`, and an interface method `long fee()`: cash 0, card 2% rounded down, transfer 2500. Lines are `cash 50000`, `card 120000 4242` or `transfer 75000 BCA`. Print a description with a pattern switch (`cash 50000 fee 0`, `card ****4242 120000 fee 2400`, `transfer BCA 75000 fee 2500`), then `fees <total>`.

```java starter
import java.util.*;

public class Main {
    // your code here

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        long fees = 0;
        while (in.hasNextLine()) {
            String[] p = in.nextLine().split(" ");
            System.out.println(String.join("/", p));
        }
        System.out.println("fees " + fees);
    }
}
```

```java solution
import java.util.*;

public class Main {
    sealed interface Payment permits Cash, Card, Transfer {
        long fee();
    }
    record Cash(long amount) implements Payment {
        public long fee() { return 0; }
    }
    record Card(long amount, String last4) implements Payment {
        public long fee() { return amount * 2 / 100; }
    }
    record Transfer(long amount, String bank) implements Payment {
        public long fee() { return 2500; }
    }

    static Payment parse(String[] p) {
        long amount = Long.parseLong(p[1]);
        return switch (p[0]) {
            case "cash" -> new Cash(amount);
            case "card" -> new Card(amount, p[2]);
            default -> new Transfer(amount, p[2]);
        };
    }

    static String describe(Payment pay) {
        return switch (pay) {
            case Cash c -> "cash " + c.amount();
            case Card c -> "card ****" + c.last4() + " " + c.amount();
            case Transfer t -> "transfer " + t.bank() + " " + t.amount();
        } + " fee " + pay.fee();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        long fees = 0;
        while (in.hasNextLine()) {
            Payment pay = parse(in.nextLine().split(" "));
            System.out.println(describe(pay));
            fees += pay.fee();
        }
        System.out.println("fees " + fees);
    }
}
```

```tests
in:
cash 50000
out:
cash 50000 fee 0
fees 0
---
in:
card 120000 4242
transfer 75000 BCA
out:
card ****4242 120000 fee 2400
transfer BCA 75000 fee 2500
fees 4900
---
in:
card 99 1111
cash 1
out:
card ****1111 99 fee 1
cash 1 fee 0
fees 1
```

<!-- explain -->
**Theory.** The interface method `fee()` is polymorphic behaviour each record implements; the sealed hierarchy lets a pattern `switch` cover every type without a `default`, and adding a fourth payment type would break the build until `describe` handles it.

**Practice.** Record methods implementing an interface must be `public`. `amount * 2 / 100` multiplies first so integer division rounds down at the end.
<!-- /task -->
