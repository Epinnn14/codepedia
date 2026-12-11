// Task Notes: a small command-line to-do list.
//
// It reads one command per line from standard input, for example:
//
//	add Buy rice #home !high
//	list
//	done 1
//	stats
//
// Type "help" for every command.
package main

import (
	"bufio"
	"cmp"
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

var priorities = map[string]int{"high": 0, "normal": 1, "low": 2}
var marks = map[string]string{"high": "!", "normal": " ", "low": "."}

type Task struct {
	ID       int      `json:"id"`
	Title    string   `json:"title"`
	Priority string   `json:"priority"`
	Tags     []string `json:"tags"`
	Done     bool     `json:"done"`
}

func (t *Task) Line() string {
	box := "[ ]"
	if t.Done {
		box = "[x]"
	}
	line := fmt.Sprintf("%3d %s %s %s", t.ID, box, marks[t.Priority], t.Title)
	if len(t.Tags) > 0 {
		tags := make([]string, len(t.Tags))
		for i, tag := range t.Tags {
			tags[i] = "#" + tag
		}
		line += "  " + strings.Join(tags, " ")
	}
	return line
}

// TaskError is a problem with a command, shown to the user as an "error:" line.
type TaskError struct{ msg string }

func (e *TaskError) Error() string { return e.msg }

func fail(format string, args ...any) error { return &TaskError{fmt.Sprintf(format, args...)} }

type TaskList struct {
	tasks  map[int]*Task
	nextID int
}

func NewTaskList() *TaskList { return &TaskList{tasks: map[int]*Task{}, nextID: 1} }

func (l *TaskList) Add(words []string) (*Task, error) {
	var title []string
	tags := []string{}
	priority := "normal"
	for _, w := range words {
		rest := w[1:]
		_, known := priorities[rest]
		switch {
		case strings.HasPrefix(w, "#") && rest != "":
			tags = append(tags, strings.ToLower(rest))
		case strings.HasPrefix(w, "!") && known:
			priority = rest
		default:
			title = append(title, w)
		}
	}
	if len(title) == 0 {
		return nil, fail("a task needs a title")
	}
	t := &Task{ID: l.nextID, Title: strings.Join(title, " "), Priority: priority, Tags: tags}
	l.tasks[t.ID] = t
	l.nextID++
	return t, nil
}

func (l *TaskList) Get(text string) (*Task, error) {
	id, err := strconv.Atoi(strings.TrimPrefix(text, "#"))
	t, ok := l.tasks[id]
	if err != nil || !ok {
		return nil, fail("no task %s", text)
	}
	return t, nil
}

func (l *TaskList) Remove(text string) (*Task, error) {
	t, err := l.Get(text)
	if err != nil {
		return nil, err
	}
	delete(l.tasks, t.ID)
	return t, nil
}

func (l *TaskList) Sorted() []*Task {
	all := make([]*Task, 0, len(l.tasks))
	for _, t := range l.tasks {
		all = append(all, t)
	}
	slices.SortFunc(all, func(a, b *Task) int {
		return cmp.Or(
			cmp.Compare(boolInt(a.Done), boolInt(b.Done)),
			cmp.Compare(priorities[a.Priority], priorities[b.Priority]),
			cmp.Compare(a.ID, b.ID),
		)
	})
	return all
}

func boolInt(b bool) int {
	if b {
		return 1
	}
	return 0
}

func (l *TaskList) Find(word string) []*Task {
	word = strings.ToLower(word)
	var found []*Task
	for _, t := range l.Sorted() {
		if strings.Contains(strings.ToLower(t.Title), word) || slices.Contains(t.Tags, word) {
			found = append(found, t)
		}
	}
	return found
}

func (l *TaskList) Stats() []string {
	total, done := len(l.tasks), 0
	tags := map[string]int{}
	for _, t := range l.tasks {
		if t.Done {
			done++
		}
		for _, tag := range t.Tags {
			tags[tag]++
		}
	}
	share := 0
	if total > 0 {
		share = (200*done + total) / (2 * total) // rounded percentage
	}
	lines := []string{fmt.Sprintf("%d tasks, %d done, %d to do (%d%% complete)", total, done, total-done, share)}
	names := make([]string, 0, len(tags))
	for tag := range tags {
		names = append(names, tag)
	}
	slices.SortFunc(names, func(a, b string) int { return cmp.Or(cmp.Compare(tags[b], tags[a]), cmp.Compare(a, b)) })
	for _, tag := range names {
		lines = append(lines, fmt.Sprintf("  #%s: %d", tag, tags[tag]))
	}
	return lines
}

const help = `add <title> [#tag] [!high|!low]   add a task
list [#tag]                       show tasks, unfinished first
done <id> / undo <id>             mark finished or unfinished
remove <id>                       delete a task
find <word>                       search titles and tags
stats                             count tasks by status and tag
export                            print each task as one line of JSON
help                              show this list`

func lines(tasks []*Task, empty string) []string {
	if len(tasks) == 0 {
		return []string{empty}
	}
	out := make([]string, len(tasks))
	for i, t := range tasks {
		out[i] = t.Line()
	}
	return out
}

// run carries out one command and returns the lines to print.
func run(l *TaskList, command string, args []string) ([]string, error) {
	switch command {
	case "add":
		t, err := l.Add(args)
		if err != nil {
			return nil, err
		}
		return []string{fmt.Sprintf("added %d: %s", t.ID, t.Title)}, nil
	case "list":
		shown := l.Sorted()
		if len(args) > 0 {
			tag := strings.ToLower(strings.TrimPrefix(args[0], "#"))
			shown = slices.DeleteFunc(shown, func(t *Task) bool { return !slices.Contains(t.Tags, tag) })
		}
		return lines(shown, "(no tasks)"), nil
	case "done", "undo":
		if len(args) == 0 {
			return nil, fail("usage: %s <id>", command)
		}
		t, err := l.Get(args[0])
		if err != nil {
			return nil, err
		}
		t.Done = command == "done"
		verb := "reopened"
		if t.Done {
			verb = "finished"
		}
		return []string{fmt.Sprintf("%s %d: %s", verb, t.ID, t.Title)}, nil
	case "remove":
		if len(args) == 0 {
			return nil, fail("usage: remove <id>")
		}
		t, err := l.Remove(args[0])
		if err != nil {
			return nil, err
		}
		return []string{fmt.Sprintf("removed %d: %s", t.ID, t.Title)}, nil
	case "find":
		if len(args) == 0 {
			return nil, fail("usage: find <word>")
		}
		return lines(l.Find(args[0]), fmt.Sprintf("nothing matches '%s'", args[0])), nil
	case "stats":
		return l.Stats(), nil
	case "export":
		all := l.Sorted()
		if len(all) == 0 {
			return []string{"(no tasks)"}, nil
		}
		out := make([]string, len(all))
		for i, t := range all {
			b, _ := json.Marshal(t)
			out[i] = string(b)
		}
		return out, nil
	case "help":
		return strings.Split(help, "\n"), nil
	}
	return nil, fail("unknown command '%s', type help", command)
}

func main() {
	l := NewTaskList()
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		line := strings.TrimSpace(sc.Text())
		if line == "" || strings.HasPrefix(line, "//") {
			continue
		}
		fmt.Println(">", line)
		fields := strings.Fields(line)
		out, err := run(l, strings.ToLower(fields[0]), fields[1:])
		var te *TaskError
		if errors.As(err, &te) {
			fmt.Println("error:", te)
			continue
		}
		for _, s := range out {
			fmt.Println(s)
		}
	}
	fmt.Println("bye")
}
