---
title: Memory, references and mutability
level: advanced
minutes: 25
summary: Stack and heap, primitives versus references, aliasing, defensive copies, immutable objects and collections, and how the garbage collector frees memory.
---

## Primitives and references

Local primitive variables (`int`, `double`, …) hold their value directly. Every object lives on the **heap**, and a variable of an object type holds a **reference** to it. Assigning or passing a reference copies the reference, so two variables can point at the same object (**aliasing**): a change through one is visible through the other.

<!-- diagram: names-objects -->

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        int a = 5;
        int b = a;
        b++;
        System.out.println(a + " " + b);

        List<String> cart = new ArrayList<>(List.of("tea"));
        List<String> same = cart;
        same.add("cake");
        System.out.println(cart + " " + (cart == same));

        List<String> other = new ArrayList<>(cart);
        other.add("rice");
        System.out.println(cart + " " + other + " " + (cart == other) + " " + cart.equals(List.of("tea", "cake")));
    }
}
```
```output
5 6
[tea, cake] true
[tea, cake] [tea, cake, rice] false true
```

`new ArrayList<>(cart)` makes a **shallow copy**: a new list holding the same element references. That is enough for strings, which are immutable, but a list of mutable objects would still share those objects.

## Defensive copies

A class that stores a list it was given, or returns its internal list, lets outside code change its state behind its back. Copy on the way in and hand out unmodifiable views on the way out.

<!-- diagram: shallow-copy -->

```java run
import java.util.*;

public class Main {
    static class Team {
        private final List<String> members;
        Team(List<String> members) { this.members = new ArrayList<>(members); } // copy in
        List<String> members() { return Collections.unmodifiableList(members); }  // read-only view out
        void add(String name) { members.add(name); }
    }

    static class LeakyTeam {
        final List<String> members;
        LeakyTeam(List<String> members) { this.members = members; }
    }

    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Ana", "Budi"));
        Team safe = new Team(names);
        LeakyTeam leaky = new LeakyTeam(names);
        names.add("Mallory");
        System.out.println(safe.members() + " " + leaky.members);
        try {
            safe.members().add("Eve");
        } catch (UnsupportedOperationException e) {
            System.out.println("cannot change the team from outside");
        }
    }
}
```
```output
[Ana, Budi] [Ana, Budi, Mallory]
cannot change the team from outside
```

## Immutable objects

An object whose fields are all `final` and never expose mutable internals is **immutable**: it can be shared freely, used as a map key, and passed between threads without locks. `String`, `Integer`, `LocalDate`, `BigDecimal` and every record with immutable fields are immutable. To "change" one, methods return a new object.

```java run
import java.time.LocalDate;
import java.util.List;

public class Main {
    record Todo(int id, String title, boolean done) {
        Todo finish() { return new Todo(id, title, true); }
        Todo rename(String newTitle) { return new Todo(id, newTitle, done); }
    }

    public static void main(String[] args) {
        Todo t = new Todo(1, "Buy rice", false);
        Todo finished = t.finish();
        System.out.println(t + "\n" + finished);

        LocalDate day = LocalDate.of(2026, 8, 17);
        day.plusDays(1); // the result is thrown away
        System.out.println(day + " " + day.plusDays(1));

        List<Todo> todos = List.of(t, new Todo(2, "Call grandma", false));
        List<Todo> updated = todos.stream().map(x -> x.id() == 2 ? x.finish() : x).toList();
        System.out.println(updated.get(1).done() + " " + todos.get(1).done() + " " + (updated.get(0) == todos.get(0)));
    }
}
```
```output
Todo[id=1, title=Buy rice, done=false]
Todo[id=1, title=Buy rice, done=true]
2026-08-17 2026-08-18
true false true
```

`day.plusDays(1)` on its own line does nothing useful: immutable methods return the new value, and ignoring it is a common bug that tools such as IntelliJ flag.

## Garbage collection

Java frees memory automatically. The **garbage collector** finds objects that no live reference can reach and reclaims their space. Memory "leaks" in Java are references kept by accident: an ever-growing static list or cache, listeners never removed, a long-lived map keyed by objects that should have died. `WeakHashMap` holds keys without keeping them alive. Primitives in arrays (`int[]`) use far less memory than boxed `Integer` lists.

<!-- quiz -->
1. After `List<String> b = a; b.add("x");`, what is in `a`?
   - [ ] Unchanged
   - [x] It contains "x": both names refer to one list
   - [ ] A copy
   > Assignment copies the reference.
2. What does `new ArrayList<>(list)` copy?
   - [ ] The list and every element deeply
   - [x] The list structure; elements are shared
   - [ ] Nothing
   > It is a shallow copy.
3. Why is `date.plusDays(1);` alone a bug?
   - [ ] plusDays is deprecated
   - [x] LocalDate is immutable; the new date is discarded
   - [ ] It throws
   > Assign the result: `date = date.plusDays(1)`.
4. What causes most memory leaks in Java?
   - [ ] Forgetting free()
   - [x] References kept by accident, such as a growing cache
   - [ ] Using records
   > Reachable objects are never collected.
<!-- /quiz -->
