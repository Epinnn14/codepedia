// Task Notes: a small command-line to-do list.
//
// Reads one command per line from standard input, for example "add Buy rice #home !high",
// "list", "done 1" or "stats". Type "help" for every command.
#include <algorithm>
#include <array>
#include <cctype>
#include <charconv>
#include <format>
#include <iostream>
#include <map>
#include <optional>
#include <ranges>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <variant>
#include <vector>

namespace {

constexpr std::array<std::string_view, 3> PRIORITIES = {"high", "normal", "low"};
constexpr std::array<std::string_view, 3> MARKS = {"!", " ", "."};

constexpr std::array<std::string_view, 8> HELP = {
    "add <title> [#tag] [!high|!low]   add a task",
    "list [#tag]                       show tasks, unfinished first",
    "done <id> / undo <id>             mark finished or unfinished",
    "remove <id>                       delete a task",
    "find <word>                       search titles and tags",
    "stats                             count tasks by status and tag",
    "export                            print each task as one line of JSON",
    "help                              show this list",
};

std::string lower(std::string s) {
    for (char &c : s) {
        c = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
    }
    return s;
}

std::string quote(std::string_view s) {
    std::string out = "\"";
    for (char c : s) {
        if (c == '"' || c == '\\') {
            out += '\\';
        }
        out += c;
    }
    return out + '"';
}

struct Task {
    int id = 0;
    std::string title;
    int priority = 1; // index into PRIORITIES
    std::vector<std::string> tags;
    bool done = false;

    bool has_tag(const std::string &tag) const {
        return std::ranges::find(tags, tag) != tags.end();
    }

    std::string line() const {
        std::string out =
            std::format("{:>3} {} {} {}", id, done ? "[x]" : "[ ]", MARKS[priority], title);
        for (std::size_t i = 0; i < tags.size(); ++i) {
            out += (i == 0 ? "  #" : " #") + tags[i];
        }
        return out;
    }

    std::string json() const {
        std::string tag_list;
        for (const auto &t : tags) {
            tag_list += (tag_list.empty() ? "" : ",") + quote(t);
        }
        return std::format(R"({{"id":{},"title":{},"priority":{},"tags":[{}],"done":{}}})", id,
                           quote(title), quote(PRIORITIES[priority]), tag_list, done);
    }
};

// A problem with a command, shown to the user as an "error:" line.
struct Error {
    std::string message;
};

using Lines = std::vector<std::string>;
using Result = std::variant<Lines, Error>;

class TaskList {
  public:
    std::variant<const Task *, Error> add(const std::vector<std::string> &words) {
        Task task;
        std::string title;
        for (const auto &w : words) {
            std::string rest = w.size() > 1 ? w.substr(1) : "";
            auto priority = std::ranges::find(PRIORITIES, rest);
            if (w[0] == '#' && !rest.empty()) {
                task.tags.push_back(lower(rest));
            } else if (w[0] == '!' && priority != PRIORITIES.end()) {
                task.priority = static_cast<int>(priority - PRIORITIES.begin());
            } else {
                title += (title.empty() ? "" : " ") + w;
            }
        }
        if (title.empty()) {
            return Error{"a task needs a title"};
        }
        task.id = next_id_++;
        task.title = title;
        auto [it, inserted] = tasks_.emplace(task.id, std::move(task));
        return &it->second;
    }

    Task *get(std::string_view text) {
        if (text.starts_with('#')) {
            text.remove_prefix(1);
        }
        int id = 0;
        auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), id);
        if (error != std::errc() || end != text.data() + text.size()) {
            return nullptr;
        }
        auto it = tasks_.find(id);
        return it == tasks_.end() ? nullptr : &it->second;
    }

    void remove(int id) {
        tasks_.erase(id);
    }

    std::vector<const Task *> sorted() const {
        std::vector<const Task *> all;
        for (const auto &[id, task] : tasks_) {
            all.push_back(&task);
        }
        std::ranges::sort(all, {},
                          [](const Task *t) { return std::tuple(t->done, t->priority, t->id); });
        return all;
    }

    Lines stats() const {
        auto total = tasks_.size();
        auto done = std::ranges::count_if(tasks_, [](const auto &kv) { return kv.second.done; });
        auto share =
            total == 0 ? 0 : (100 * done + static_cast<long>(total) / 2) / static_cast<long>(total);
        Lines lines = {std::format("{} tasks, {} done, {} to do ({}% complete)", total, done,
                                   total - done, share)};
        std::map<std::string, int> counts;
        for (const auto &[id, task] : tasks_) {
            for (const auto &tag : task.tags) {
                ++counts[tag];
            }
        }
        std::vector<std::pair<std::string, int>> ordered(counts.begin(), counts.end());
        std::ranges::stable_sort(ordered, std::greater{}, &std::pair<std::string, int>::second);
        for (const auto &[tag, n] : ordered) {
            lines.push_back(std::format("  #{}: {}", tag, n));
        }
        return lines;
    }

  private:
    std::map<int, Task> tasks_; // ids only grow, so key order is insertion order
    int next_id_ = 1;
};

