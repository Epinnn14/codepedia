/*
 * Task Notes: a small command-line to-do list.
 *
 * Reads one command per line from standard input, for example "add Buy rice #home !high",
 * "list", "done 1" or "stats". Type "help" for every command.
 */
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_TASKS = 100, MAX_TAGS = 8, MAX_WORDS = 32, TEXT_SIZE = 128, TAG_SIZE = 32 };

static const char *const PRIORITIES[] = {"high", "normal", "low"};
static const char *const MARKS[] = {"!", " ", "."};

static const char *const HELP[] = {
    "add <title> [#tag] [!high|!low]   add a task",
    "list [#tag]                       show tasks, unfinished first",
    "done <id> / undo <id>             mark finished or unfinished",
    "remove <id>                       delete a task",
    "find <word>                       search titles and tags",
    "stats                             count tasks by status and tag",
    "export                            print each task as one line of JSON",
    "help                              show this list",
};

typedef struct {
    int id;
    char title[TEXT_SIZE];
    int priority; /* index into PRIORITIES */
    char tags[MAX_TAGS][TAG_SIZE];
    int tag_count;
    bool done;
} Task;

typedef struct {
    Task items[MAX_TASKS];
    int count;
    int next_id;
} TaskList;

/* ---- helpers ---- */

static void lower(char *s) {
    for (; *s; s++) {
        *s = (char)tolower((unsigned char)*s);
    }
}

static int priority_index(const char *name) {
    for (int i = 0; i < 3; i++) {
        if (strcmp(PRIORITIES[i], name) == 0) {
            return i;
        }
    }
    return -1;
}

static bool has_tag(const Task *t, const char *tag) {
    for (int i = 0; i < t->tag_count; i++) {
        if (strcmp(t->tags[i], tag) == 0) {
            return true;
        }
    }
    return false;
}

static void print_line(const Task *t) {
    printf("%3d %s %s %s", t->id, t->done ? "[x]" : "[ ]", MARKS[t->priority], t->title);
    for (int i = 0; i < t->tag_count; i++) {
        printf("%s#%s", i == 0 ? "  " : " ", t->tags[i]);
    }
    printf("\n");
}

static void print_quoted(const char *s) {
    putchar('"');
    for (; *s; s++) {
        if (*s == '"' || *s == '\\') {
            putchar('\\');
        }
        putchar(*s);
    }
    putchar('"');
}

static void print_json(const Task *t) {
    printf("{\"id\":%d,\"title\":", t->id);
    print_quoted(t->title);
    printf(",\"priority\":");
    print_quoted(PRIORITIES[t->priority]);
    printf(",\"tags\":[");
    for (int i = 0; i < t->tag_count; i++) {
        if (i > 0) {
            putchar(',');
        }
        print_quoted(t->tags[i]);
    }
    printf("],\"done\":%s}\n", t->done ? "true" : "false");
}

/* ---- the task list: never prints, returns NULL or an error message ---- */

static const char *list_add(TaskList *list, char **words, int n, Task **added) {
    Task t = {.priority = 1};
    for (int i = 0; i < n; i++) {
        const char *w = words[i];
        if (w[0] == '#' && w[1] != '\0' && t.tag_count < MAX_TAGS) {
            snprintf(t.tags[t.tag_count], TAG_SIZE, "%s", w + 1);
            lower(t.tags[t.tag_count++]);
        } else if (w[0] == '!' && priority_index(w + 1) >= 0) {
            t.priority = priority_index(w + 1);
        } else {
            size_t used = strlen(t.title);
            snprintf(t.title + used, sizeof t.title - used, "%s%s", used ? " " : "", w);
        }
    }
    if (t.title[0] == '\0') {
        return "a task needs a title";
    }
    if (list->count == MAX_TASKS) {
        return "the list is full";
    }
    t.id = ++list->next_id;
    list->items[list->count] = t;
    *added = &list->items[list->count++];
    return NULL;
}

static int list_index(const TaskList *list, const char *text) {
    if (text[0] == '#') {
        text++;
    }
    char *end;
    long id = strtol(text, &end, 10);
    if (end == text || *end != '\0') {
        return -1;
    }
    for (int i = 0; i < list->count; i++) {
        if (list->items[i].id == id) {
            return i;
        }
    }
    return -1;
}

static int by_display_order(const void *a, const void *b) {
    const Task *x = *(const Task *const *)a, *y = *(const Task *const *)b;
    if (x->done != y->done) {
        return x->done - y->done;
    }
    if (x->priority != y->priority) {
        return x->priority - y->priority;
    }
    return x->id - y->id;
}

/* fills out with pointers to the tasks in display order and returns how many */
static int list_sorted(TaskList *list, Task **out) {
    for (int i = 0; i < list->count; i++) {
        out[i] = &list->items[i];
    }
    qsort(out, (size_t)list->count, sizeof out[0], by_display_order);
    return list->count;
}

typedef struct {
    const char *tag;
    int count;
} TagCount;

static int by_count_then_name(const void *a, const void *b) {
    const TagCount *x = a, *y = b;
    if (x->count != y->count) {
        return y->count - x->count;
    }
    return strcmp(x->tag, y->tag);
}

/* ---- commands ---- */

