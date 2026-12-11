import { describe, expect, it } from 'vitest';
import { USINGS, csharpSource, tidyCsharpError } from '../src/runtimes/csharp';

describe('C# source', () => {
  it('gives a parameterless Main the string[] parameter the runner passes', () => {
    expect(csharpSource('static void Main()\n{')).toBe(USINGS + 'static void Main(string[] __args)\n{');
    expect(csharpSource('public static int Main( ) {')).toBe(USINGS + 'public static int Main(string[] __args) {');
    expect(csharpSource('static async Task Main() {')).toBe(USINGS + 'static async Task Main(string[] __args) {');
  });

  it('leaves a Main that already takes arguments alone', () => {
    const code = 'static void Main(string[] args) { }';
    expect(csharpSource(code)).toBe(USINGS + code);
  });

  it('shows an uncaught exception the way dotnet run does', () => {
    const err =
      'System.Reflection.TargetInvocationException: Exception_WrapperMessage ---> System.ArgumentException: bad arg\n   at Program.Main(String[] args)\n   at System.Reflection.MethodBaseInvoker.Invoke()\n   --- End of inner exception stack trace ---';
    expect(tidyCsharpError(err)).toContain('Unhandled exception. System.ArgumentException: bad arg');
  });

  it('replaces resource keys with the messages dotnet prints', () => {
    const err = 'System.Reflection.TargetInvocationException: x ---> System.IndexOutOfRangeException: Arg_IndexOutOfRangeException\n   at Program.<Main>$(String[] args)';
    expect(tidyCsharpError(err)).toBe('Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.\n   at Program.<Main>$(String[] args)\n');
  });

  it('keeps the implicit usings on one line', () => {
    expect(USINGS).not.toContain('\n');
  });
});
