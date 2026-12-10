import { cpp } from '@codemirror/lang-cpp';
import { go } from '@codemirror/lang-go';
import { java } from '@codemirror/lang-java';
import { javascript } from '@codemirror/lang-javascript';
import { php } from '@codemirror/lang-php';
import { python } from '@codemirror/lang-python';
import { rust } from '@codemirror/lang-rust';
import { type Language, LanguageSupport, StreamLanguage } from '@codemirror/language';
import { csharp, kotlin } from '@codemirror/legacy-modes/mode/clike';
import { ruby } from '@codemirror/legacy-modes/mode/ruby';
import { shell } from '@codemirror/legacy-modes/mode/shell';
import type { LangId } from './langs';

const cache = new Map<string, LanguageSupport>();

/** Syntax support for a language id (also accepts "bash", "json" and friends for static blocks). */
export function languageSupport(id: string): LanguageSupport | null {
  if (cache.has(id)) return cache.get(id)!;
  let s: LanguageSupport | null = null;
  switch (id as LangId | 'bash' | 'sh' | 'json' | 'html') {
    case 'python':
      s = python();
      break;
    case 'javascript':
    case 'json':
      s = javascript();
      break;
    case 'typescript':
      s = javascript({ typescript: true });
      break;
    case 'go':
      s = go();
      break;
    case 'java':
      s = java();
      break;
    case 'rust':
      s = rust();
      break;
    case 'c':
    case 'cpp':
      s = cpp();
      break;
    case 'php':
      s = php();
      break;
    case 'csharp':
      s = new LanguageSupport(StreamLanguage.define(csharp));
      break;
    case 'kotlin':
      s = new LanguageSupport(StreamLanguage.define(kotlin));
      break;
    case 'ruby':
      s = new LanguageSupport(StreamLanguage.define(ruby));
      break;
    case 'bash':
    case 'sh':
      s = new LanguageSupport(StreamLanguage.define(shell));
      break;
  }
  if (s) cache.set(id, s);
  return s;
}

export const parserOf = (id: string): Language | null => languageSupport(id)?.language ?? null;
