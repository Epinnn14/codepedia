import { describe, expect, it } from 'vitest';
import { tidyRubyError } from '../src/runtimes/ruby-tidy';

describe('tidyRubyError', () => {
  it('cleans a syntax error: no colours, class on the first line, no loader frames', () => {
    const raw =
      "eval:1:in 'Kernel#load': /main.rb:9: syntax errors found\n  \u001b[2m8 | \u001b[mif x\n\u001b[1;31m> \u001b[m\u001b[2m9 | \u001b[m  puts 1\n  \u001b[2m  | \u001b[m        \u001b[1;31m^\u001b[m expected an `end`\n (SyntaxError)\neval:1:in '<main>'\nmain.rb:in 'Kernel.eval'";
    expect(tidyRubyError(raw)).toBe('main.rb:9: syntax errors found (SyntaxError)\n  8 | if x\n> 9 |   puts 1\n    |         ^ expected an `end`\n');
  });

  it('keeps the program frames of a runtime error and names the top level <main>', () => {
    const raw =
      "/main.rb:2:in 'Integer#/': divided by 0 (ZeroDivisionError)\n/main.rb:2:in 'block in <top (required)>'\n/main.rb:1:in 'Array#each'\n/main.rb:1:in '<top (required)>'\neval:1:in 'Kernel#load'\neval:1:in '<main>'\nmain.rb:in 'Kernel.eval'";
    expect(tidyRubyError(raw)).toBe(
      "main.rb:2:in 'Integer#/': divided by 0 (ZeroDivisionError)\nmain.rb:2:in 'block in <main>'\nmain.rb:1:in 'Array#each'\nmain.rb:1:in '<main>'\n",
    );
  });
});
