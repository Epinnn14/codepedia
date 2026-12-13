import { autocompletion, closeBrackets, closeBracketsKeymap, completionKeymap } from '@codemirror/autocomplete';
import { defaultKeymap, history, historyKeymap, indentWithTab } from '@codemirror/commands';
import { bracketMatching, foldGutter, indentOnInput, indentUnit, syntaxHighlighting } from '@codemirror/language';
import { highlightSelectionMatches, searchKeymap } from '@codemirror/search';
import { Compartment, EditorState } from '@codemirror/state';
import { drawSelection, EditorView, highlightActiveLine, highlightActiveLineGutter, keymap, lineNumbers, placeholder } from '@codemirror/view';
import { classHighlighter } from '@lezer/highlight';
import { useEffect, useRef } from 'react';
import { languageSupport, useLanguages } from '../editor-langs';

export interface EditorOptions {
  fontSize?: number;
  tabSize?: number;
  wrap?: boolean;
  lineNumbers?: boolean;
}

interface Props extends EditorOptions {
  value: string;
  lang: string;
  onChange?: (v: string) => void;
  onRun?: () => void;
  label: string;
  className?: string;
  /** grow with the content (lesson examples) or fill the box (IDE) */
  fill?: boolean;
}

const theme = EditorView.theme({
  '&': { backgroundColor: 'var(--code-bg)', color: 'var(--ink)' },
  '.cm-content': { fontFamily: 'var(--mono)', caretColor: 'var(--ink)', padding: '10px 0' },
  '.cm-gutters': { backgroundColor: 'var(--code-bg)', color: 'var(--muted)', border: 'none' },
  '.cm-activeLine': { backgroundColor: 'var(--code-line)' },
  '.cm-activeLineGutter': { backgroundColor: 'var(--code-line)' },
  '&.cm-focused': { outline: 'none' },
  '.cm-selectionBackground, &.cm-focused .cm-selectionBackground, ::selection': { backgroundColor: 'var(--selection) !important' },
  '.cm-cursor': { borderLeftColor: 'var(--ink)' },
  '.cm-tooltip': { backgroundColor: 'var(--paper)', border: '1px solid var(--rule)', color: 'var(--ink)' },
  '.cm-tooltip-autocomplete ul li[aria-selected]': { backgroundColor: 'var(--selection)', color: 'var(--ink)' },
});

/** A CodeMirror 6 editor. Ctrl/⌘ + Enter runs the code. */
export default function Editor({ value, lang, onChange, onRun, label, className, fill, fontSize = 14, tabSize = 4, wrap = false, lineNumbers: numbers = true }: Props) {
  const host = useRef<HTMLDivElement>(null);
  const view = useRef<EditorView | null>(null);
  const cb = useRef({ onChange, onRun });
  cb.current = { onChange, onRun };
  const conf = useRef({ lang: new Compartment(), look: new Compartment() });
  const grammars = useLanguages(); // the grammar may arrive after the editor is made

  const look = () => [
    EditorState.tabSize.of(tabSize),
    indentUnit.of(lang === 'go' ? '\t' : ' '.repeat(tabSize)),
    wrap ? EditorView.lineWrapping : [],
    numbers ? [lineNumbers(), highlightActiveLineGutter(), foldGutter()] : [],
    EditorView.theme({ '.cm-content, .cm-gutters': { fontSize: `${fontSize}px` } }),
  ];

  useEffect(() => {
    const v = new EditorView({
      parent: host.current!,
      state: EditorState.create({
        doc: value,
        extensions: [
          conf.current.lang.of(languageSupport(lang) ?? []),
          conf.current.look.of(look()),
          history(),
          drawSelection(),
          highlightActiveLine(),
          indentOnInput(),
          bracketMatching(),
          closeBrackets(),
          autocompletion(),
          highlightSelectionMatches(),
          syntaxHighlighting(classHighlighter),
          placeholder(''),
          theme,
          keymap.of([
            { key: 'Mod-Enter', run: () => (cb.current.onRun?.(), true) },
            { key: 'Shift-Enter', run: () => (cb.current.onRun?.(), true) },
            ...closeBracketsKeymap,
            ...defaultKeymap,
            ...searchKeymap,
            ...historyKeymap,
            ...completionKeymap,
            indentWithTab,
          ]),
          EditorView.updateListener.of((u) => u.docChanged && cb.current.onChange?.(u.state.doc.toString())),
          // tabindex keeps a read-only editor reachable by keyboard, so long lines can be scrolled with the arrow keys
          EditorView.contentAttributes.of({ 'aria-label': label, tabindex: '0' }),
        ],
      }),
    });
    view.current = v;
    // measure again once the code font has loaded (the gutter is laid out with the first font)
    void document.fonts?.ready.then(() => v.requestMeasure());
    return () => v.destroy();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // the value changed from outside (Reset, a shared link, another language)
  useEffect(() => {
    const v = view.current;
    if (v && v.state.doc.toString() !== value) v.dispatch({ changes: { from: 0, to: v.state.doc.length, insert: value } });
  }, [value]);

  useEffect(() => {
    view.current?.dispatch({ effects: conf.current.lang.reconfigure(languageSupport(lang) ?? []) });
  }, [lang, grammars]);

  useEffect(() => {
    view.current?.dispatch({ effects: conf.current.look.reconfigure(look()) });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [fontSize, tabSize, wrap, numbers, lang]);

  return <div ref={host} className={`editor${fill ? ' fill' : ''}${className ? ` ${className}` : ''}`} />;
}
