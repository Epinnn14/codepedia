// Task Notes: a small command-line to-do list.
//
// Reads one command per line from standard input, for example "add Buy rice #home !high",
// "list", "done 1" or "stats". Type "help" for every command.
using System.Text;

var tasks = new TaskList();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string line = raw.Trim();
    if (line.Length == 0 || line.StartsWith("//"))
        continue;
    Console.WriteLine($"> {line}");
    string[] words = line.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    try
    {
        foreach (string output in Commands.Run(tasks, words[0].ToLowerInvariant(), words[1..]))
            Console.WriteLine(output);
    }
    catch (TaskException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine("bye");

enum Priority { High, Normal, Low }

// A problem with a command, shown to the user as an "error:" line.
class TaskException(string message) : Exception(message);

class TodoTask(int id, string title, Priority priority, IReadOnlyList<string> tags)
{
    public int Id { get; } = id;
    public string Title { get; } = title;
    public Priority Priority { get; } = priority;
    public IReadOnlyList<string> Tags { get; } = tags;
    public bool Done { get; set; }

    public bool HasTag(string tag) => Tags.Contains(tag);

    public string Line()
    {
        string mark = Priority switch
        {
            Priority.High => "!",
            Priority.Low => ".",
            _ => " ",
        };
        string tags = Tags.Count == 0 ? "" : "  " + string.Join(" ", Tags.Select(t => "#" + t));
        return $"{Id,3} {(Done ? "[x]" : "[ ]")} {mark} {Title}{tags}";
    }

    public string Json()
    {
        string tags = string.Join(",", Tags.Select(Text.Quote));
        string done = Done ? "true" : "false";
        return $$"""{"id":{{Id}},"title":{{Text.Quote(Title)}},"priority":{{Text.Quote(Priority.ToString().ToLowerInvariant())}},"tags":[{{tags}}],"done":{{done}}}""";
    }
}

// Owns the tasks. It never prints, so it is easy to test.
class TaskList
{
    private readonly SortedDictionary<int, TodoTask> _tasks = new(); // ids only grow
    private int _nextId = 1;

    public int Count => _tasks.Count;

    public TodoTask Add(IEnumerable<string> words)
    {
        var titleWords = new List<string>();
        var tags = new List<string>();
        Priority priority = Priority.Normal;
        foreach (string w in words)
        {
            string rest = w[1..];
            if (w[0] == '#' && rest.Length > 0)
                tags.Add(rest.ToLowerInvariant());
            else if (w[0] == '!' && rest is "high" or "normal" or "low")
                priority = rest switch { "high" => Priority.High, "low" => Priority.Low, _ => Priority.Normal };
            else
                titleWords.Add(w);
        }
        if (titleWords.Count == 0)
            throw new TaskException("a task needs a title");
        var task = new TodoTask(_nextId++, string.Join(" ", titleWords), priority, tags);
        _tasks.Add(task.Id, task);
        return task;
    }

    public TodoTask Get(string text)
    {
        string digits = text.StartsWith('#') ? text[1..] : text;
        if (digits.All(char.IsAsciiDigit) && int.TryParse(digits, out int id) && _tasks.TryGetValue(id, out var task))
            return task;
        throw new TaskException($"no task {text}");
    }

    public void Remove(int id) => _tasks.Remove(id);

    public List<TodoTask> Sorted() =>
        _tasks.Values.OrderBy(t => t.Done).ThenBy(t => t.Priority).ThenBy(t => t.Id).ToList();

    public List<string> Stats()
    {
        int total = _tasks.Count;
        int done = _tasks.Values.Count(t => t.Done);
        int share = total == 0 ? 0 : (100 * done + total / 2) / total;
        var lines = new List<string> { $"{total} tasks, {done} done, {total - done} to do ({share}% complete)" };
        var counts = new SortedDictionary<string, int>(StringComparer.Ordinal);
        foreach (string tag in _tasks.Values.SelectMany(t => t.Tags))
            counts[tag] = counts.GetValueOrDefault(tag) + 1;
        lines.AddRange(counts.OrderByDescending(kv => kv.Value).Select(kv => $"  #{kv.Key}: {kv.Value}"));
        return lines;
    }
}

static class Commands
{
    private static readonly string[] Help =
    [
        "add <title> [#tag] [!high|!low]   add a task",
        "list [#tag]                       show tasks, unfinished first",
        "done <id> / undo <id>             mark finished or unfinished",
        "remove <id>                       delete a task",
        "find <word>                       search titles and tags",
        "stats                             count tasks by status and tag",
        "export                            print each task as one line of JSON",
        "help                              show this list",
    ];

    // Carries out one command and returns the lines to print; problems are thrown as TaskException.
    public static IEnumerable<string> Run(TaskList tasks, string command, string[] args)
    {
        string? first = args.Length > 0 ? args[0] : null;
        switch (command)
        {
            case "add":
                TodoTask added = tasks.Add(args);
                return [$"added {added.Id}: {added.Title}"];
            case "list":
                var shown = tasks.Sorted();
                if (first is not null)
                {
                    string tag = first.TrimStart('#').ToLowerInvariant();
                    shown = shown.Where(t => t.HasTag(tag)).ToList();
                }
                return Show(shown, "(no tasks)");
            case "done" or "undo":
                TodoTask task = tasks.Get(first ?? throw new TaskException($"usage: {command} <id>"));
                task.Done = command == "done";
                return [$"{(task.Done ? "finished" : "reopened")} {task.Id}: {task.Title}"];
            case "remove":
                TodoTask gone = tasks.Get(first ?? throw new TaskException("usage: remove <id>"));
                tasks.Remove(gone.Id);
                return [$"removed {gone.Id}: {gone.Title}"];
            case "find":
                string word = (first ?? throw new TaskException("usage: find <word>")).ToLowerInvariant();
                var found = tasks.Sorted().Where(t => t.Title.ToLowerInvariant().Contains(word) || t.HasTag(word)).ToList();
                return Show(found, $"nothing matches '{first}'");
            case "stats":
                return tasks.Stats();
            case "export":
                var all = tasks.Sorted();
                return all.Count == 0 ? ["(no tasks)"] : all.Select(t => t.Json());
            case "help":
                return Help;
            default:
                throw new TaskException($"unknown command '{command}', type help");
        }
    }

    private static IEnumerable<string> Show(List<TodoTask> tasks, string empty) =>
        tasks.Count == 0 ? [empty] : tasks.Select(t => t.Line());
}

static class Text
{
    public static string Quote(string s)
    {
        var sb = new StringBuilder("\"");
        foreach (char c in s)
        {
            if (c is '"' or '\\')
                sb.Append('\\');
            sb.Append(c);
        }
        return sb.Append('"').ToString();
    }
}
