import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.*;
import java.util.stream.Collectors;

/**
 * Task Notes: a small command-line to-do list.
 *
 * <p>Reads one command per line from standard input, for example {@code add Buy rice #home !high},
 * {@code list}, {@code done 1} or {@code stats}. Type {@code help} for every command.
 */
public class Main {
    static final Map<String, Integer> PRIORITIES = Map.of("high", 0, "normal", 1, "low", 2);
    static final Map<String, String> MARKS = Map.of("high", "!", "normal", " ", "low", ".");

    static final class Task {
        final int id;
        final String title;
        final String priority;
        final List<String> tags;
        boolean done;

        Task(int id, String title, String priority, List<String> tags) {
            this.id = id;
            this.title = title;
            this.priority = priority;
            this.tags = List.copyOf(tags);
        }

        String line() {
            String tagText = tags.stream().map(t -> "#" + t).collect(Collectors.joining(" "));
            return String.format("%3d %s %s %s", id, done ? "[x]" : "[ ]", MARKS.get(priority), title)
                + (tagText.isEmpty() ? "" : "  " + tagText);
        }

        String json() {
            String tagList = tags.stream().map(Main::quote).collect(Collectors.joining(","));
            return "{\"id\":" + id + ",\"title\":" + quote(title) + ",\"priority\":" + quote(priority)
                + ",\"tags\":[" + tagList + "],\"done\":" + done + "}";
        }
    }

    /** A problem with a command, shown to the user as an "error:" line. */
    static final class TaskException extends Exception {
        TaskException(String message) { super(message); }
    }

    static final class TaskList {
        private final Map<Integer, Task> tasks = new LinkedHashMap<>();
        private int nextId = 1;

        Task add(List<String> words) throws TaskException {
            List<String> title = new ArrayList<>();
            List<String> tags = new ArrayList<>();
            String priority = "normal";
            for (String w : words) {
                String rest = w.substring(1);
                if (w.startsWith("#") && !rest.isEmpty()) tags.add(rest.toLowerCase());
                else if (w.startsWith("!") && PRIORITIES.containsKey(rest)) priority = rest;
                else title.add(w);
            }
            if (title.isEmpty()) throw new TaskException("a task needs a title");
            Task task = new Task(nextId++, String.join(" ", title), priority, tags);
            tasks.put(task.id, task);
            return task;
        }

        Task get(String text) throws TaskException {
            try {
                Task task = tasks.get(Integer.parseInt(text.replaceFirst("^#", "")));
                if (task != null) return task;
            } catch (NumberFormatException e) {
                // reported below
            }
            throw new TaskException("no task " + text);
        }

        Task remove(String text) throws TaskException {
            return tasks.remove(get(text).id);
        }

        List<Task> sorted() {
            List<Task> all = new ArrayList<>(tasks.values());
            all.sort(Comparator.comparing((Task t) -> t.done)
                .thenComparing(t -> PRIORITIES.get(t.priority))
                .thenComparingInt(t -> t.id));
            return all;
        }

        List<Task> find(String word) {
            String w = word.toLowerCase();
            return sorted().stream().filter(t -> t.title.toLowerCase().contains(w) || t.tags.contains(w)).toList();
        }

        List<String> stats() {
            int total = tasks.size();
            long done = tasks.values().stream().filter(t -> t.done).count();
            long share = total == 0 ? 0 : Math.round(100.0 * done / total);
            List<String> lines = new ArrayList<>();
            lines.add(total + " tasks, " + done + " done, " + (total - done) + " to do (" + share + "% complete)");
            Map<String, Integer> tagCounts = new TreeMap<>();
            for (Task t : tasks.values()) for (String tag : t.tags) tagCounts.merge(tag, 1, Integer::sum);
            tagCounts.entrySet().stream()
                .sorted(Map.Entry.<String, Integer>comparingByValue().reversed())
                .forEach(e -> lines.add("  #" + e.getKey() + ": " + e.getValue()));
            return lines;
        }
    }

    static final String HELP = """
        add <title> [#tag] [!high|!low]   add a task
        list [#tag]                       show tasks, unfinished first
        done <id> / undo <id>             mark finished or unfinished
        remove <id>                       delete a task
        find <word>                       search titles and tags
        stats                             count tasks by status and tag
        export                            print each task as one line of JSON
        help                              show this list""";

    static String quote(String s) {
        return "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }

    static List<String> lines(List<Task> tasks, String empty) {
        return tasks.isEmpty() ? List.of(empty) : tasks.stream().map(Task::line).toList();
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(TaskList tasks, String command, List<String> args) throws TaskException {
        String first = args.isEmpty() ? null : args.get(0);
        switch (command) {
            case "add" -> {
                Task t = tasks.add(args);
                return List.of("added " + t.id + ": " + t.title);
            }
            case "list" -> {
                List<Task> shown = tasks.sorted();
                if (first != null) {
                    String tag = first.replaceFirst("^#", "").toLowerCase();
                    shown = shown.stream().filter(t -> t.tags.contains(tag)).toList();
                }
                return lines(shown, "(no tasks)");
            }
            case "done", "undo" -> {
                if (first == null) throw new TaskException("usage: " + command + " <id>");
                Task t = tasks.get(first);
                t.done = command.equals("done");
                return List.of((t.done ? "finished " : "reopened ") + t.id + ": " + t.title);
            }
            case "remove" -> {
                if (first == null) throw new TaskException("usage: remove <id>");
                Task t = tasks.remove(first);
                return List.of("removed " + t.id + ": " + t.title);
            }
            case "find" -> {
                if (first == null) throw new TaskException("usage: find <word>");
                return lines(tasks.find(first), "nothing matches '" + first + "'");
            }
            case "stats" -> {
                return tasks.stats();
            }
            case "export" -> {
                List<Task> all = tasks.sorted();
                return all.isEmpty() ? List.of("(no tasks)") : all.stream().map(Task::json).toList();
            }
            case "help" -> {
                return List.of(HELP.split("\n"));
            }
            default -> throw new TaskException("unknown command '" + command + "', type help");
        }
    }

    public static void main(String[] args) throws IOException {
        TaskList tasks = new TaskList();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.strip();
            if (line.isEmpty() || line.startsWith("//")) continue;
            System.out.println("> " + line);
            List<String> words = Arrays.asList(line.split("\\s+"));
            try {
                for (String out : run(tasks, words.get(0).toLowerCase(), words.subList(1, words.size()))) {
                    System.out.println(out);
                }
            } catch (TaskException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("bye");
    }
}
