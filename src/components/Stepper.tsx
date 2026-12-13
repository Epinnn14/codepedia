import { type KeyboardEvent, useMemo, useState } from 'react';
import { highlight } from '../highlight';
import { t } from '../i18n';
import type { Trace, TraceFrame, TraceStep } from '../runtimes/types';

interface Props {
  code: string;
  trace: Trace;
  onClose: () => void;
}

const circled = (n: number) => (n <= 20 ? String.fromCodePoint(0x2460 + n - 1) : `#${n}`);

/** What happens at a step, in one sentence; it is also read out by screen readers. */
function sentence(step: TraceStep, last: boolean, trace: Trace): string {
  if (last && trace.error) return t('stepError', { line: trace.error.line ?? step.line });
  if (last && trace.stopped) return t('stepLimit', { n: trace.limit });
  const frame = step.frames.at(-1);
  if (step.event === 'return') return frame?.name === 'global' ? t('stepDone') : t('stepReturn', { name: frame?.name ?? '', value: step.value ?? 'None' });
  return t('stepLine', { line: step.line });
}

/** Variables that are new or have another value than at the step before, as "frame#depth/name". */
function changed(now: TraceStep, before: TraceStep | undefined): Set<string> {
  const out = new Set<string>();
  if (!before) return out;
  now.frames.forEach((f, i) => {
    const old = before.frames[i]?.name === f.name ? before.frames[i] : undefined;
    for (const [name, text] of f.vars) {
      const prev = old?.vars.find((v) => v[0] === name);
      if (!prev || prev[1] !== text) out.add(`${i}/${name}`);
    }
  });
  return out;
}

/**
 * Step through a Python program: the line that runs next, every variable in every function call,
 * and the output so far. Names that refer to the same list or object get the same number.
 */
export default function Stepper({ code, trace, onClose }: Props) {
  const steps = trace.steps;
  const [i, setI] = useState(0);
  const lines = useMemo(() => code.replace(/\n$/, '').split('\n').map((l) => highlight(l, 'python')), [code]);
  if (steps.length === 0) {
    return (
      <section className="stepper" aria-label={t('stepThrough')}>
        <p className="st-now is-error">{trace.error ? trace.error.message : t('stepDone')}</p>
        <div className="st-bar"><button type="button" className="btn ghost small" onClick={onClose}>{t('stepClose')}</button></div>
      </section>
    );
  }
  const step = steps[i];
  const last = i === steps.length - 1;
  const prev = i > 0 ? steps[i - 1] : undefined;
  const fresh = changed(step, prev);
  const errorLine = last && trace.error ? trace.error.line : null;
  const refs = new Map<number, number>();
  for (const f of step.frames) for (const v of f.vars) if (v[2] !== null) refs.set(v[2], (refs.get(v[2]) ?? 0) + 1);
  const shared = [...refs.values()].some((n) => n > 1);
  const go = (n: number) => setI(Math.max(0, Math.min(steps.length - 1, n)));
  const key = (e: KeyboardEvent) => {
    if ((e.target as HTMLElement).tagName === 'INPUT') return;
    const to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: steps.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault();
    go(to);
  };

  return (
    <section className="stepper" aria-label={t('stepThrough')} onKeyDown={key}>
      <div className="st-bar">
        <span className="st-buttons">
          <button type="button" className="btn ghost small" onClick={() => go(0)} disabled={i === 0} aria-label={t('stepFirst')}>⏮</button>
          <button type="button" className="btn ghost small" onClick={() => go(i - 1)} disabled={i === 0}>◀ {t('stepBack')}</button>
          <button type="button" className="btn small run" onClick={() => go(i + 1)} disabled={last}>{t('stepNext')} ▶</button>
          <button type="button" className="btn ghost small" onClick={() => go(steps.length - 1)} disabled={last} aria-label={t('stepLast')}>⏭</button>
        </span>
        <label className="st-range">
          <span className="sr-only">{t('stepOf', { n: i + 1, total: steps.length })}</span>
          <input type="range" min={0} max={steps.length - 1} value={i} onChange={(e) => go(Number(e.target.value))} />
        </label>
        <span className="st-count" aria-hidden="true">{t('stepOf', { n: i + 1, total: steps.length })}</span>
        <button type="button" className="btn ghost small" onClick={onClose}>{t('stepClose')}</button>
      </div>
      <p className={`st-now${errorLine !== null || (last && trace.stopped) ? ' is-error' : ''}`} aria-live="polite">
        {sentence(step, last, trace)}
        {last && trace.error && <code className="st-err">{trace.error.message}</code>}
      </p>
      <div className="st-grid">
        <ol className="st-code" aria-label={t('stepCode')}>
          {lines.map((html, n) => {
            const no = n + 1;
            const cls = no === errorLine ? 'is-error' : no === step.line ? (step.event === 'return' ? 'is-return' : 'is-next') : prev && no === prev.line ? 'is-prev' : '';
            return (
              <li key={n} className={cls} aria-current={no === step.line ? 'step' : undefined}>
                <span className="st-no" aria-hidden="true">{no}</span>
                <code dangerouslySetInnerHTML={{ __html: html || ' ' }} />
              </li>
            );
          })}
        </ol>
        <div className="st-state">
          <h4>{t('stepVars')}</h4>
          {step.frames.map((f, depth) => <Frame key={depth} frame={f} depth={depth} fresh={fresh} refs={refs} top={depth === step.frames.length - 1} />)}
          {shared && <p className="st-note">{t('stepShared')}</p>}
        </div>
      </div>
      <div className="st-out">
        <h4>{t('stepOutput')}</h4>
        <pre>{trace.output.slice(0, last ? trace.output.length : step.out) || ' '}</pre>
      </div>
      <p className="st-help muted">{t('stepHelp')}</p>
    </section>
  );
}

function Frame({ frame, depth, fresh, refs, top }: { frame: TraceFrame; depth: number; fresh: Set<string>; refs: Map<number, number>; top: boolean }) {
  return (
    <div className={`st-frame${top ? ' is-top' : ''}`}>
      <div className="st-frame-name">{frame.name === 'global' ? t('stepGlobal') : `${frame.name}()`}</div>
      {frame.vars.length === 0 ? (
        <p className="st-empty muted">{t('stepNoVars')}</p>
      ) : (
        <table>
          <tbody>
            {frame.vars.map(([name, text, ref, type]) => (
              <tr key={name} className={fresh.has(`${depth}/${name}`) ? 'is-changed' : undefined}>
                <th scope="row">{name}</th>
                <td>
                  {ref !== null && (
                    <span className={`st-ref${(refs.get(ref) ?? 0) > 1 ? ' is-shared' : ''}`} title={t('stepRef', { type })}>
                      {type} {circled(ref)}
                    </span>
                  )}
                  <code>{text}</code>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
