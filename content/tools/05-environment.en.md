---
title: Environment, processes and packages
minutes: 25
summary: Environment variables and PATH, keeping secrets in .env files, processes and how to stop them, package managers, and virtual environments that keep each project's libraries apart.
---

## Environment variables

Every program starts with a set of named text values, its **environment**. Some are standard: `HOME` is your home folder, `USER` your name, `PATH` where programs are looked up. You can set your own to configure a program without changing its code.

```bash
echo $HOME
export APP_MODE=production     # set it for this shell and the programs it starts
python3 app.py                 # app.py can now read APP_MODE
APP_MODE=test python3 app.py   # or set it for one command only
```

In Python, `os.environ` holds the environment. Use `.get` with a default, because a variable may not be set:

```python run
import os

mode = os.environ.get("APP_MODE", "development")
port = int(os.environ.get("PORT", "8000"))
print(f"running in {mode} mode on port {port}")
```
```output
running in development mode on port 8000
```

## PATH: how the shell finds programs

When you type `python3`, the shell looks through the folders listed in `PATH`, in order, and runs the first `python3` it finds. "command not found" usually means the program is installed in a folder that is not in `PATH`. `which python3` shows which one would run.

## Secrets belong in the environment

Passwords and API keys must never be written in code or committed. Put them in the environment instead, often loaded from a `.env` file that is listed in `.gitignore`:

```bash
# .env (never committed)
DATABASE_URL=postgres://localhost/shop
API_KEY=sk-test-123
```

Libraries such as `python-dotenv` load this file at start-up, and in CI the same names come from the repository's secrets.

## Processes

A running program is a **process**. `Ctrl+C` stops the one in front of you; `Ctrl+D` ends input. To find and stop others:

```bash
ps aux | grep python     # running processes that mention python
kill 4321                # ask process 4321 to stop
kill -9 4321             # force it, only when it does not respond
python3 server.py &      # & runs it in the background
```

"Address already in use" when starting a server usually means an old copy is still running: find it and stop it.

## Packages and virtual environments

A **package manager** installs libraries: `pip` for Python, `npm` for JavaScript, `apt` or `brew` for system tools. Two projects can need different versions of the same library, so each Python project gets its own **virtual environment**, a folder with its own Python and packages:

```bash
python3 -m venv .venv            # create it (once per project)
source .venv/bin/activate        # use it (Windows: .venv\Scripts\activate)
pip install requests             # installs into .venv only
pip freeze > requirements.txt    # record the exact versions
pip install -r requirements.txt  # on another machine: the same versions
```

Add `.venv/` to `.gitignore` and commit `requirements.txt`: the environment is rebuilt from the list, not copied.

<!-- quiz -->
1. Why read settings like `APP_MODE` from the environment?
   - [x] The same code can run differently on a laptop, in CI and in production without changes
   - [ ] Environment variables are faster
   - [ ] Python cannot read files
   > Configuration lives outside the code, so the code stays the same everywhere.
2. Where should an API key live?
   - [ ] In the source code, so it is never lost
   - [x] In the environment, for example a .env file that is not committed
   - [ ] In the README
   > Anything committed can be read by everyone who sees the repository, forever.
3. "command not found" for a program you just installed most likely means what?
   - [ ] The program is broken
   - [x] Its folder is not in PATH
   - [ ] You need to restart the computer
   > The shell only looks in the folders listed in PATH.
4. What is a virtual environment for?
   - [ ] Running Python in the browser
   - [x] Giving each project its own installed packages and versions
   - [ ] Hiding passwords
   > Projects that need different versions of a library no longer get in each other's way.
<!-- /quiz -->
