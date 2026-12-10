import { describe, expect, it } from 'vitest';
import { kotlinFiles } from '../src/runtimes/kotlin';

describe('Kotlin program input', () => {
  it('sends the program alone when there is no input', () => {
    const code = 'fun main() {\n    println("hi")\n}\n';
    expect(kotlinFiles(code, '')).toEqual([{ name: 'File.kt', text: code, publicId: '' }]);
  });

  it('renames main on the same line and feeds the input to System.in', () => {
    const code = '// greet\nfun main() {\n    println(readln())\n}\n';
    const [user, feeder] = kotlinFiles(code, 'Sári\n');
    expect(user.text).toBe('// greet\nfun __codepediaMain() {\n    println(readln())\n}\n');
    expect(user.text.split('\n').length).toBe(code.split('\n').length);
    expect(feeder.text).toContain('__codepediaMain()');
    const b64 = /decode\("([^"]+)"\)/.exec(feeder.text)![1];
    expect(new TextDecoder().decode(Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)))).toBe('Sári\n');
  });

  it('passes args through when main takes them', () => {
    const [user, feeder] = kotlinFiles('fun main(args: Array<String>) = println(readln())\n', 'x\n');
    expect(user.text.startsWith('fun __codepediaMain(args: Array<String>)')).toBe(true);
    expect(feeder.text).toContain('__codepediaMain(args)');
  });
});
