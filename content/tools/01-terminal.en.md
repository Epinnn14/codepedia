---
title: The terminal and the shell
minutes: 25
summary: What a terminal and a shell are, how a command is built from a name, options and arguments, finding your way with pwd, ls and cd, and absolute and relative paths.
---

## Why programmers use a terminal

A **terminal** is a window where you type commands instead of clicking. The program that reads your commands and runs them is the **shell**; on Linux and macOS it is usually `bash` or `zsh`, and on Windows "Git Bash" or WSL give you the same. Most programming tools (Git, Python, npm, servers, deployment) are used from the terminal, and a command can be saved, repeated and shared in a way that clicks cannot.

When the shell is ready it shows a **prompt**, often ending in `$`. You type a command and press Enter.

## The shape of a command

A command is a program name followed by **options** (usually starting with `-` or `--`) and **arguments** (what to work on), separated by spaces:

```bash
ls                 # a program name alone
ls -a              # with an option: also show hidden files
ls -a project      # with an option and an argument
python3 --version  # long options start with --
```

Almost every program explains itself: try `ls --help`, or `man ls` for the full manual (press `q` to leave it). Names and options are case-sensitive: `LS` is not `ls`.

## Where am I? pwd, ls and cd

Files live in **folders** (also called directories) inside folders, forming a tree. The shell always has a **current folder**:

- `pwd` (print working directory) shows where you are,
- `ls` lists what is there,
- `cd name` goes into a folder, `cd ..` goes up one level, and `cd` alone goes home.

Try it in the practice terminal. It simulates a small file system, so nothing on your computer changes; the panel on the right shows where you are.

<!-- diagram: shell-sim -->

## Paths: absolute and relative

A **path** names a file or folder. An **absolute** path starts at the top of the tree with `/`, so it means the same thing from anywhere: `/home/sari/project/app.py`. A **relative** path starts from the current folder: from `/home/sari`, the same file is `project/app.py`.

| Short form | Means |
| --- | --- |
| `.` | this folder |
| `..` | the folder above |
| `~` | your home folder |
| `/` | the very top (root) |

```bash
cd ~/project/data    # absolute, starting from home
cd ../..             # up two levels
ls ./data            # data inside this folder
```

On Windows, paths in the normal file system use `\` and drive letters (`C:\Users\Sari`), but Git Bash and WSL accept the `/` style shown here.

## Two habits that save hours

- **Tab completion**: type the start of a name and press Tab; the shell completes it, or shows the choices. It is faster and prevents typos.
- **History**: press ↑ to bring back the previous command, and edit it instead of typing it again. `history` lists what you typed before.

Names with spaces need quotes (`cd "My Documents"`), which is why programmers prefer names like `my-project` or `my_project`.

<!-- quiz -->
1. What does `pwd` show?
   - [ ] The files in the current folder
   - [x] The path of the current folder
   - [ ] Your password
   > pwd means print working directory.
2. You are in `/home/sari/project`. Where does `cd ..` take you?
   - [x] `/home/sari`
   - [ ] `/home`
   - [ ] `/`
   > `..` is the folder directly above the current one.
3. Which path means the same thing from any folder?
   - [ ] `project/app.py`
   - [ ] `../app.py`
   - [x] `/home/sari/project/app.py`
   > A path that starts with / is absolute: it starts at the top of the tree.
4. In `ls -a project`, what is `-a`?
   - [x] An option that changes how ls works
   - [ ] The folder to list
   - [ ] The program name
   > Options start with -; project is the argument.
<!-- /quiz -->
