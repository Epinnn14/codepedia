import { describe, expect, it } from 'vitest';
import { splitCrash } from '../src/lib/crash';

describe('splitCrash', () => {
  it('splits a Python traceback from what was printed', () => {
    const c = splitCrash('python', 'This line runs\nTraceback (most recent call last):\n  File "main.py", line 2, in <module>\n    Print("This one does not")\n    ^^^^^\nNameError: name \'Print\' is not defined. Did you mean: \'print\'?\n');
    expect(c).toEqual({
      printed: 'This line runs',
      error: expect.stringContaining('Traceback'),
      message: "NameError: name 'Print' is not defined. Did you mean: 'print'?",
      line: 2,
    });
  });
  it('takes the innermost Python frame as the line', () => {
    const c = splitCrash('python', 'Traceback (most recent call last):\n  File "main.py", line 4, in <module>\n    f()\n  File "main.py", line 2, in f\n    1 / 0\nZeroDivisionError: division by zero');
    expect(c?.line).toBe(2);
    expect(c?.printed).toBe('');
  });
  it('finds a Python syntax error without a traceback', () => {
    expect(splitCrash('python', '  File "main.py", line 1\n    print("x"\n         ^\nSyntaxError: \'(\' was never closed')?.message).toBe("SyntaxError: '(' was never closed");
  });
  it('leaves output alone when the program did not crash', () => {
    expect(splitCrash('python', 'ValueError caught: bad\ndone')).toBeNull();
    expect(splitCrash('javascript', 'age 17\nRangeError: not a valid age: "abc"\n  checked abc')).toBeNull();
  });
  it('knows the other languages', () => {
    expect(splitCrash('javascript', 'start\nReferenceError: totl is not defined\n    at main.js:3:13')).toMatchObject({ printed: 'start', message: 'ReferenceError: totl is not defined', line: 3 });
    expect(splitCrash('go', 'start\npanic: runtime error: index out of range [2] with length 2\n\ngoroutine 1 [running]:\nmain.main()\n\t/work/main.go:9 +0x1f')).toMatchObject({ printed: 'start', message: 'runtime error: index out of range [2] with length 2', line: 9 });
    expect(splitCrash('java', 'start\nException in thread "main" java.lang.NullPointerException\n\tat Main.main(Main.java:5)')).toMatchObject({ printed: 'start', message: 'java.lang.NullPointerException', line: 5 });
    expect(splitCrash('kotlin', '5.0\njava.lang.IllegalStateException: pop on an empty stack\nException in thread "main" java.lang.IllegalArgumentException: average needs at least one value\n    at average (Main.kt:2)')).toMatchObject({ printed: '5.0\njava.lang.IllegalStateException: pop on an empty stack', line: 2 });
    expect(splitCrash('csharp', 'before\nUnhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.\n   at Program.<Main>$(String[] args)')).toMatchObject({ printed: 'before', message: 'System.IndexOutOfRangeException: Index was outside the bounds of the array.', line: null });
    expect(splitCrash('php', 'per item: 8\nFatal error:  Uncaught DivisionByZeroError: Division by zero in index.php:4\nStack trace:\n#0 {main}\n  thrown in index.php on line 4')).toMatchObject({ printed: 'per item: 8', line: 4 });
  });
});