static void print_tasks(Task **tasks, int n, const char *empty) {
    if (n == 0) {
        printf("%s\n", empty);
    }
    for (int i = 0; i < n; i++) {
        print_line(tasks[i]);
    }
}

/* carries out one command; returns NULL or an error message for "error:" */
static const char *run(TaskList *list, const char *command, char **args, int n, char *buf,
                       size_t size) {
    const char *first = n > 0 ? args[0] : NULL;
    Task *shown[MAX_TASKS];

    if (strcmp(command, "add") == 0) {
        Task *t;
        const char *err = list_add(list, args, n, &t);
        if (err) {
            return err;
        }
        printf("added %d: %s\n", t->id, t->title);
    } else if (strcmp(command, "list") == 0) {
        int total = list_sorted(list, shown), k = 0;
        char tag[TAG_SIZE] = "";
        if (first) {
            snprintf(tag, sizeof tag, "%s", first[0] == '#' ? first + 1 : first);
            lower(tag);
        }
        for (int i = 0; i < total; i++) {
            if (!first || has_tag(shown[i], tag)) {
                shown[k++] = shown[i];
            }
        }
        print_tasks(shown, k, "(no tasks)");
    } else if (strcmp(command, "done") == 0 || strcmp(command, "undo") == 0) {
        if (!first) {
            snprintf(buf, size, "usage: %s <id>", command);
            return buf;
        }
        int i = list_index(list, first);
        if (i < 0) {
            snprintf(buf, size, "no task %s", first);
            return buf;
        }
        Task *t = &list->items[i];
        t->done = strcmp(command, "done") == 0;
        printf("%s %d: %s\n", t->done ? "finished" : "reopened", t->id, t->title);
    } else if (strcmp(command, "remove") == 0) {
        if (!first) {
            return "usage: remove <id>";
        }
        int i = list_index(list, first);
        if (i < 0) {
            snprintf(buf, size, "no task %s", first);
            return buf;
        }
        printf("removed %d: %s\n", list->items[i].id, list->items[i].title);
        memmove(&list->items[i], &list->items[i + 1],
                (size_t)(list->count - i - 1) * sizeof list->items[0]);
        list->count--;
    } else if (strcmp(command, "find") == 0) {
        if (!first) {
            return "usage: find <word>";
        }
        char word[TEXT_SIZE], title[TEXT_SIZE];
        snprintf(word, sizeof word, "%s", first);
        lower(word);
        int total = list_sorted(list, shown), k = 0;
        for (int i = 0; i < total; i++) {
            snprintf(title, sizeof title, "%s", shown[i]->title);
            lower(title);
            if (strstr(title, word) || has_tag(shown[i], word)) {
                shown[k++] = shown[i];
            }
        }
        snprintf(buf, size, "nothing matches '%s'", first);
        print_tasks(shown, k, buf);
    } else if (strcmp(command, "stats") == 0) {
        int done = 0;
        TagCount tags[MAX_TASKS * MAX_TAGS];
        int ntags = 0;
        for (int i = 0; i < list->count; i++) {
            const Task *t = &list->items[i];
            done += t->done;
            for (int j = 0; j < t->tag_count; j++) {
                int k = 0;
                while (k < ntags && strcmp(tags[k].tag, t->tags[j]) != 0) {
                    k++;
                }
                if (k == ntags) {
                    tags[ntags++] = (TagCount){t->tags[j], 0};
                }
                tags[k].count++;
            }
        }
        int total = list->count;
        int share = total == 0 ? 0 : (100 * done + total / 2) / total;
        printf("%d tasks, %d done, %d to do (%d%% complete)\n", total, done, total - done, share);
        qsort(tags, (size_t)ntags, sizeof tags[0], by_count_then_name);
        for (int i = 0; i < ntags; i++) {
            printf("  #%s: %d\n", tags[i].tag, tags[i].count);
        }
    } else if (strcmp(command, "export") == 0) {
        int total = list_sorted(list, shown);
        if (total == 0) {
            printf("(no tasks)\n");
        }
        for (int i = 0; i < total; i++) {
            print_json(shown[i]);
        }
    } else if (strcmp(command, "help") == 0) {
        for (size_t i = 0; i < sizeof HELP / sizeof HELP[0]; i++) {
            printf("%s\n", HELP[i]);
        }
    } else {
        snprintf(buf, size, "unknown command '%s', type help", command);
        return buf;
    }
    return NULL;
}

int main(void) {
    static TaskList list;
    char line[512];
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\r\n")] = '\0';
        char *start = line;
        while (isspace((unsigned char)*start)) {
            start++;
        }
        if (*start == '\0' || strncmp(start, "//", 2) == 0) {
            continue;
        }
        size_t len = strlen(start);
        while (len > 0 && isspace((unsigned char)start[len - 1])) {
            start[--len] = '\0';
        }
        printf("> %s\n", start);

        char *words[MAX_WORDS];
        int n = 0;
        for (char *w = strtok(start, " \t"); w && n < MAX_WORDS; w = strtok(NULL, " \t")) {
            words[n++] = w;
        }
        lower(words[0]);
        char message[TEXT_SIZE + 64];
        const char *err = run(&list, words[0], words + 1, n - 1, message, sizeof message);
        if (err) {
            printf("error: %s\n", err);
        }
    }
    printf("bye\n");
    return 0;
}
