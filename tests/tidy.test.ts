import { describe, expect, it } from 'vitest';
import { tidyTraceback } from '../src/runtimes/python-tidy';

describe('Python tracebacks', () => {
  it('keeps only the frames of the user files', () => {
    const tb = [
      'Traceback (most recent call last):',
      '  File "/lib/python314.zip/_pyodide/_base.py", line 597, in eval_code_async',
      '    await CodeRunner(',
      '  File "/home/pyodide/main.py", line 3, in <module>',
      '    f()',
      '  File "/home/pyodide/shapes.py", line 2, in f',
      '    1 / 0',
      '    ~~^~~',
      'ZeroDivisionError: division by zero',
    ].join('\n');
    expect(tidyTraceback(tb)).toBe(
      [
        'Traceback (most recent call last):',
        '  File "main.py", line 3, in <module>',
        '    f()',
        '  File "shapes.py", line 2, in f',
        '    1 / 0',
        '    ~~^~~',
        'ZeroDivisionError: division by zero',
      ].join('\n'),
    );
  });

  it('drops the header for a syntax error, like python does', () => {
    const tb = [
      'Traceback (most recent call last):',
      '  File "/lib/python314.zip/_pyodide/_base.py", line 597, in eval_code',
      '    x',
      '  File "/home/pyodide/main.py", line 1',
      '    print("hi"',
      '         ^',
      "SyntaxError: '(' was never closed",
    ].join('\n');
    expect(tidyTraceback(tb)).toBe(['  File "main.py", line 1', '    print("hi"', '         ^', "SyntaxError: '(' was never closed"].join('\n'));
  });
});
