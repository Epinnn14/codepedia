export interface RunResult {
  /** what the program printed */
  stdout: string;
  stderr: string;
  /** the program finished normally (exit code 0, no compile error, no uncaught error) */
  ok: boolean;
  /** compile errors, when the program never ran */
  compileError?: string;
  /** stopped by the time limit or the Stop button */
  stopped?: 'timeout' | 'user';
  ms: number;
  /** figures the program drew (Python with matplotlib), as PNG data URLs */
  images?: string[];
}

export type Status = (message: string) => void;

export interface RunOptions {
  /**
   * Python's input() shows the line it read, as a terminal would (lessons read better that way).
   * Exams turn it off so a program's output is only what it printed.
   */
  echoInput?: boolean;
}

export interface Runtime {
  run(code: string, stdin: string, status: Status, opts?: RunOptions): Promise<RunResult>;
  /** abandon the current run (its worker is replaced) */
  stop(): void;
}

export const TIME_LIMIT_MS = 30_000;

/** Where the copied runtimes live (public/rt), relative to the page. */
export const rtUrl = (path: string) => new URL(`rt/${path}`, document.baseURI).href;
