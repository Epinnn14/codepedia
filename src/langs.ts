/** The twelve languages: how each is named, highlighted, run and introduced. */
export type LangId = 'python' | 'javascript' | 'typescript' | 'go' | 'java' | 'rust' | 'c' | 'cpp' | 'csharp' | 'kotlin' | 'php' | 'ruby';

export interface Lang {
  id: LangId;
  name: string;
  /** file the code is saved as */
  file: string;
  /** colour used as this language's accent (dots, tabs, rules) */
  color: string;
  /** what runs it in the browser, shown under Run */
  engine: string;
  /** first-time download, MB (0 = built into the browser) */
  download: number;
  /** needs an internet connection to run */
  online?: boolean;
  /** first program in the IDE */
  hello: string;
}

export const LANGS: Lang[] = [
  { id: 'python', name: 'Python', file: 'main.py', color: '#3572a5', engine: 'CPython 3.14 (Pyodide)', download: 13, hello: 'print("hello what can we build now?")\n' },
  { id: 'javascript', name: 'JavaScript', file: 'main.js', color: '#c9a400', engine: "your browser's JavaScript engine", download: 0, hello: 'console.log("hello what can we build now?");\n' },
  { id: 'typescript', name: 'TypeScript', file: 'main.ts', color: '#3178c6', engine: 'TypeScript 5.9 compiler + your browser', download: 9, hello: 'const greeting: string = "hello what can we build now?";\nconsole.log(greeting);\n' },
  { id: 'go', name: 'Go', file: 'main.go', color: '#00add8', engine: 'Go 1.26 compiler (WebAssembly)', download: 40, hello: 'package main\n\nimport "fmt"\n\nfunc main() {\n\tfmt.Println("hello what can we build now?")\n}\n' },
  { id: 'java', name: 'Java', file: 'Main.java', color: '#b07219', engine: 'javac + TeaVM (Java 21 library)', download: 32, hello: 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("hello what can we build now?");\n    }\n}\n' },
  { id: 'rust', name: 'Rust', file: 'main.rs', color: '#ce422b', engine: 'rustc 1.91 (WebAssembly)', download: 84, hello: 'fn main() {\n    println!("hello what can we build now?");\n}\n' },
  { id: 'c', name: 'C', file: 'main.c', color: '#555555', engine: 'Clang 22 (WebAssembly)', download: 54, hello: '#include <stdio.h>\n\nint main(void) {\n    printf("hello what can we build now?\\n");\n    return 0;\n}\n' },
  { id: 'cpp', name: 'C++', file: 'main.cpp', color: '#f34b7d', engine: 'Clang 22 + libc++ (WebAssembly)', download: 54, hello: '#include <iostream>\n\nint main() {\n    std::cout << "hello what can we build now?" << std::endl;\n    return 0;\n}\n' },
  { id: 'csharp', name: 'C#', file: 'Program.cs', color: '#178600', engine: 'Roslyn + .NET (WebAssembly)', download: 41, hello: 'using System;\n\nConsole.WriteLine("hello what can we build now?");\n' },
  { id: 'kotlin', name: 'Kotlin', file: 'Main.kt', color: '#a97bff', engine: "JetBrains' Kotlin compiler (online)", download: 0, online: true, hello: 'fun main() {\n    println("hello what can we build now?")\n}\n' },
  { id: 'php', name: 'PHP', file: 'index.php', color: '#4f5d95', engine: 'PHP 8.4 (WebAssembly)', download: 20, hello: '<?php\n\necho "hello what can we build now?\\n";\n' },
  { id: 'ruby', name: 'Ruby', file: 'main.rb', color: '#cc342d', engine: 'Ruby 3.4 (ruby.wasm)', download: 30, hello: 'puts "hello what can we build now?"\n' },
];

export const LANG: Record<LangId, Lang> = Object.fromEntries(LANGS.map((l) => [l.id, l])) as Record<LangId, Lang>;
export const isLang = (s: string): s is LangId => s in LANG;

/** What a runnable block can run: any language, or SQL in the SQL track. */
export type RunLang = LangId | 'sql';
