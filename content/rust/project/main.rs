//! Task Notes: a small command-line to-do list.
//!
//! Reads one command per line from standard input, for example `add Buy rice #home !high`,
//! `list`, `done 1` or `stats`. Type `help` for every command.

use std::collections::BTreeMap;
use std::fmt;
use std::io::{self, BufRead};

const PRIORITIES: [&str; 3] = ["high", "normal", "low"];

const HELP: &str = "\
add <title> [#tag] [!high|!low]   add a task
list [#tag]                       show tasks, unfinished first
done <id> / undo <id>             mark finished or unfinished
remove <id>                       delete a task
find <word>                       search titles and tags
stats                             count tasks by status and tag
export                            print each task as one line of JSON
help                              show this list";

#[derive(Debug, Clone)]
struct Task {
    id: u32,
    title: String,
    priority: &'static str,
    tags: Vec<String>,
    done: bool,
}

impl Task {
    fn rank(&self) -> usize {
        PRIORITIES
            .iter()
            .position(|p| *p == self.priority)
            .unwrap_or(1)
    }

    fn line(&self) -> String {
        let mark = match self.priority {
            "high" => "!",
            "low" => ".",
            _ => " ",
        };
        let check = if self.done { "[x]" } else { "[ ]" };
        let tags: Vec<String> = self.tags.iter().map(|t| format!("#{t}")).collect();
        let mut out = format!("{:>3} {check} {mark} {}", self.id, self.title);
        if !tags.is_empty() {
            out += &format!("  {}", tags.join(" "));
        }
        out
    }

    fn json(&self) -> String {
        let tags: Vec<String> = self.tags.iter().map(|t| quote(t)).collect();
        format!(
            "{{\"id\":{},\"title\":{},\"priority\":{},\"tags\":[{}],\"done\":{}}}",
            self.id,
            quote(&self.title),
            quote(self.priority),
            tags.join(","),
            self.done
        )
    }
}

/// A problem with a command, shown to the user as an "error:" line.
#[derive(Debug)]
struct TaskError(String);

impl fmt::Display for TaskError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}

impl std::error::Error for TaskError {}

fn fail<T>(message: impl Into<String>) -> Result<T, TaskError> {
    Err(TaskError(message.into()))
}

#[derive(Default)]
struct TaskList {
    tasks: BTreeMap<u32, Task>, // ids only grow, so key order is insertion order
    next_id: u32,
}

impl TaskList {
    fn add(&mut self, words: &[&str]) -> Result<&Task, TaskError> {
        let mut title = Vec::new();
        let mut tags = Vec::new();
        let mut priority = "normal";
        for w in words {
            if let Some(tag) = w.strip_prefix('#').filter(|t| !t.is_empty()) {
                tags.push(tag.to_lowercase());
            } else if let Some(p) = w
                .strip_prefix('!')
                .and_then(|p| PRIORITIES.iter().find(|k| **k == p))
            {
                priority = p;
            } else {
                title.push(*w);
            }
        }
        if title.is_empty() {
            return fail("a task needs a title");
        }
        self.next_id += 1;
        let task = Task {
            id: self.next_id,
            title: title.join(" "),
            priority,
            tags,
            done: false,
        };
        Ok(self.tasks.entry(task.id).or_insert(task))
    }

    fn id_of(&self, text: &str) -> Result<u32, TaskError> {
        match text.strip_prefix('#').unwrap_or(text).parse::<u32>() {
            Ok(id) if self.tasks.contains_key(&id) => Ok(id),
            _ => fail(format!("no task {text}")),
        }
    }

    fn get_mut(&mut self, text: &str) -> Result<&mut Task, TaskError> {
        let id = self.id_of(text)?;
        Ok(self.tasks.get_mut(&id).expect("id_of checked it"))
    }

    fn remove(&mut self, text: &str) -> Result<Task, TaskError> {
        let id = self.id_of(text)?;
        Ok(self.tasks.remove(&id).expect("id_of checked it"))
    }

