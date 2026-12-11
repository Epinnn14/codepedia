import { describe, expect, it } from 'vitest';
import { csharpSource, tidyCsharpError } from '../src/runtimes/csharp';

describe('C# source', () => {
  it('gives a parameterless Main the string[] parameter the runner passes', () => {
    expect(csharpSource('static void Main()\n{')).toBe('static void Main(string[] __args)\n{');
    expect(csharpSource('public static int Main( ) {')).toBe('public static int Main(string[] __args) {');
    expect(csharpSource('static async Task Main() {')).toBe('static async Task Main(string[] __args) {');
  });

  it('leaves a Main that already takes arguments alone', () => {
    const code = 'static void Main(string[] args) { }';
    expect(csharpSource(code)).toBe(code);
  });

  it('shows an uncaught exception the way dotnet run does', () => {
    const err =
      'System.Reflection.TargetInvocationException: Exception_WrapperMessage ---> System.ArgumentException: bad arg\n   at Program.Main(String[] args)\n   at System.Reflection.MethodBaseInvoker.Invoke()\n   --- End of inner exception stack trace ---';
    expect(tidyCsharpError(err)).toContain('Unhandled exception. System.ArgumentException: bad arg');
  });
});
