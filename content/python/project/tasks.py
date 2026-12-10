"""Task Notes: a small command-line to-do list.

Reads one command per line from standard input, for example:
    add Buy rice #home !high
    list
    done 1
    stats
Type "help" for every command.
"""
import json
import sys
from dataclasses import asdict, dataclass, field

PRIORITIES = {"high": 0, "normal": 1, "low": 2}


@dataclass
class Task:
    id: int
    title: str
    priority: str = "normal"
    tags: list[str] = field(default_factory=list)
    done: bool = False

    def line(self) -> str:
        box = "[x]" if self.done else "[ ]"
        mark = {"high": "!", "normal": " ", "low": "."}[self.priority]
        tags = " ".join("#" + t for t in self.tags)
        return f"{self.id:>3} {box} {mark} {self.title}" + (f"  {tags}" if tags else "")


class TaskError(Exception):
    """A problem with a command, shown to the user without a traceback."""


class TaskList:
    def __init__(self) -> None:
        self.tasks: dict[int, Task] = {}
        self.next_id = 1

    def add(self, words: list[str]) -> Task:
        title, tags, priority = [], [], "normal"
        for w in words:
            if w.startswith("#") and len(w) > 1:
                tags.append(w[1:].lower())
            elif w.startswith("!") and w[1:] in PRIORITIES:
                priority = w[1:]
            else:
                title.append(w)
        if not title:
            raise TaskError("a task needs a title")
        task = Task(self.next_id, " ".join(title), priority, tags)
        self.tasks[task.id] = task
        self.next_id += 1
        return task

    def get(self, text: str) -> Task:
        try:
            return self.tasks[int(text.lstrip("#"))]
        except (ValueError, KeyError):
            raise TaskError(f"no task {text}") from None

    def remove(self, text: str) -> Task:
        return self.tasks.pop(self.get(text).id)

    def sorted(self, tasks=None) -> list[Task]:
        tasks = self.tasks.values() if tasks is None else tasks
        return sorted(tasks, key=lambda t: (t.done, PRIORITIES[t.priority], t.id))

    def find(self, word: str) -> list[Task]:
        word = word.lower()
        return [t for t in self.sorted() if word in t.title.lower() or word in t.tags]

    def stats(self) -> list[str]:
        total = len(self.tasks)
        done = sum(t.done for t in self.tasks.values())
        share = round(100 * done / total) if total else 0
        lines = [f"{total} tasks, {done} done, {total - done} to do ({share}% complete)"]
        tags: dict[str, int] = {}
        for t in self.tasks.values():
            for tag in t.tags:
                tags[tag] = tags.get(tag, 0) + 1
        for tag, n in sorted(tags.items(), key=lambda kv: (-kv[1], kv[0])):
            lines.append(f"  #{tag}: {n}")
        return lines


HELP = """\
add <title> [#tag] [!high|!low]   add a task
list [#tag]                       show tasks, unfinished first
done <id> / undo <id>             mark finished or unfinished
remove <id>                       delete a task
find <word>                       search titles and tags
stats                             count tasks by status and tag
export                            print each task as one line of JSON
help                              show this list"""


def run(tasks: TaskList, command: str, args: list[str]) -> list[str]:
    """Carries out one command and returns the lines to print."""
    if command == "add":
        t = tasks.add(args)
        return [f"added {t.id}: {t.title}"]
    if command == "list":
        shown = tasks.sorted()
        if args:
            tag = args[0].lstrip("#").lower()
            shown = [t for t in shown if tag in t.tags]
        return [t.line() for t in shown] or ["(no tasks)"]
    if command in ("done", "undo"):
        if not args:
            raise TaskError(f"usage: {command} <id>")
        t = tasks.get(args[0])
        t.done = command == "done"
        return [f"{'finished' if t.done else 'reopened'} {t.id}: {t.title}"]
    if command == "remove":
        if not args:
            raise TaskError("usage: remove <id>")
        t = tasks.remove(args[0])
        return [f"removed {t.id}: {t.title}"]
    if command == "find":
        if not args:
            raise TaskError("usage: find <word>")
        return [t.line() for t in tasks.find(args[0])] or [f"nothing matches {args[0]!r}"]
    if command == "stats":
        return tasks.stats()
    if command == "export":
        return [json.dumps(asdict(t)) for t in tasks.sorted()] or ["(no tasks)"]
    if command == "help":
        return HELP.splitlines()
    raise TaskError(f"unknown command {command!r}, type help")


def main() -> None:
    tasks = TaskList()
    for raw in sys.stdin:
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        print(">", line)
        command, *args = line.split()
        try:
            for out in run(tasks, command.lower(), args):
                print(out)
        except TaskError as e:
            print("error:", e)
    print("bye")


if __name__ == "__main__":
    main()
