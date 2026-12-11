/**
 * Task Notes: a small command-line to-do list.
 *
 * Reads one command per line from standard input, for example:
 *   add Buy rice #home !high
 *   list
 *   done 1
 *   stats
 * Type "help" for every command.
 */
const PRIORITIES = { high: 0, normal: 1, low: 2 } as const;
type Priority = keyof typeof PRIORITIES;
const MARKS: Record<Priority, string> = { high: "!", normal: " ", low: "." };

const isPriority = (word: string): word is Priority => word in PRIORITIES;

class Task {
  constructor(
    readonly id: number,
    public title: string,
    public priority: Priority = "normal",
    public tags: string[] = [],
    public done = false,
  ) {}

  line(): string {
    const box = this.done ? "[x]" : "[ ]";
    const tags = this.tags.map((t) => "#" + t).join(" ");
    return `${String(this.id).padStart(3)} ${box} ${MARKS[this.priority]} ${this.title}` + (tags ? `  ${tags}` : "");
  }
}

/** A problem with a command, shown to the user without a stack trace. */
class TaskError extends Error {
  override name = "TaskError";
}

class TaskList {
  readonly #tasks = new Map<number, Task>();
  #nextId = 1;

  add(words: readonly string[]): Task {
    const title: string[] = [];
    const tags: string[] = [];
    let priority: Priority = "normal";
    for (const w of words) {
      const rest = w.slice(1);
      if (w.startsWith("#") && rest.length > 0) tags.push(rest.toLowerCase());
      else if (w.startsWith("!") && isPriority(rest)) priority = rest;
      else title.push(w);
    }
    if (title.length === 0) throw new TaskError("a task needs a title");
    const task = new Task(this.#nextId++, title.join(" "), priority, tags);
    this.#tasks.set(task.id, task);
    return task;
  }

  get(text: string): Task {
    const task = this.#tasks.get(Number(text.replace(/^#/, "")));
    if (!task) throw new TaskError(`no task ${text}`);
    return task;
  }

  remove(text: string): Task {
    const task = this.get(text);
    this.#tasks.delete(task.id);
    return task;
  }

  sorted(tasks: Iterable<Task> = this.#tasks.values()): Task[] {
    return [...tasks].sort(
      (a, b) => Number(a.done) - Number(b.done) || PRIORITIES[a.priority] - PRIORITIES[b.priority] || a.id - b.id,
    );
  }

  find(word: string): Task[] {
    const w = word.toLowerCase();
    return this.sorted().filter((t) => t.title.toLowerCase().includes(w) || t.tags.includes(w));
  }

  stats(): string[] {
    const all = [...this.#tasks.values()];
    const total = all.length;
    const done = all.filter((t) => t.done).length;
    const share = total ? Math.round((100 * done) / total) : 0;
    const lines = [`${total} tasks, ${done} done, ${total - done} to do (${share}% complete)`];
    const tags = new Map<string, number>();
    for (const t of all) for (const tag of t.tags) tags.set(tag, (tags.get(tag) ?? 0) + 1);
    const ordered = [...tags].sort(([a, n], [b, m]) => m - n || a.localeCompare(b));
    for (const [tag, n] of ordered) lines.push(`  #${tag}: ${n}`);
    return lines;
  }
}

const HELP = `\
add <title> [#tag] [!high|!low]   add a task
list [#tag]                       show tasks, unfinished first
done <id> / undo <id>             mark finished or unfinished
remove <id>                       delete a task
find <word>                       search titles and tags
stats                             count tasks by status and tag
export                            print each task as one line of JSON
help                              show this list`;

/** Carries out one command and returns the lines to print. */
function run(tasks: TaskList, command: string, args: string[]): string[] {
  const [first] = args;
  switch (command) {
    case "add": {
      const t = tasks.add(args);
      return [`added ${t.id}: ${t.title}`];
    }
    case "list": {
      let shown = tasks.sorted();
      if (first !== undefined) {
        const tag = first.replace(/^#/, "").toLowerCase();
        shown = shown.filter((t) => t.tags.includes(tag));
      }
      return shown.length ? shown.map((t) => t.line()) : ["(no tasks)"];
    }
    case "done":
    case "undo": {
      if (first === undefined) throw new TaskError(`usage: ${command} <id>`);
      const t = tasks.get(first);
      t.done = command === "done";
      return [`${t.done ? "finished" : "reopened"} ${t.id}: ${t.title}`];
    }
    case "remove": {
      if (first === undefined) throw new TaskError("usage: remove <id>");
      const t = tasks.remove(first);
      return [`removed ${t.id}: ${t.title}`];
    }
    case "find": {
      if (first === undefined) throw new TaskError("usage: find <word>");
      const found = tasks.find(first);
      return found.length ? found.map((t) => t.line()) : [`nothing matches '${first}'`];
    }
    case "stats":
      return tasks.stats();
    case "export": {
      const all = tasks.sorted();
      return all.length ? all.map((t) => JSON.stringify(t)) : ["(no tasks)"];
    }
    case "help":
      return HELP.split("\n");
    default:
      throw new TaskError(`unknown command '${command}', type help`);
  }
}

function main(): void {
  const tasks = new TaskList();
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const line = raw.trim();
    if (!line || line.startsWith("//")) continue;
    console.log(">", line);
    const [command, ...args] = line.split(/\s+/);
    try {
      for (const out of run(tasks, command.toLowerCase(), args)) console.log(out);
    } catch (e) {
      if (!(e instanceof TaskError)) throw e;
      console.log("error:", e.message);
    }
  }
  console.log("bye");
}

main();
