# frozen_string_literal: true

# Task Notes: a small command-line to-do list.
#
# Reads one command per line from standard input, for example "add Buy rice #home !high",
# "list", "done 1" or "stats". Type "help" for every command.
require "json"

PRIORITIES = { "high" => 0, "normal" => 1, "low" => 2 }.freeze
MARKS = { "high" => "!", "normal" => " ", "low" => "." }.freeze

HELP = [
  "add <title> [#tag] [!high|!low]   add a task",
  "list [#tag]                       show tasks, unfinished first",
  "done <id> / undo <id>             mark finished or unfinished",
  "remove <id>                       delete a task",
  "find <word>                       search titles and tags",
  "stats                             count tasks by status and tag",
  "export                            print each task as one line of JSON",
  "help                              show this list",
].freeze

# A problem with a command, shown to the user as an "error:" line.
class TaskError < StandardError; end

class Task
  attr_reader :id, :title, :priority, :tags
  attr_accessor :done

  def initialize(id:, title:, priority:, tags:)
    @id = id
    @title = title
    @priority = priority
    @tags = tags.freeze
    @done = false
  end

  def tag?(tag) = tags.include?(tag)

  def line
    tag_text = tags.empty? ? "" : "  " + tags.map { |t| "##{t}" }.join(" ")
    format("%3d %s %s %s%s", id, done ? "[x]" : "[ ]", MARKS[priority], title, tag_text)
  end

  def json = JSON.generate({ id:, title:, priority:, tags:, done: })
end

# Owns the tasks. It never prints, so it is easy to test.
class TaskList
  def initialize
    @tasks = {} # ids only grow, so insertion order is id order
    @next_id = 1
  end

  def add(words)
    title = []
    tags = []
    priority = "normal"
    words.each do |w|
      rest = w[1..]
      if w.start_with?("#") && !rest.empty?
        tags << rest.downcase
      elsif w.start_with?("!") && PRIORITIES.key?(rest)
        priority = rest
      else
        title << w
      end
    end
    raise TaskError, "a task needs a title" if title.empty?

    task = Task.new(id: @next_id, title: title.join(" "), priority:, tags:)
    @next_id += 1
    @tasks[task.id] = task
  end

  def get(text)
    digits = text.delete_prefix("#")
    task = digits.match?(/\A\d+\z/) && @tasks[digits.to_i]
    task || raise(TaskError, "no task #{text}")
  end

  def remove(id) = @tasks.delete(id)

  def sorted = @tasks.values.sort_by { |t| [t.done ? 1 : 0, PRIORITIES[t.priority], t.id] }

  def stats
    total = @tasks.size
    done = @tasks.values.count(&:done)
    share = total.zero? ? 0 : (100 * done + total / 2) / total
    counts = @tasks.values.flat_map(&:tags).tally
    ordered = counts.sort_by { |tag, n| [-n, tag] }
    ["#{total} tasks, #{done} done, #{total - done} to do (#{share}% complete)"] +
      ordered.map { |tag, n| "  ##{tag}: #{n}" }
  end
end

def show(tasks, empty) = tasks.empty? ? [empty] : tasks.map(&:line)

# Carries out one command and returns the lines to print; problems are raised as TaskError.
def run(tasks, command, args)
  first = args.first
  case command
  when "add"
    task = tasks.add(args)
    ["added #{task.id}: #{task.title}"]
  when "list"
    shown = tasks.sorted
    shown = shown.select { |t| t.tag?(first.delete_prefix("#").downcase) } if first
    show(shown, "(no tasks)")
  when "done", "undo"
    task = tasks.get(first || raise(TaskError, "usage: #{command} <id>"))
    task.done = command == "done"
    ["#{task.done ? 'finished' : 'reopened'} #{task.id}: #{task.title}"]
  when "remove"
    task = tasks.get(first || raise(TaskError, "usage: remove <id>"))
    tasks.remove(task.id)
    ["removed #{task.id}: #{task.title}"]
  when "find"
    word = (first || raise(TaskError, "usage: find <word>")).downcase
    found = tasks.sorted.select { |t| t.title.downcase.include?(word) || t.tag?(word) }
    show(found, "nothing matches '#{first}'")
  when "stats"
    tasks.stats
  when "export"
    all = tasks.sorted
    all.empty? ? ["(no tasks)"] : all.map(&:json)
  when "help"
    HELP
  else
    raise TaskError, "unknown command '#{command}', type help"
  end
end

tasks = TaskList.new
$stdin.each_line do |raw|
  line = raw.strip
  next if line.empty? || line.start_with?("//")

  puts "> #{line}"
  command, *args = line.split
  begin
    puts run(tasks, command.downcase, args)
  rescue TaskError => e
    puts "error: #{e.message}"
  end
end
puts "bye"
