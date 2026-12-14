---
title: GitHub: your code online
minutes: 25
summary: Creating a repository on GitHub, connecting it as a remote, pushing and pulling commits, cloning a project, and signing in from the terminal.
---

## Local and remote

Your repository on your computer is the **local** one. A copy on GitHub is a **remote**, usually called `origin`. You make commits locally, then **push** them to GitHub; when someone else has pushed, you **pull** their commits down.

<!-- diagram: git-remote -->

GitHub adds what Git alone does not have: a web page for every project, issues, pull requests, automatic tests (the CI chapters) and free hosting of websites with GitHub Pages.

## Putting an existing project on GitHub

On github.com, choose **New repository**, give it a name, and leave "Add a README" unticked when you already have commits. GitHub then shows the commands to connect it:

```bash
git remote add origin https://github.com/sari/todo-app.git
git branch -M main
git push -u origin main
```

`-u` remembers that your `main` belongs with `origin/main`, so from then on `git push` and `git pull` are enough.

## Signing in from the terminal

GitHub does not accept your account password in the terminal. The easiest way is the GitHub CLI, which signs you in through the browser once:

```bash
gh auth login           # choose GitHub.com, HTTPS, and "Login with a web browser"
```

On Windows, Git for Windows also opens a sign-in window the first time you push. An SSH key is the other common option. Whatever you use, never put a token or password in your code or in a commit.

## Pushing, pulling and fetching

```bash
git push                # send your new commits to GitHub
git pull                # get new commits from GitHub and merge them into your branch
git fetch               # only download them; look first, merge later
git status              # "Your branch is behind 'origin/main' by 2 commits"
```

`git push` is refused when GitHub has commits you do not have yet, for example after a teammate pushed or after you merged a pull request on the website. The fix is to `git pull` first, solve any conflict, and push again. Do not force it: `git push --force` overwrites other people's commits.

## Cloning a project

To get a copy of a project that is already on GitHub, **clone** it. You get the files and the whole history, with `origin` already set up.

```bash
git clone https://github.com/sari/todo-app.git
cd todo-app
git log --oneline
```

Every repository should have a `README.md` that says what the project is, how to run it and how to use it, and a `LICENSE` that says what others may do with the code. GitHub shows the README on the project's front page.

<!-- quiz -->
1. What is `origin`?
   - [x] The usual name of the remote repository, for example the copy on GitHub
   - [ ] The first commit of a project
   - [ ] The main branch
   > `git remote -v` lists the remotes and their addresses.
2. `git push` is refused with "Updates were rejected because the remote contains work that you do not have". What do you do?
   - [ ] `git push --force`
   - [x] `git pull`, solve any conflict, then `git push` again
   - [ ] Delete the local repository
   > Pull brings in the commits you are missing; forcing would throw them away.
3. What is the difference between `git fetch` and `git pull`?
   - [x] Fetch only downloads new commits; pull downloads and merges them into your branch
   - [ ] Fetch uploads, pull downloads
   - [ ] There is none
   > Fetch is the careful "look first" version.
4. What does `git clone` give you?
   - [ ] Only the latest files
   - [x] The files, the full history and a remote called origin
   - [ ] A new empty repository
   > A clone is a complete repository, ready to commit and push.
<!-- /quiz -->
