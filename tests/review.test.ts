import { describe, expect, it } from 'vitest';
import { nextEntry, today } from '../src/lib/review';

const day = (s: string) => new Date(`${s}T10:00:00`);

describe('questions answered wrongly come back', () => {
  it('a wrong answer schedules the question for tomorrow', () => {
    expect(nextEntry(undefined, false, day('2026-12-13'))).toEqual({ due: '2026-12-14', step: 0 });
  });
  it('right answers on the due day push it out to 3 and 7 days, then it is learned', () => {
    const a = nextEntry({ due: '2026-12-14', step: 0 }, true, day('2026-12-14'));
    expect(a).toEqual({ due: '2026-12-17', step: 1 });
    const b = nextEntry(a, true, day('2026-12-17'));
    expect(b).toEqual({ due: '2026-12-24', step: 2 });
    expect(nextEntry(b, true, day('2026-12-24'))).toBeUndefined();
  });
  it('a right answer before the due day changes nothing, a wrong one starts over', () => {
    const e = { due: '2026-12-17', step: 1 };
    expect(nextEntry(e, true, day('2026-12-15'))).toBe(e);
    expect(nextEntry(e, false, day('2026-12-15'))).toEqual({ due: '2026-12-16', step: 0 });
    expect(nextEntry(undefined, true, day('2026-12-15'))).toBeUndefined();
  });
  it('dates are local and cross month ends', () => {
    expect(today(1, day('2026-12-31'))).toBe('2027-01-01');
  });
});
