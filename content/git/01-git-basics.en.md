---
title: Git: saving versions of your code
minutes: 25
summary: What version control is for, setting Git up once, and the everyday loop of changing files, staging them and committing a snapshot with a clear message.
---

## Why version control

Without version control, projects end up as `final.py`, `final2.py` and `final-really.py`, and nobody knows which one works. **Git** keeps the whole history of a folder instead: every saved version, who made it, when and why. You can go back to any version, see exactly what changed, and work on a new idea without breaking what already works.

Git runs on your own computer and works without the internet. **GitHub**, which comes in a later chapter, is a website that stores a copy of your Git history online so others can see it and work with you.

## Setting Git up once

Install Git from git-scm.com (on Windows, "Git for Windows" also gives you Git Bash, a terminal where every command in this track works). Then tell Git who you are; this name and email are written into every commit you make:

```bash
git --version
git config --global user.name "Sari Wulandari"
git config --global user.email "sari@example.com"
git config --global init.defaultBranch main
```

Use the email of your GitHub account, so GitHub can link your commits to your profile. `--global` means the settings apply to every project on this computer.

## Turning a folder into a repository

A **repository** (repo) is a folder whose history Git keeps. `git init` creates one: it adds a hidden `.git` folder where the history lives. Your own files stay exactly where they are.

```bash
mkdir todo-app
cd todo-app
git init
git status
```

`git status` is the command you will type most often. It tells you which branch you are on and which files have changed. Run it whenever you are unsure what Git sees.

## Three places: working folder, staging area, history

Git thinks of your work in three places. You edit files in the **working folder**. When a change is ready, you put it in the **staging area** with `git add`. `git commit` then takes everything in the staging area and saves it as one snapshot in the **history**.

<!-- diagram: git-areas -->

The staging area lets you choose what goes into a commit. If you fixed a bug and also started a new feature, you can stage and commit the fix alone, so each commit does one thing.

```bash
echo "print('hello')" > main.py
git status                 # main.py is "untracked"
git add main.py            # stage it
git status                 # "Changes to be committed"
git commit -m "Add a first main.py that greets the user"
git log --oneline          # 3f2a9c1 Add a first main.py that greets the user
```

`git add .` stages every changed file in the folder at once, which is handy, but check `git status` first so nothing unwanted slips in.

## Try it: the everyday loop

Type the commands into this practice terminal. It is a small simulation of Git that runs in the page, so nothing on your computer changes. Start with `edit main.py`, then `git status`, `git add main.py` and `git commit -m "..."`, and watch the file move between the three places.

<!-- diagram: git-sim -->

## Writing good commit messages

A commit message is a note to your future self and your team. A good one says **what** the commit does, in the imperative, as if completing the sentence "This commit will ...":

- `Add a search box to the task list`, not `update`
- `Fix the total when the cart is empty`, not `fixed stuff`
- `Rename calc() to total_price()`, not `changes`

Small commits with clear messages make it easy to find when a bug appeared and to undo one change without losing the others.

<!-- quiz -->
1. What does `git add main.py` do?
   - [ ] Saves main.py to GitHub
   - [x] Puts the current changes of main.py in the staging area, ready for the next commit
   - [ ] Creates a new file called main.py
   > Adding stages a change; only `git commit` saves it in the history.
2. Which command shows which files have changed and what is staged?
   - [x] `git status`
   - [ ] `git commit`
   - [ ] `git init`
   > `git status` is the safe, read-only question "what does Git see right now?".
3. Why set `user.email` to the email of your GitHub account?
   - [ ] Git refuses to work otherwise
   - [x] So GitHub can link your commits to your profile
   - [ ] It makes commits faster
   > The name and email are written into every commit; GitHub matches the email to an account.
4. Which commit message is the most useful?
   - [ ] `update`
   - [ ] `fixed it`
   - [x] `Fix the total when the cart is empty`
   > It says what changed and why someone would care, so it can be found and understood later.
<!-- /quiz -->