    fn sorted(&self) -> Vec<&Task> {
        let mut all: Vec<&Task> = self.tasks.values().collect();
        all.sort_by_key(|t| (t.done, t.rank(), t.id));
        all
    }

    fn find(&self, word: &str) -> Vec<&Task> {
        let w = word.to_lowercase();
        self.sorted()
            .into_iter()
            .filter(|t| t.title.to_lowercase().contains(&w) || t.tags.contains(&w))
            .collect()
    }

    fn stats(&self) -> Vec<String> {
        let total = self.tasks.len();
        let done = self.tasks.values().filter(|t| t.done).count();
        let share = if total == 0 {
            0
        } else {
            (100 * done + total / 2) / total
        };
        let mut lines = vec![format!(
            "{total} tasks, {done} done, {} to do ({share}% complete)",
            total - done
        )];
        let mut counts: BTreeMap<&str, usize> = BTreeMap::new();
        for tag in self.tasks.values().flat_map(|t| &t.tags) {
            *counts.entry(tag).or_insert(0) += 1;
        }
        let mut ordered: Vec<(&str, usize)> = counts.into_iter().collect();
        ordered.sort_by(|a, b| b.1.cmp(&a.1)); // stable: ties stay alphabetical
        lines.extend(ordered.iter().map(|(tag, n)| format!("  #{tag}: {n}")));
        lines
    }
}

fn quote(s: &str) -> String {
    format!("\"{}\"", s.replace('\\', "\\\\").replace('"', "\\\""))
}

fn lines(tasks: &[&Task], empty: &str) -> Vec<String> {
    if tasks.is_empty() {
        vec![empty.to_string()]
    } else {
        tasks.iter().map(|t| t.line()).collect()
    }
}

/// Carries out one command and returns the lines to print.
fn run(tasks: &mut TaskList, command: &str, args: &[&str]) -> Result<Vec<String>, TaskError> {
    let first = args.first().copied();
    match command {
        "add" => {
            let t = tasks.add(args)?;
            Ok(vec![format!("added {}: {}", t.id, t.title)])
        }
        "list" => {
            let mut shown = tasks.sorted();
            if let Some(word) = first {
                let tag = word.strip_prefix('#').unwrap_or(word).to_lowercase();
                shown.retain(|t| t.tags.contains(&tag));
            }
            Ok(lines(&shown, "(no tasks)"))
        }
        "done" | "undo" => {
            let Some(text) = first else {
                return fail(format!("usage: {command} <id>"));
            };
            let t = tasks.get_mut(text)?;
            t.done = command == "done";
            let verb = if t.done { "finished" } else { "reopened" };
            Ok(vec![format!("{verb} {}: {}", t.id, t.title)])
        }
        "remove" => {
            let Some(text) = first else {
                return fail("usage: remove <id>");
            };
            let t = tasks.remove(text)?;
            Ok(vec![format!("removed {}: {}", t.id, t.title)])
        }
        "find" => {
            let Some(word) = first else {
                return fail("usage: find <word>");
            };
            Ok(lines(
                &tasks.find(word),
                &format!("nothing matches '{word}'"),
            ))
        }
        "stats" => Ok(tasks.stats()),
        "export" => {
            let all = tasks.sorted();
            if all.is_empty() {
                Ok(vec!["(no tasks)".to_string()])
            } else {
                Ok(all.iter().map(|t| t.json()).collect())
            }
        }
        "help" => Ok(HELP.lines().map(String::from).collect()),
        _ => fail(format!("unknown command '{command}', type help")),
    }
}

fn main() {
    let mut tasks = TaskList::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.expect("stdin is readable");
        let line = raw.trim();
        if line.is_empty() || line.starts_with("//") {
            continue;
        }
        println!("> {line}");
        let words: Vec<&str> = line.split_whitespace().collect();
        match run(&mut tasks, &words[0].to_lowercase(), &words[1..]) {
            Ok(out) => out.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("bye");
}
