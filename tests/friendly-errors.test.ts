import { describe, expect, it } from 'vitest';
import { friendlyError } from '../src/lib/friendly-errors';

describe('friendly error notes', () => {
  it('explains common messages in each language', () => {
    expect(friendlyError('python', "NameError: name 'totl' is not defined", 'en')).toContain('`totl`');
    expect(friendlyError('go', './main.go:5:2: declared and not used: total', 'en')).toContain('`total`');
    expect(friendlyError('rust', 'error[E0382]: borrow of moved value: `v`', 'id')).toContain('.clone()');
    expect(friendlyError('php', 'Warning: Undefined variable $nmae in index.php on line 3', 'en')).toContain('`$nmae`');
    expect(friendlyError('kotlin', "Main.kt:3:5: error: 'val' cannot be reassigned.", 'en')).toContain('`var`');
    expect(friendlyError('java', 'Main.java:4: error: cannot find symbol', 'en')).toContain('import');
  });
  it('ignores colour codes and messages it does not know', () => {
    expect(friendlyError('rust', '\x1b[1m\x1b[38;5;9merror\x1b[0m: this arithmetic operation will overflow', 'en')).toContain('checked_add');
    expect(friendlyError('python', 'ValueError: below absolute zero', 'en')).toBeNull();
    expect(friendlyError('go', '', 'en')).toBeNull();
  });
  it('only uses rules meant for the language', () => {
    expect(friendlyError('javascript', 'IndentationError: unexpected indent', 'en')).toBeNull();
  });
});