Lines show(const std::vector<const Task *> &tasks, const std::string &empty) {
    if (tasks.empty()) {
        return {empty};
    }
    Lines out;
    for (const Task *t : tasks) {
        out.push_back(t->line());
    }
    return out;
}

// Carries out one command and returns the lines to print, or an error.
Result run(TaskList &tasks, const std::string &command, const std::vector<std::string> &args) {
    const std::string *first = args.empty() ? nullptr : &args[0];
    if (command == "add") {
        auto added = tasks.add(args);
        if (auto err = std::get_if<Error>(&added)) {
            return *err;
        }
        const Task *t = std::get<const Task *>(added);
        return Lines{std::format("added {}: {}", t->id, t->title)};
    }
    if (command == "list") {
        auto shown = tasks.sorted();
        if (first) {
            std::string tag = lower(first->starts_with('#') ? first->substr(1) : *first);
            std::erase_if(shown, [&](const Task *t) { return !t->has_tag(tag); });
        }
        return show(shown, "(no tasks)");
    }
    if (command == "done" || command == "undo") {
        if (!first) {
            return Error{"usage: " + command + " <id>"};
        }
        Task *t = tasks.get(*first);
        if (!t) {
            return Error{"no task " + *first};
        }
        t->done = command == "done";
        return Lines{std::format("{} {}: {}", t->done ? "finished" : "reopened", t->id, t->title)};
    }
    if (command == "remove") {
        if (!first) {
            return Error{"usage: remove <id>"};
        }
        Task *t = tasks.get(*first);
        if (!t) {
            return Error{"no task " + *first};
        }
        std::string message = std::format("removed {}: {}", t->id, t->title);
        tasks.remove(t->id);
        return Lines{message};
    }
    if (command == "find") {
        if (!first) {
            return Error{"usage: find <word>"};
        }
        std::string word = lower(*first);
        auto found = tasks.sorted();
        std::erase_if(found, [&](const Task *t) {
            return lower(t->title).find(word) == std::string::npos && !t->has_tag(word);
        });
        return show(found, "nothing matches '" + *first + "'");
    }
    if (command == "stats") {
        return tasks.stats();
    }
    if (command == "export") {
        auto all = tasks.sorted();
        if (all.empty()) {
            return Lines{"(no tasks)"};
        }
        Lines out;
        for (const Task *t : all) {
            out.push_back(t->json());
        }
        return out;
    }
    if (command == "help") {
        return Lines(HELP.begin(), HELP.end());
    }
    return Error{"unknown command '" + command + "', type help"};
}

std::string trim(const std::string &s) {
    auto first = s.find_first_not_of(" \t\r");
    if (first == std::string::npos) {
        return "";
    }
    return s.substr(first, s.find_last_not_of(" \t\r") - first + 1);
}

} // namespace

int main() {
    TaskList tasks;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::string line = trim(raw);
        if (line.empty() || line.starts_with("//")) {
            continue;
        }
        std::cout << "> " << line << '\n';
        std::istringstream in(line);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        std::string command = lower(words[0]);
        words.erase(words.begin());
        auto result = run(tasks, command, words);
        if (auto lines = std::get_if<Lines>(&result)) {
            for (const auto &l : *lines) {
                std::cout << l << '\n';
            }
        } else {
            std::cout << "error: " << std::get<Error>(result).message << '\n';
        }
    }
    std::cout << "bye\n";
}
