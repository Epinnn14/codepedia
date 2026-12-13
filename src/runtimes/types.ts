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
  /** Python run with RunOptions.trace: every step of the program, for the step-through view */
  trace?: Trace;
}

/** One variable in a frame: name, its value as text, a label shared by every name that refers to the
 * same list, dict or object (null for numbers, strings and other values that cannot change), type name. */
export type TraceVar = [name: string, text: string, ref: number | null, type: string];
export interface TraceFrame {
  /** "global" for the program itself, otherwise the function's name */
  name: string;
  line: number;
  vars: TraceVar[];
}
export interface TraceStep {
  /** the line that runs next ("line"), or the line a function returns from ("return") */
  line: number;
  event: 'line' | 'return';
  /** the call stack, the program first and the running function last */
  frames: TraceFrame[];
  /** how many characters of the output had been printed */
  out: number;
  /** what a function returned */
  value?: string;
}
export interface Trace {
  steps: TraceStep[];
  output: string;
  error: { line: number | null; message: string } | null;
  /** the program took more than `limit` steps and was stopped there */
  stopped: boolean;
  limit: number;
}

export type Status = (message: string) => void;

export interface RunOptions {
  /**
   * Python's input() shows the line it read, as a terminal would (lessons read better that way).
   * Exams turn it off so a program's output is only what it printed.
   */
  echoInput?: boolean;
  /** Python: record every step for the step-through view (RunResult.trace) */
  trace?: boolean;
}

export interface Runtime {
  run(code: string, stdin: string, status: Status, opts?: RunOptions): Promise<RunResult>;
  /** abandon the current run (its worker is replaced) */
  stop(): void;
}

export const TIME_LIMIT_MS = 30_000;

/** Where the copied runtimes live (public/rt), relative to the page. */
export const rtUrl = (path: string) => new URL(`rt/${path}`, document.baseURI).href;
