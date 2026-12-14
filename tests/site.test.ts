import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import names from '../src/diagrams/names.json';
import { STRINGS } from '../src/i18n';
import { LANGS } from '../src/langs';
import { ideLink, unpack } from '../src/share';

describe('site data', () => {
  it('every interface string exists in English and Indonesian', () => {
    for (const [key, v] of Object.entries(STRINGS)) {
      expect(typeof v.en, key).toBe('string');
      expect(typeof v.id, key).toBe('string');
      expect(v.en.length && v.id.length, key).toBeTruthy();
      expect(v.en + v.id, `${key} has an em dash`).not.toContain('—');
    }
  });

  it('every IDE template prints the same greeting', () => {
    expect(LANGS).toHaveLength(12);
    for (const l of LANGS) expect(l.hello, l.id).toContain('hello what can we build now?');
    expect(LANGS[0].hello).toBe('print("hello what can we build now?")\n');
  });

  it('every diagram named in names.json has a component, and the other way round', () => {
    const registry = readFileSync(join(process.cwd(), 'src/diagrams/index.tsx'), 'utf8');
    const registered = [...registry.matchAll(/^\s+'?([\w-]+)'?: \w+,$/gm)].map((m) => m[1]);
    expect([...registered].sort()).toEqual([...names].sort());
    // every component file is used by the registry (a file may hold several related diagrams)
    const files = readdirSync(join(process.cwd(), 'src/diagrams')).filter((f) => /^[A-Z]\w+\.tsx$/.test(f));
    for (const f of files) expect(registry).toContain(`from './${f.replace(/\.tsx$/, '')}'`);
  });

  it('share links carry code and input', () => {
    const code = 'print("héllo")\n# ünïcode & symbols ?=#\n';
    const link = ideLink('python', code, '1\n2\n');
    const q = new URLSearchParams(link.split('?')[1]);
    expect(q.get('lang')).toBe('python');
    expect(unpack(q.get('code'))).toBe(code);
    expect(unpack(q.get('stdin'))).toBe('1\n2\n');
    expect(unpack(null)).toBeNull();
  });
});
