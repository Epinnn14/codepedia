<?php
// Task Notes: a small command-line to-do list.
//
// Reads one command per line from standard input, for example "add Buy rice #home !high",
// "list", "done 1" or "stats". Type "help" for every command.
declare(strict_types=1);

enum Priority: string
{
    case High = 'high';
    case Normal = 'normal';
    case Low = 'low';

    public function mark(): string
    {
        return match ($this) {
            Priority::High => '!',
            Priority::Normal => ' ',
            Priority::Low => '.',
        };
    }

    public function rank(): int
    {
        return match ($this) {
            Priority::High => 0,
            Priority::Normal => 1,
            Priority::Low => 2,
        };
    }
}

// A problem with a command, shown to the user as an "error:" line.
final class TaskError extends RuntimeException {}

final class Task
{
    public bool $done = false;

    /** @param list<string> $tags */
    public function __construct(
        public readonly int $id,
        public readonly string $title,
        public readonly Priority $priority,
        public readonly array $tags,
    ) {}

    public function hasTag(string $tag): bool
    {
        return in_array($tag, $this->tags, true);
    }

    public function line(): string
    {
        $tags = $this->tags === [] ? '' : '  ' . implode(' ', array_map(fn($t) => "#$t", $this->tags));
        return sprintf('%3d %s %s %s%s', $this->id, $this->done ? '[x]' : '[ ]', $this->priority->mark(), $this->title, $tags);
    }

    public function json(): string
    {
        return json_encode([
            'id' => $this->id,
            'title' => $this->title,
            'priority' => $this->priority->value,
            'tags' => $this->tags,
            'done' => $this->done,
        ], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    }
}

// Owns the tasks. It never prints, so it is easy to test.
final class TaskList
{
    /** @var array<int, Task> ids only grow, so insertion order is id order */
    private array $tasks = [];
    private int $nextId = 1;

    /** @param list<string> $words */
    public function add(array $words): Task
    {
        $title = [];
        $tags = [];
        $priority = Priority::Normal;
        foreach ($words as $w) {
            $rest = substr($w, 1);
            if ($w[0] === '#' && $rest !== '') {
                $tags[] = strtolower($rest);
            } elseif ($w[0] === '!' && ($p = Priority::tryFrom($rest)) !== null) {
                $priority = $p;
            } else {
                $title[] = $w;
            }
        }
        if ($title === []) {
            throw new TaskError('a task needs a title');
        }
        $task = new Task($this->nextId++, implode(' ', $title), $priority, $tags);
        $this->tasks[$task->id] = $task;
        return $task;
    }

    public function get(string $text): Task
    {
        $digits = ltrim($text, '#');
        if (ctype_digit($digits) && isset($this->tasks[(int) $digits])) {
            return $this->tasks[(int) $digits];
        }
        throw new TaskError("no task $text");
    }

    public function remove(int $id): void
    {
        unset($this->tasks[$id]);
    }

    /** @return list<Task> */
    public function sorted(): array
    {
        $all = array_values($this->tasks);
        usort($all, fn(Task $a, Task $b) => [$a->done, $a->priority->rank(), $a->id] <=> [$b->done, $b->priority->rank(), $b->id]);
        return $all;
    }

    /** @return list<string> */
    public function stats(): array
    {
        $total = count($this->tasks);
        $done = count(array_filter($this->tasks, fn(Task $t) => $t->done));
        $share = $total === 0 ? 0 : intdiv(100 * $done + intdiv($total, 2), $total);
        $lines = ["$total tasks, $done done, " . ($total - $done) . " to do ($share% complete)"];
        $counts = [];
        foreach ($this->tasks as $task) {
            foreach ($task->tags as $tag) {
                $counts[$tag] = ($counts[$tag] ?? 0) + 1;
            }
        }
        ksort($counts, SORT_STRING);
        uksort($counts, fn($a, $b) => [$counts[$b], $a] <=> [$counts[$a], $b]);
        foreach ($counts as $tag => $n) {
            $lines[] = "  #$tag: $n";
        }
        return $lines;
    }
}

const HELP = [
    'add <title> [#tag] [!high|!low]   add a task',
    'list [#tag]                       show tasks, unfinished first',
    'done <id> / undo <id>             mark finished or unfinished',
    'remove <id>                       delete a task',
    'find <word>                       search titles and tags',
    'stats                             count tasks by status and tag',
    'export                            print each task as one line of JSON',
    'help                              show this list',
];

/**
 * @param list<Task> $tasks
 * @return list<string>
 */
function show(array $tasks, string $empty): array
{
    return $tasks === [] ? [$empty] : array_map(fn(Task $t) => $t->line(), $tasks);
}

/**
 * Carries out one command and returns the lines to print; problems are thrown as TaskError.
 * @param list<string> $args
 * @return list<string>
 */
function run(TaskList $tasks, string $command, array $args): array
{
    $first = $args[0] ?? null;
    switch ($command) {
        case 'add':
            $task = $tasks->add($args);
            return ["added {$task->id}: {$task->title}"];
        case 'list':
            $shown = $tasks->sorted();
            if ($first !== null) {
                $tag = strtolower(ltrim($first, '#'));
                $shown = array_values(array_filter($shown, fn(Task $t) => $t->hasTag($tag)));
            }
            return show($shown, '(no tasks)');
        case 'done':
        case 'undo':
            $task = $tasks->get($first ?? throw new TaskError("usage: $command <id>"));
            $task->done = $command === 'done';
            return [($task->done ? 'finished' : 'reopened') . " {$task->id}: {$task->title}"];
        case 'remove':
            $task = $tasks->get($first ?? throw new TaskError('usage: remove <id>'));
            $tasks->remove($task->id);
            return ["removed {$task->id}: {$task->title}"];
        case 'find':
            $word = strtolower($first ?? throw new TaskError('usage: find <word>'));
            $found = array_values(array_filter(
                $tasks->sorted(),
                fn(Task $t) => str_contains(strtolower($t->title), $word) || $t->hasTag($word),
            ));
            return show($found, "nothing matches '$first'");
        case 'stats':
            return $tasks->stats();
        case 'export':
            $all = $tasks->sorted();
            return $all === [] ? ['(no tasks)'] : array_map(fn(Task $t) => $t->json(), $all);
        case 'help':
            return HELP;
        default:
            throw new TaskError("unknown command '$command', type help");
    }
}

$tasks = new TaskList();
while (($raw = fgets(STDIN)) !== false) {
    $line = trim($raw);
    if ($line === '' || str_starts_with($line, '//')) {
        continue;
    }
    echo "> $line\n";
    $words = preg_split('/\s+/', $line);
    $command = strtolower(array_shift($words));
    try {
        foreach (run($tasks, $command, $words) as $out) {
            echo $out, "\n";
        }
    } catch (TaskError $e) {
        echo 'error: ', $e->getMessage(), "\n";
    }
}
echo "bye\n";
