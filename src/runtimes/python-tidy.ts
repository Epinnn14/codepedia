/**
 * Tracebacks with only the frames of the user's own files (main.py and any module it wrote
 * next to it), without Pyodide's and the standard library's, and with short file names.
 */
export function tidyTraceback(tb: string): string {
  const out: string[] = [];
  let skipping = false;
  for (const l of tb.split('\n')) {
    if (/^ {2}File "/.test(l)) skipping = !l.includes('"/home/pyodide/');
    else if (!/^ {4}/.test(l)) skipping = false;
    if (!skipping) out.push(l);
  }
  // a SyntaxError in the program has no frames of its own: Python prints it without the header
  if (!out.some((l) => /^ {2}File ".*", line \d+, in /.test(l))) {
    const i = out.indexOf('Traceback (most recent call last):');
    if (i >= 0) out.splice(i, 1);
  }
  return out.join('\n').replaceAll('"/home/pyodide/', '"').replace(/^\n+/, '').trimEnd();
}

/**
 * input() shows what it read, the way a terminal shows what you type, so the output reads
 * naturally ("Name? Sari"). Reading sys.stdin directly (like piping a file in) shows nothing.
 */
export const PYTHON_PRELUDE = `
import builtins as _b
if not getattr(_b.input, "_codepedia", False):
    _raw_input = _b.input
    def _echo_input(prompt=""):
        line = _raw_input(prompt)
        if _echo_input.echo:
            print(line)
        return line
    _echo_input._codepedia = True
    _echo_input.echo = True
    _b.input = _echo_input
del _b
# each run starts fresh: forget modules the previous run imported from the home folder
import sys as _s, importlib as _il
for _k, _m in list(_s.modules.items()):
    if str(getattr(_m, "__file__", None) or "").startswith("/home/pyodide/"):
        del _s.modules[_k]
if "/home/pyodide" not in _s.path:
    _s.path.insert(0, "/home/pyodide")
_il.invalidate_caches()
del _s, _il
import asyncio as _a
if not getattr(_a.run, "_codepedia", False):
    class _SleepSelector:
        def select(self, timeout=None):
            if timeout:
                import time
                time.sleep(timeout)
            return []
        def close(self):
            pass
    class _CodepediaLoop(_a.BaseEventLoop):
        # browsers without stack switching cannot run Pyodide's own loop synchronously,
        # so asyncio.run gets a plain loop that waits by sleeping (no sockets needed)
        def __init__(self):
            super().__init__()
            self._selector = _SleepSelector()
        def _process_events(self, events):
            pass
        def _write_to_self(self):
            pass
    def _run(main, *, debug=None, loop_factory=None):
        import asyncio
        from asyncio import events
        outer = events._get_running_loop()   # Pyodide's own loop counts as always running
        events._set_running_loop(None)
        try:
            with asyncio.Runner(debug=debug, loop_factory=loop_factory or _CodepediaLoop) as runner:
                return runner.run(main)
        finally:
            events._set_running_loop(outer)
    _run._codepedia = True
    _run.__doc__ = _a.run.__doc__
    _a.run = _run
del _a
`;
