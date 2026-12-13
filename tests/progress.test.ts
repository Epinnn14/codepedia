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
  it('saves codepedia and ml-atlas values and loads them back', () => {
    const a = new Mem();
    a.setItem('codepedia:read', '["python/intro"]');
    a.setItem('codepedia:passed', '["python/level/beginner"]');
    a.setItem('ml-atlas:progress', '{"levels":{"level-1":1}}');
    a.setItem('other-site', 'x');
    const file = collectProgress(a);
    expect(Object.keys(file.data).sort()).toEqual(['codepedia:passed', 'codepedia:read', 'ml-atlas:progress']);
    const b = new Mem();
    expect(restoreProgress(JSON.stringify(file), b)).toBe(3);
    expect(b.getItem('codepedia:passed')).toBe('["python/level/beginner"]');
    expect(b.getItem('ml-atlas:progress')).toBe('{"levels":{"level-1":1}}');
  });
  it('still loads files saved before ml-atlas was included', () => {
    const b = new Mem();
    const old = { app: 'codepedia', version: 1, savedAt: '', data: { read: '["python/intro"]' } };
    expect(restoreProgress(JSON.stringify(old), b)).toBe(1);
    expect(b.getItem('codepedia:read')).toBe('["python/intro"]');
  });
  it('ignores keys of other sites inside a file', () => {
    const b = new Mem();
    const f = { app: 'codepedia+ml-atlas', version: 2, savedAt: '', data: { 'codepedia:read': '[]', evil: 'x' } };
    expect(restoreProgress(JSON.stringify(f), b)).toBe(1);
    expect(b.getItem('evil')).toBe(null);
  });
  it('refuses files that are not progress files', () => {
    expect(() => restoreProgress('nope', new Mem())).toThrow('not a JSON file');
    expect(() => restoreProgress('{"app":"other","data":{}}', new Mem())).toThrow('not a codepedia progress file');
    expect(() => restoreProgress('{"app":"other"}', new Mem())).toThrow('not a codepedia progress file');
  });
});
