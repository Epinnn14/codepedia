---
title: Exam: Memory, references and mutability
---

<!-- quiz -->
1. What does `List<String> b = a;` copy?
   - [ ] The list
   - [x] The reference only
   - [ ] Each string
   > Both names now refer to one list.
2. Why copy a list passed into a constructor?
   - [x] So the caller cannot change the object’s state later
   - [ ] For speed
   - [ ] Lists cannot be stored
   > This is a defensive copy.
3. What is wrong with `date.plusDays(1);` on its own?
   - [ ] Nothing
   - [x] The new date is discarded; LocalDate is immutable
   - [ ] It throws
   > Assign the result.
<!-- /quiz -->

<!-- task -->
## Immutable updates

A todo is `record Todo(int id, String title, boolean done)`. The first line lists titles separated by `;` (ids start at 1). Each later line is `done <id>`, `rename <id> <title…>` or `remove <id>`; apply each by building a **new** list (unknown ids change nothing). Print the original list and the final list, one todo per line as `id title [x]` or `id title [ ]`, with a `===` line between them.

```java starter
import java.util.*;

public class Main {
    record Todo(int id, String title, boolean done) {}

    static List<Todo> apply(List<Todo> todos, String command) {
        // your code here
        return todos;
    }

    static void print(List<Todo> todos) {
        for (Todo t : todos) System.out.println(t.id() + " " + t.title() + (t.done() ? " [x]" : " [ ]"));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Todo> original = new ArrayList<>();
        String[] titles = in.nextLine().split(";");
        for (int i = 0; i < titles.length; i++) original.add(new Todo(i + 1, titles[i], false));
        List<Todo> todos = List.copyOf(original);
        while (in.hasNextLine()) todos = apply(todos, in.nextLine());
        print(original);
        System.out.println("===");
        print(todos);
    }
}
```

```java solution
import java.util.*;

public class Main {
    record Todo(int id, String title, boolean done) {}

    static List<Todo> apply(List<Todo> todos, String command) {
        String[] p = command.split(" ", 3);
        int id = Integer.parseInt(p[1]);
        return switch (p[0]) {
            case "done" -> todos.stream().map(t -> t.id() == id ? new Todo(id, t.title(), true) : t).toList();
            case "rename" -> todos.stream().map(t -> t.id() == id ? new Todo(id, p[2], t.done()) : t).toList();
            case "remove" -> todos.stream().filter(t -> t.id() != id).toList();
            default -> todos;
        };
    }

    static void print(List<Todo> todos) {
        for (Todo t : todos) System.out.println(t.id() + " " + t.title() + (t.done() ? " [x]" : " [ ]"));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Todo> original = new ArrayList<>();
        String[] titles = in.nextLine().split(";");
        for (int i = 0; i < titles.length; i++) original.add(new Todo(i + 1, titles[i], false));
        List<Todo> todos = List.copyOf(original);
        while (in.hasNextLine()) todos = apply(todos, in.nextLine());
        print(original);
        System.out.println("===");
        print(todos);
    }
}
```

```tests
in:
Buy rice;Call grandma
done 2
rename 1 Buy rice and eggs
out:
1 Buy rice [ ]
2 Call grandma [ ]
===
1 Buy rice and eggs [ ]
2 Call grandma [x]
---
in:
a;b;c
remove 2
done 3
out:
1 a [ ]
2 b [ ]
3 c [ ]
===
1 a [ ]
3 c [x]
---
in:
x
done 9
remove 7
out:
1 x [ ]
===
1 x [ ]
```

<!-- explain -->
**Theory.** A record is immutable, so "changing" a todo means creating a new one; streams with `map` and `filter` build new lists and leave the input untouched. That is why printing `original` at the end still shows the first state.

**Practice.** `split(" ", 3)` keeps the rest of a rename (which may contain spaces) as one piece. Unchanged todos are reused as-is, which keeps updates cheap.
<!-- /task -->

<!-- task -->
## Defensive team

Implement `class Team` that copies the list given to its constructor, exposes members only through an unmodifiable `members()` view, and has `add(String)`. The program builds a team from the first line, then changes the original list with the second line's names, then tries to add `Eve` through `members()`. Print the team, `blocked` or `allowed`, and the team again after `team.add("Zed")`.

```java starter
import java.util.*;

public class Main {
    static class Team {
        // your code here
        Team(List<String> names) {}
        List<String> members() { return new ArrayList<>(); }
        void add(String name) {}
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<String> names = new ArrayList<>(Arrays.asList(in.nextLine().split(" ")));
        Team team = new Team(names);
        names.addAll(Arrays.asList(in.nextLine().split(" ")));
        System.out.println(team.members());
        try {
            team.members().add("Eve");
            System.out.println("allowed");
        } catch (UnsupportedOperationException e) {
            System.out.println("blocked");
        }
        team.add("Zed");
        System.out.println(team.members());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class Team {
        private final List<String> members;
        Team(List<String> names) { members = new ArrayList<>(names); }
        List<String> members() { return Collections.unmodifiableList(members); }
        void add(String name) { members.add(name); }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<String> names = new ArrayList<>(Arrays.asList(in.nextLine().split(" ")));
        Team team = new Team(names);
        names.addAll(Arrays.asList(in.nextLine().split(" ")));
        System.out.println(team.members());
        try {
            team.members().add("Eve");
            System.out.println("allowed");
        } catch (UnsupportedOperationException e) {
            System.out.println("blocked");
        }
        team.add("Zed");
        System.out.println(team.members());
    }
}
```

```tests
in:
Ana Budi
Mallory
out:
[Ana, Budi]
blocked
[Ana, Budi, Zed]
---
in:
X
Y Z
out:
[X]
blocked
[X, Zed]
---
in:
A B C
D
out:
[A, B, C]
blocked
[A, B, C, Zed]
```

<!-- explain -->
**Theory.** Storing the caller's list directly would share it (aliasing), so later changes outside the class would leak in. Copying on the way in and returning `Collections.unmodifiableList` on the way out keep the team's state under its own control.

**Practice.** The view still reflects later changes made through `add`, because it wraps the same private list; only modification through the view is blocked.
<!-- /task -->
