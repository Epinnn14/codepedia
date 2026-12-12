# codepedia

**Learn to program on your own, in your browser.** Twelve languages, the same twenty topics in each, in English and Indonesian. No account, no install: every example runs on the page with the real compiler or interpreter.

### [▶ Open codepedia: epinnn14.github.io/codepedia](https://epinnn14.github.io/codepedia/)

[![Deploy to GitHub Pages](https://github.com/Epinnn14/codepedia/actions/workflows/pages.yml/badge.svg)](https://github.com/Epinnn14/codepedia/actions/workflows/pages.yml)
[![CI](https://github.com/Epinnn14/codepedia/actions/workflows/ci.yml/badge.svg)](https://github.com/Epinnn14/codepedia/actions/workflows/ci.yml)
[![MIT licence](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

![Editing a Python example on the page and running it: the new line is printed straight away](docs/screenshots/run-an-example.gif)

*Change any example and press Run: the real interpreter or compiler runs it right on the page.*

## Learn on your own

codepedia is built for self-study. There is nothing to sign up for and no teacher to wait for: you read, run, get checked and move on at your own pace. Your progress stays in your browser.

1. **Pick a language** on the home page, or press *Start with Python* if you have never programmed.
2. **Read a chapter and run every example.** Change the code and run it again; *Open in IDE* takes it further. Each chapter ends with a short quiz.
3. **Pass the level exam.** After the eight Beginner chapters comes the Beginner exam: ten theory questions drawn at random from those chapters, then three coding tasks checked against tests in your browser. 100% opens Intermediate; the Intermediate exam opens Advanced. Every answer, right or wrong, comes with an explanation and a link back to its chapter, and a retry draws new questions.
4. **Switch languages when you are ready.** *Difference* shows what really changes between languages for each concept, *Reference* gives the syntax of every topic in one language or side by side.
5. **Build the project.** *Task Notes* is the same to-do program in every language, explained part by part, with exercises to extend it.
6. **Practise freely in the IDE**, and share what you wrote with a link.

## Take a look

**Read, run, change, run again.** Every chapter is full of examples that run with the real compiler, with the output right below.

![A Python lesson about loops: an example has just run and printed its output](docs/screenshots/lesson.png)

**Three levels, each opened by an exam.** Ten theory questions and three coding tasks. Every answer, right or wrong, is explained, with a link back to the chapter.

| Your path through a language | The level exam |
| --- | --- |
| ![Python's twenty chapters in three levels; Intermediate and Advanced stay locked until their exam](docs/screenshots/levels.png) | ![The Beginner exam after checking: green for right, red for wrong, an explanation under every question](docs/screenshots/level-exam.png) |

**See what really changes between languages.** Every concept comes with a note on what differs, a fun fact, one line per language and a full example in each. The reference puts up to three languages side by side.

| Difference | Reference, side by side |
| --- | --- |
| ![The Difference page for maps: what differs, a fun fact and a one-line summary for all twelve languages](docs/screenshots/difference.png) | ![The loops section of the reference with Python, Go and Rust in labelled columns](docs/screenshots/reference.png) |

**Build something real, then keep practising.** The Task Notes project is explained part by part in every language, and the IDE runs all twelve.

| The project, explained | The IDE |
| --- | --- |
| ![The Kotlin project page explaining the display order, searching and statistics](docs/screenshots/project.png) | ![The IDE running a Rust program](docs/screenshots/ide.png) |

**In English or Indonesian, light or dark, on a laptop or a phone.**

| Bahasa Indonesia | Dark mode |
| --- | --- |
| ![The Python chapter on making decisions, fully in Indonesian](docs/screenshots/indonesian.png) | ![A Rust lesson in dark mode after running an example](docs/screenshots/dark-mode.png) |

![codepedia on a phone: the home page, a lesson with its output, and the Difference page](docs/screenshots/phone.png)

## Belajar mandiri (Bahasa Indonesia)

codepedia dibuat untuk belajar pemrograman secara mandiri, langsung di browser: **[epinnn14.github.io/codepedia](https://epinnn14.github.io/codepedia/)**. Tidak perlu daftar akun atau memasang apa pun, dan progresmu tersimpan di browser. Tekan tombol **ID** di kanan atas untuk tampilan dan materi berbahasa Indonesia.

1. **Pilih bahasa** di beranda, atau mulai dengan Python jika belum pernah memprogram.
2. **Baca bab dan jalankan setiap contoh.** Ubah kodenya lalu jalankan lagi. Setiap bab diakhiri kuis singkat.
3. **Lulus ujian level.** Setelah delapan bab Pemula ada ujian Pemula: sepuluh soal teori acak dari bab-bab itu, lalu tiga soal coding yang dites langsung di browser. Nilai 100% membuka level Menengah, dan ujian Menengah membuka level Mahir. Setiap jawaban, benar atau salah, ada pembahasannya.
4. **Pindah bahasa kapan saja.** Halaman *Perbedaan* menjelaskan apa yang berbeda antarbahasa untuk setiap konsep, dan *Referensi* menampilkan sintaks per bahasa atau berdampingan.
5. **Bangun proyeknya.** *Catatan Tugas* adalah program daftar tugas yang sama di setiap bahasa, dijelaskan bagian demi bagian, lengkap dengan latihan.
6. **Berlatih bebas di IDE** dan bagikan kodemu lewat link.

## What is inside

- **Lessons.** Twenty topics per language in three levels (beginner, intermediate, advanced), with runnable examples you can edit, diagrams, and a short quiz.
- **Level exams.** Ten theory questions and three coding tasks per level; 100% opens the next level.
- **Difference.** For each of 34 concepts: what differs between the languages, a fun fact, a one-line summary per language and a complete example in each.
- **Reference.** The same 34 concepts (read a line, loop over items, a dictionary, an error, a test…) as short programs, one language at a time or up to three side by side.
- **Project.** *Task Notes* in every language: how each part works, what the language brings to it, and a map from the code back to the lessons.
- **IDE.** Write and run code in any of the twelve languages, with program input, settings (font size, tab width, layout, wrapping) and share links that carry the code inside the URL.
- **Search** (press `/` or `Ctrl+K`), progress tracking, light and dark themes, and a layout that works on phones.

## Languages and engines

| Language | Runs on | First download |
| --- | --- | --- |
| Python | CPython 3.14 (Pyodide) | about 13 MB |
| JavaScript | your browser's own engine | none |
| TypeScript | TypeScript 5.9 type checker + your browser | about 9 MB |
| Go | Go 1.26 compiler (WebAssembly) | about 40 MB |
| Java | javac + TeaVM | about 32 MB |
| Rust | rustc 1.91 (WebAssembly) | about 84 MB |
| C, C++ | Clang 22 + libc++ (WebAssembly) | about 54 MB |
| C# | Roslyn + .NET (WebAssembly) | about 41 MB |
| PHP | PHP 8.4 (WebAssembly) | about 20 MB |
| Ruby | Ruby 3.4 (ruby.wasm) | about 30 MB |
| Kotlin | JetBrains' compiler service (online) | none |

A compiler is downloaded the first time you run code in its language and then kept by the browser, so later runs start quickly and work offline. Kotlin has no compiler that runs inside a browser yet, so Kotlin code goes to the service behind play.kotlinlang.org and needs an internet connection. That service takes no program input, so codepedia passes the input box to `System.in` itself; `readln()` and `Scanner` work as usual.

Programs run with a 30-second time limit and a Stop button. Python in the browser cannot start threads, so the concurrency lesson runs `asyncio` examples and shows thread and process code to run on your own computer.

## Status

All twelve languages are complete in English and Indonesian: 20 lessons, the pool of exam questions and coding tasks behind the three level exams, the reference sheet, the Difference notes and the Task Notes project.

## Use it

- **Online:** [epinnn14.github.io/codepedia](https://epinnn14.github.io/codepedia/). Nothing to install; a compiler downloads the first time you run its language and is then cached, so it also works offline afterwards.
- **Offline copy:** download `codepedia-<version>-offline.zip` from the [latest release](https://github.com/Epinnn14/codepedia/releases/latest), unzip it, and run `python serve.py` (or `python3 serve.py`) inside the folder. It opens `http://localhost:8000`. A small server is needed because the compilers require two HTTP headers that a page opened straight from disk cannot have.

## Deployment

Every push to `main` builds the site and publishes it to GitHub Pages ([Deploy to GitHub Pages](.github/workflows/pages.yml)); the live site is [epinnn14.github.io/codepedia](https://epinnn14.github.io/codepedia/). [CI](.github/workflows/ci.yml) builds, runs the unit and browser tests, and runs every lesson example, exam solution and project in all twelve languages, one job per language. Pushing a tag such as `v1.0.0` runs [Release](.github/workflows/release.yml), which publishes the offline zip on the Releases page.

## Develop

Requires Node.js 24.18 or newer in the 24 line (the WebAssembly compilers ask for it). `.nvmrc` pins it for nvm and CI.

```text
npm install
npm run dev        # http://localhost:5173, copies the runtimes into public/rt first
npm run build      # checks the lessons, type-checks, builds into dist/
npm test           # unit tests (Vitest)
npm run check      # runs every lesson example and compares it with the expected output
npm run e2e        # browser checks with Playwright against the build (add -- --online for Kotlin)
```

The pages need cross-origin isolation. The dev and preview servers send the headers; on hosts that cannot (GitHub Pages, a plain file server) the service worker in `public/sw.js` adds them and reloads the page once.

## Writing a lesson

Lessons live in `content/<language>/NN-topic.en.md` and `NN-topic.id.md`. The topic list is `content/topics.json`; the reference concepts are `content/concepts.json`.

````markdown
---
title: Loops
level: beginner
minutes: 25
summary: One sentence for the lesson list and search.
---

## A heading

Text in Markdown.

```python run stdin="3\n"
n = int(input("How many? "))
print("ok" * n)
```
```output
How many? 3
okokok
```

<!-- diagram: call-stack -->

<!-- quiz -->
1. A question?
   - [ ] a wrong answer
   - [x] the right answer
   - [ ] another wrong answer
   > Why the right answer is right.
<!-- /quiz -->
````

- A code block marked `run` becomes an editable, runnable example. The `output` block after it is what the program prints (standard output, then errors). `npm run check -- python loops --update` fills it in from a real run; read the result before keeping it.
- Diagrams are React components in `src/diagrams/`, registered in `index.tsx` and `names.json`.
- `npm run build` refuses lessons with a missing translation, a wrong topic number, a runnable block without output, an unknown diagram, a quiz without exactly one right answer per question, or an em dash.

## Project layout

```text
content/            lessons, reference sheets and projects, per language
scripts/            content checks, example runner, e2e checks, runtime copying, serve.py
src/runtimes/       one runner per language (workers for Python, JS, TS, Ruby, PHP)
src/diagrams/       SVG diagrams with English and Indonesian labels
src/pages/          home, language, lesson, level exam, difference (Compare.tsx), reference, project, IDE
src/components/     editor (CodeMirror 6), runnable example, quiz, output, header
public/sw.js        isolation headers and offline cache
```

## Licences

codepedia's code and lessons are released under the MIT licence (see `LICENSE`). The runtimes it ships keep their own licences: Pyodide (MPL-2.0), TypeScript (Apache-2.0), WASM-OJ browser runner (MIT) and its toolchains (licences of Go, Rust, LLVM/Clang and TeaVM, listed in each package's THIRD_PARTY_NOTICES.md), WasmSharp (Apache-2.0), ruby.wasm (MIT), php-wasm from WordPress Playground (GPL-2.0-or-later), CodeMirror (MIT), IBM Plex fonts (OFL-1.1).
