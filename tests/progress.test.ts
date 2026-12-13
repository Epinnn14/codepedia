import { describe, expect, it } from 'vitest';
import { collectProgress, restoreProgress } from '../src/progress';

class Mem implements Storage {
  private m = new Map<string, string>();
  get length() {
    return this.m.size;
  }
  key(i: number) {
    return [...this.m.keys()][i] ?? null;
  }
  getItem(k: string) {
    return this.m.get(k) ?? null;
  }
  setItem(k: string, v: string) {
    this.m.set(k, v);
  }
  removeItem(k: string) {
    this.m.delete(k);
  }
  clear() {
    this.m.clear();
  }
}

describe('progress file', () => {
  it('saves only codepedia values and loads them back', () => {
    const a = new Mem();
    a.setItem('codepedia:read', '["python/intro"]');
    a.setItem('codepedia:passed', '["python/level/beginner"]');
    a.setItem('other-site', 'x');
    const file = collectProgress(a);
    expect(Object.keys(file.data).sort()).toEqual(['passed', 'read']);
    const b = new Mem();
    expect(restoreProgress(JSON.stringify(file), b)).toBe(2);
    expect(b.getItem('codepedia:passed')).toBe('["python/level/beginner"]');
  });
  it('refuses files that are not progress files', () => {
    expect(() => restoreProgress('nope', new Mem())).toThrow('not a JSON file');
    expect(() => restoreProgress('{"app":"other"}', new Mem())).toThrow('not a codepedia progress file');
  });
});
