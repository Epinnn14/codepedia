import { describe, expect, it } from 'vitest';
import { javaSource, tidyJavaStderr } from '../src/runtimes/java-shim';

describe('javaSource', () => {
  const src = 'public class Main {\n    public static void main(String[] args) throws Exception {\n        System.out.printf("%d%%%n", e.getMessage().length());\n    }\n}\n';
  const out = javaSource(src);
  it('keeps every line of the program on the same line number', () => {
    expect(out.split('\n').slice(0, 5).length).toBe(5);
    expect(out.split('\n')[1]).toContain('static void __codepediaMain(String[] args) throws Exception {');
  });
  it('rewrites getMessage and %n', () => {
    expect(out).toContain('__Codepedia.message(e).length()');
    expect(out).toContain('"%d%%\\n"');
    expect(javaSource('"100%%n"')).toContain('"100%%n"');
  });
});

describe('tidyJavaStderr', () => {
  it('keeps only the learner’s frames', () => {
    const raw = 'Exception in thread "main" java.lang.IllegalStateException: boom\n\tat Main.helper(Main.java:4)\n\tat Main.__codepediaMain(Main.java:7)\n\tat Main$main$lambda$_1_0.run(Main.java:2)\n\tat __Codepedia.run(Main.java:17)\n\tat Main.main(Main.java:2)\n\tat org.teavm.runtime.Fiber.start(Fiber.java:317)\n';
    expect(tidyJavaStderr(raw)).toBe('Exception in thread "main" java.lang.IllegalStateException: boom\n\tat Main.helper(Main.java:4)\n\tat Main.main(Main.java:7)\n');
  });
});
