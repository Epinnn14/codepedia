import { useEffect, useMemo, useRef, useState } from 'react';
import Editor, { type EditorOptions } from '../components/Editor';
import LangDot from '../components/LangDot';
import Output from '../components/Output';
import Stepper from '../components/Stepper';
import { t } from '../i18n';
import { isLang, LANG, LANGS, type LangId } from '../langs';
import { useRoute } from '../router';
import { ideLink, unpack } from '../share';
import { load, save } from '../store';
import { useRun } from '../useRun';

interface Settings extends Required<EditorOptions> {
  layout: 'side' | 'below';
}
const DEFAULTS: Settings = { fontSize: 14, tabSize: 4, wrap: false, lineNumbers: true, layout: 'side' };

/** The IDE: any of the twelve languages, your code kept per language in this browser. */
export default function Ide() {
  const { query } = useRoute();
  const fromLink = query.get('lang');
  const [lang, setLang] = useState<LangId>(() => (fromLink && isLang(fromLink) ? fromLink : load<LangId>('ide:lang', 'python')));
  const [codes, setCodes] = useState<Partial<Record<LangId, string>>>(() => load('ide:code', {}));
  const [stdins, setStdins] = useState<Partial<Record<LangId, string>>>(() => load('ide:stdin', {}));
  const [settings, setSettings] = useState<Settings>(() => ({ ...DEFAULTS, ...load<Partial<Settings>>('ide:settings', {}) }));
  const [panel, setPanel] = useState(false);
  const [toast, setToast] = useState('');
  const runner = useRun(lang);
  const code = codes[lang] ?? LANG[lang].hello;
  const stdin = stdins[lang] ?? '';

  // a link with code (#/ide?lang=go&code=…) opens that code, then the link is tidied up
  useEffect(() => {
    const l = query.get('lang');
    const c = unpack(query.get('code'));
    const s = unpack(query.get('stdin'));
    if (l && isLang(l)) {
      setLang(l);
      if (c !== null) setCodes((all) => ({ ...all, [l]: c }));
      if (s !== null) setStdins((all) => ({ ...all, [l]: s }));
      if (c !== null || s !== null) history.replaceState(null, '', `#/ide?lang=${l}`);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [query.toString()]);

  useEffect(() => save('ide:lang', lang), [lang]);
  const saveTimer = useRef<ReturnType<typeof setTimeout>>();
  useEffect(() => {
    clearTimeout(saveTimer.current);
    saveTimer.current = setTimeout(() => (save('ide:code', codes), save('ide:stdin', stdins)), 300);
  }, [codes, stdins]);
  useEffect(() => save('ide:settings', settings), [settings]);
  useEffect(() => {
    document.title = `IDE · ${LANG[lang].name} · codepedia`;
  }, [lang]);
  useEffect(() => {
    if (!toast) return;
    const id = setTimeout(() => setToast(''), 3000);
    return () => clearTimeout(id);
  }, [toast]);

  const [stepping, setStepping] = useState(false);
  const go = () => {
    if (runner.running) return;
    setStepping(false);
    runner.run(code, stdin);
  };
  const step = () => {
    if (runner.running) return;
    setStepping(true);
    runner.run(code, stdin, { trace: true });
  };
  const unstep = () => {
    if (!stepping) return;
    setStepping(false);
    runner.clear();
  };
  const set = <K extends keyof Settings>(k: K, v: Settings[K]) => setSettings((s) => ({ ...s, [k]: v }));
  const share = async () => {
    const url = `${location.href.split('#')[0]}${ideLink(lang, code, stdin)}`;
    try {
      await navigator.clipboard.writeText(url);
      setToast(t('shareCopied'));
    } catch {
      window.prompt(t('share'), url);
    }
  };
  const download = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([code], { type: 'text/plain' }));
    a.download = LANG[lang].file;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  const l = LANG[lang];
  const info = useMemo(() => `${t('runsWith')} ${l.engine} · ${l.online ? t('onlineOnly') : l.download ? t('firstDownload', { mb: l.download }) : t('inBrowser')}`, [l]);

  return (
    <div className={`ide layout-${settings.layout}`} style={{ '--accent': l.color } as React.CSSProperties}>
      <h1 className="sr-only">{t('ideTitle')}</h1>
      <div className="ide-bar">
        <label className="lang-pick">
          <LangDot lang={lang} />
          <span className="sr-only">{t('language')}</span>
          <select value={lang} onChange={(e) => (runner.clear(), setStepping(false), setLang(e.target.value as LangId))}>
            {LANGS.map((x) => (
              <option key={x.id} value={x.id}>
                {x.name}
              </option>
            ))}
          </select>
        </label>
        <span className="file-name">{l.file}</span>
        <span className="spacer" />
        {runner.running ? (
          <button type="button" className="btn stop" onClick={runner.stop}>
            {t('stop')}
          </button>
        ) : (
          <>
            {lang === 'python' && (
              <button type="button" className="btn ghost" onClick={step} title={t('stepThroughTitle')}>
                {t('stepThrough')}
              </button>
            )}
            <button type="button" className="btn run" onClick={go} title={t('runShortcut')}>
              ▶ {t('run')}
            </button>
          </>
        )}
        <button type="button" className="btn ghost" onClick={share}>
          {t('share')}
        </button>
        <button type="button" className="btn ghost" onClick={download}>
          {t('download')}
        </button>
        <div className="pop-wrap">
          <button type="button" className="btn ghost" aria-expanded={panel} aria-controls="ide-settings" onClick={() => setPanel(!panel)}>
            {t('settings')}
          </button>
          {panel && (
            <div id="ide-settings" className="popover" role="group" aria-label={t('settings')} onKeyDown={(e) => e.key === 'Escape' && setPanel(false)}>
              <label>
                {t('fontSize')}
                <select value={settings.fontSize} onChange={(e) => set('fontSize', Number(e.target.value))}>
                  {[12, 13, 14, 15, 16, 18, 20, 22].map((n) => (
                    <option key={n} value={n}>
                      {n}px
                    </option>
                  ))}
                </select>
              </label>
              <label>
                {t('tabSize')}
                <select value={settings.tabSize} onChange={(e) => set('tabSize', Number(e.target.value))}>
                  {[2, 4, 8].map((n) => (
                    <option key={n} value={n}>
                      {n}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                {t('layout')}
                <select value={settings.layout} onChange={(e) => set('layout', e.target.value as Settings['layout'])}>
                  <option value="side">{t('layoutSide')}</option>
                  <option value="below">{t('layoutBelow')}</option>
                </select>
              </label>
              <label className="check">
                <input type="checkbox" checked={settings.wrap} onChange={(e) => set('wrap', e.target.checked)} />
                {t('wrap')}
              </label>
              <label className="check">
                <input type="checkbox" checked={settings.lineNumbers} onChange={(e) => set('lineNumbers', e.target.checked)} />
                {t('lineNumbers')}
              </label>
              <button
                type="button"
                className="btn ghost small"
                onClick={() => {
                  setCodes((all) => ({ ...all, [lang]: l.hello }));
                  runner.clear();
                  setPanel(false);
                }}
              >
                {t('newTemplate')}
              </button>
            </div>
          )}
        </div>
      </div>
      <div className="ide-main">
        <Editor
          value={code}
          lang={lang}
          onChange={(v) => (unstep(), setCodes((all) => ({ ...all, [lang]: v })))}
          onRun={go}
          label={`${l.name} ${t('ideTitle')}`}
          fill
          fontSize={settings.fontSize}
          tabSize={settings.tabSize}
          wrap={settings.wrap}
          lineNumbers={settings.lineNumbers}
        />
        <div className="ide-io">
          <label className="ide-stdin">
            <span>{t('input')}</span>
            <textarea value={stdin} placeholder={t('inputHint')} spellCheck={false} onChange={(e) => setStdins((all) => ({ ...all, [lang]: e.target.value }))} />
          </label>
          <div className="ide-out">
            <span className="io-label">{t('output')}</span>
            {stepping && runner.result?.trace ? (
              <Stepper code={code} trace={runner.result.trace} onClose={unstep} />
            ) : (
              <Output running={runner.running} status={stepping && runner.running ? runner.status || t('stepRecording') : runner.status} result={runner.result} lang={lang} />
            )}
          </div>
        </div>
      </div>
      <p className="ide-foot">
        {info} · {t('runShortcut')} · {t('savedLocally')}
      </p>
      {toast && (
        <p className="toast" role="status">
          {toast}
        </p>
      )}
    </div>
  );
}
