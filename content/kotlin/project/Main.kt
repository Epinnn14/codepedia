// Task Notes: a small command-line to-do list.
//
// Reads one command per line from standard input, for example "add Buy rice #home !high",
// "list", "done 1" or "stats". Type "help" for every command.

val PRIORITIES = mapOf("high" to 0, "normal" to 1, "low" to 2)
val MARKS = mapOf("high" to "!", "normal" to " ", "low" to ".")

val HELP = listOf(
    "add <title> [#tag] [!high|!low]   add a task",
    "list [#tag]                       show tasks, unfinished first",
    "done <id> / undo <id>             mark finished or unfinished",
    "remove <id>                       delete a task",
    "find <word>                       search titles and tags",
    "stats                             count tasks by status and tag",
    "export                            print each task as one line of JSON",
    "help                              show this list",
)

/** A problem with a command, shown to the user as an "error:" line. */
class TaskException(message: String) : Exception(message)

fun jsonString(s: String) = buildString {
    append('"')
    for (c in s) {
        when (c) {
            '"' -> append("\\\"")
            '\\' -> append("\\\\")
            '\n' -> append("\\n")
            else -> append(c)
        }
    }
    append('"')
}

class Task(val id: Int, val title: String, val priority: String, val tags: List<String>) {
    var done = false

    fun hasTag(tag: String) = tag in tags

    fun line(): String {
        val tagText = if (tags.isEmpty()) "" else "  " + tags.joinToString(" ") { "#$it" }
        return "%3d %s %s %s%s".format(id, if (done) "[x]" else "[ ]", MARKS.getValue(priority), title, tagText)
    }

    fun json() = "{\"id\":$id,\"title\":${jsonString(title)},\"priority\":\"$priority\"," +
        "\"tags\":[${tags.joinToString(",") { jsonString(it) }}],\"done\":$done}"
}

/** Owns the tasks. It never prints, so it is easy to test. */
class TaskList {
    private val tasks = linkedMapOf<Int, Task>() // ids only grow, so insertion order is id order
    private var nextId = 1

    fun add(words: List<String>): Task {
        val title = mutableListOf<String>()
        val tags = mutableListOf<String>()
        var priority = "normal"
        for (w in words) {
            val rest = w.drop(1)
            when {
                w.startsWith("#") && rest.isNotEmpty() -> tags += rest.lowercase()
                w.startsWith("!") && rest in PRIORITIES -> priority = rest
                else -> title += w
            }
        }
        if (title.isEmpty()) throw TaskException("a task needs a title")
        val task = Task(nextId++, title.joinToString(" "), priority, tags.toList())
        tasks[task.id] = task
        return task
    }

    fun get(text: String): Task {
        val digits = text.removePrefix("#")
        val id = if (digits.all { it.isDigit() }) digits.toIntOrNull() else null
        return id?.let { tasks[it] } ?: throw TaskException("no task $text")
    }

    fun remove(id: Int) {
        tasks.remove(id)
    }

    fun sorted(): List<Task> = tasks.values.sortedWith(
        compareBy<Task>({ it.done }, { PRIORITIES.getValue(it.priority) }, { it.id }),
    )

    fun stats(): List<String> {
        val total = tasks.size
        val done = tasks.values.count { it.done }
        val share = if (total == 0) 0 else (100 * done + total / 2) / total
        val counts = tasks.values.flatMap { it.tags }.groupingBy { it }.eachCount()
        val ordered = counts.entries.sortedWith(compareBy({ -it.value }, { it.key }))
        return listOf("$total tasks, $done done, ${total - done} to do ($share% complete)") +
            ordered.map { (tag, n) -> "  #$tag: $n" }
    }
}

fun show(tasks: List<Task>, empty: String) = if (tasks.isEmpty()) listOf(empty) else tasks.map { it.line() }

/** Carries out one command and returns the lines to print; problems are thrown as TaskException. */
fun run(tasks: TaskList, command: String, args: List<String>): List<String> {
    val first = args.firstOrNull()
    return when (command) {
        "add" -> {
            val task = tasks.add(args)
            listOf("added ${task.id}: ${task.title}")
        }
        "list" -> {
            val tag = first?.removePrefix("#")?.lowercase()
            show(tasks.sorted().filter { tag == null || it.hasTag(tag) }, "(no tasks)")
        }
        "done", "undo" -> {
            val task = tasks.get(first ?: throw TaskException("usage: $command <id>"))
            task.done = command == "done"
            listOf("${if (task.done) "finished" else "reopened"} ${task.id}: ${task.title}")
        }
        "remove" -> {
            val task = tasks.get(first ?: throw TaskException("usage: remove <id>"))
            tasks.remove(task.id)
            listOf("removed ${task.id}: ${task.title}")
        }
        "find" -> {
            val word = (first ?: throw TaskException("usage: find <word>")).lowercase()
            val found = tasks.sorted().filter { word in it.title.lowercase() || it.hasTag(word) }
            show(found, "nothing matches '$first'")
        }
        "stats" -> tasks.stats()
        "export" -> tasks.sorted().map { it.json() }.ifEmpty { listOf("(no tasks)") }
        "help" -> HELP
        else -> throw TaskException("unknown command '$command', type help")
    }
}

fun main() {
    val tasks = TaskList()
    for (raw in generateSequence(::readlnOrNull)) {
        val line = raw.trim()
        if (line.isEmpty() || line.startsWith("//")) continue
        println("> $line")
        val words = line.split(Regex("\\s+"))
        try {
            run(tasks, words[0].lowercase(), words.drop(1)).forEach(::println)
        } catch (e: TaskException) {
            println("error: ${e.message}")
        }
    }
    println("bye")
}
