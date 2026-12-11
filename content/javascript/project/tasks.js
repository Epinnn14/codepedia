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
const PRIORITIES = { high: 0, normal: 1, low: 2 };
const MARKS = { high: "!", normal: " ", low: "." };

class Task {
  constructor(id, title, priority = "normal", tags = [], done = false) {
    this.id = id;
    this.title = title;
    this.priority = priority;
    this.tags = tags;
    this.done = done;
  }

  line() {
    const box = this.done ? "[x]" : "[ ]";
    const tags = this.tags.map((t) => "#" + t).join(" ");
    return `${String(this.id).padStart(3)} ${box} ${MARKS[this.priority]} ${this.title}` + (tags ? `  ${tags}` : "");
  }
}

/** A problem with a command, shown to the user without a stack trace. */
class TaskError extends Error {
  name = "TaskError";
}

class TaskList {
  #tasks = new Map();
  #nextId = 1;

  add(words) {
    const title = [];
    const tags = [];
    let priority = "normal";
    for (const w of words) {
      if (w.startsWith("#") && w.length > 1) tags.push(w.slice(1).toLowerCase());
      else if (w.startsWith("!") && w.slice(1) in PRIORITIES) priority = w.slice(1);
      else title.push(w);
    }
    if (title.length === 0) throw new TaskError("a task needs a title");
    const task = new Task(this.#nextId++, title.join(" "), priority, tags);
    this.#tasks.set(task.id, task);
    return task;
  }

  get(text) {
    const task = this.#tasks.get(Number(text.replace(/^#/, "")));
    if (!task) throw new TaskError(`no task ${text}`);
    return task;
  }

  remove(text) {
    const task = this.get(text);
    this.#tasks.delete(task.id);
    return task;
  }

  sorted(tasks = this.#tasks.values()) {
    return [...tasks].sort(
      (a, b) => a.done - b.done || PRIORITIES[a.priority] - PRIORITIES[b.priority] || a.id - b.id,
    );
  }

  find(word) {
    word = word.toLowerCase();
    return this.sorted().filter((t) => t.title.toLowerCase().includes(word) || t.tags.includes(word));
  }

  stats() {
    const all = [...this.#tasks.values()];
    const total = all.length;
    const done = all.filter((t) => t.done).length;
    const share = total ? Math.round((100 * done) / total) : 0;
    const lines = [`${total} tasks, ${done} done, ${total - done} to do (${share}% complete)`];
    const tags = new Map();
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
function run(tasks, command, args) {
  switch (command) {
    case "add": {
      const t = tasks.add(args);
      return [`added ${t.id}: ${t.title}`];
    }
    case "list": {
      let shown = tasks.sorted();
      if (args.length) {
        const tag = args[0].replace(/^#/, "").toLowerCase();
        shown = shown.filter((t) => t.tags.includes(tag));
      }
      return shown.length ? shown.map((t) => t.line()) : ["(no tasks)"];
    }
    case "done":
    case "undo": {
      if (!args.length) throw new TaskError(`usage: ${command} <id>`);
      const t = tasks.get(args[0]);
      t.done = command === "done";
      return [`${t.done ? "finished" : "reopened"} ${t.id}: ${t.title}`];
    }
    case "remove": {
      if (!args.length) throw new TaskError("usage: remove <id>");
      const t = tasks.remove(args[0]);
      return [`removed ${t.id}: ${t.title}`];
    }
    case "find": {
      if (!args.length) throw new TaskError("usage: find <word>");
      const found = tasks.find(args[0]);
      return found.length ? found.map((t) => t.line()) : [`nothing matches '${args[0]}'`];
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

function main() {
  const tasks = new TaskList();
  let raw;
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
