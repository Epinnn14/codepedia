---
title: Looking back and undoing
minutes: 25
summary: Reading the history with log and diff, throwing away changes you do not want, undoing a commit safely with revert, and keeping files out of Git with .gitignore.
---

## Reading the history

Every commit has an **id**, a long hexadecimal hash such as `3f2a9c1e...`; the first seven characters are enough to name it. `git log` lists commits from newest to oldest.

```bash
git log --oneline
# 9b81d0e Fix the total when the cart is empty
# 4c7e2aa Add a cart with a total price
# 3f2a9c1 Add a first main.py that greets the user

git log --oneline --graph --all     # the same, with branches drawn
git show 4c7e2aa                     # one commit: message and changes
```

## Seeing exactly what changed

`git diff` shows changes line by line: lines starting with `-` were removed, lines starting with `+` were added.

```bash
git diff                 # changes in the working folder, not staged yet
git diff --staged        # changes already staged, about to be committed
git diff 3f2a9c1 9b81d0e # everything between two commits
```

Reading `git diff --staged` before every commit is a good habit: it catches a forgotten `print` or a password that should never be committed.

## Throwing away changes you do not want

If you edited a file and want it back the way it was at the last commit, `git restore` does that. If you staged something by mistake, `git restore --staged` takes it out of the staging area and keeps your edit.

```bash
git restore main.py            # discard the edits in main.py (they are gone for good)
git restore --staged notes.txt # unstage, but keep the edit in the folder
```

Be careful with the first one: changes that were never committed cannot be brought back.

## Undoing a commit safely

To undo a commit that is already in the history, use `git revert`. It does not delete anything: it makes a **new** commit that does the opposite of the old one. The history stays honest, and it is safe even after you have shared the commit with others.

```bash
git revert 9b81d0e
# [main 1d4f6b3] Revert "Fix the total when the cart is empty"
```

You will also meet `git reset --hard`, which moves the branch back and throws commits away. It rewrites history, so never use it on commits you have already pushed to GitHub; `revert` is the safe choice there.

## Keeping files out of Git

Some files should never be committed: passwords and API keys, the virtual environment, caches and build output. List them in a file called `.gitignore` at the top of the repository, and `git status` will stop showing them.

```bash
# .gitignore
.env
.venv/
__pycache__/
node_modules/
dist/
*.log
```

A secret that was committed once stays in the history even after you delete the file. If that happens, change the password or key right away, then remove the file.

<!-- quiz -->
1. In `git diff`, what does a line starting with `+` mean?
   - [x] The line was added
   - [ ] The line was removed
   - [ ] The line has an error
   > Plus is added, minus is removed.
2. You committed a change that broke the app and already pushed it. What is the safe way to undo it?
   - [ ] `git reset --hard` and push again
   - [x] `git revert` the commit, which adds a new commit that undoes it
   - [ ] Delete the repository
   > Revert keeps the history and is safe for commits others may already have.
3. What belongs in `.gitignore`?
   - [ ] The main source code
   - [x] Secrets such as `.env`, and generated folders such as `.venv/` and `node_modules/`
   - [ ] The README
   > Ignore what is secret or can be generated again; commit what people need to build the project.
4. What does `git restore --staged notes.txt` do?
   - [x] Takes notes.txt out of the staging area and keeps your edit
   - [ ] Deletes notes.txt
   - [ ] Commits notes.txt
   > It undoes `git add`, not your work.
<!-- /quiz -->
