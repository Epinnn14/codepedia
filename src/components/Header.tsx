import { useEffect, useRef, useState } from 'react';
import { DATA_ATLAS, isTrackId, ML_ATLAS } from '../content';
import { setLocale, t, useLocale } from '../i18n';
import { useRoute } from '../router';
import { type Hit, loadSearchText, search, type SearchText } from '../search';
import { setTheme, type Theme } from '../store';
import LangDot from './LangDot';

const NAV = [
  { href: '#/', key: 'languages', match: (p: string[]) => p.length === 0 || (p.length > 0 && !['difference', 'compare', 'reference', 'project', 'ide', 'ai', 'tracks'].includes(p[0]) && !isTrackId(p[0])) },
  { href: '#/difference', key: 'difference', match: (p: string[]) => p[0] === 'difference' || p[0] === 'compare' },
  { href: '#/reference', key: 'reference', match: (p: string[]) => p[0] === 'reference' },
  { href: '#/project', key: 'project', match: (p: string[]) => p[0] === 'project' },
  { href: '#/ide', key: 'ide', match: (p: string[]) => p[0] === 'ide' },
  { href: '#/tracks', key: 'tracksNav', match: (p: string[]) => p[0] === 'tracks' || isTrackId(p[0]) },
  { href: '#/ai', key: 'aiNav', match: (p: string[]) => p[0] === 'ai' },
] as const;

export default function Header() {
  const locale = useLocale();
  const { parts } = useRoute();
  const [theme, setT] = useState<Theme>(() => (document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light'));
  const [open, setOpen] = useState(false);
  const [menu, setMenu] = useState(false);
  useEffect(() => setMenu(false), [parts.join('/')]);
  // sticky bars below the header (chapter progress, reference columns) start where the header ends
  const headRef = useRef<HTMLElement>(null);
  useEffect(() => {
    const el = headRef.current;
    if (!el || !('ResizeObserver' in window)) return;
    const ro = new ResizeObserver(() => document.documentElement.style.setProperty('--head-h', `${el.offsetHeight}px`));
    ro.observe(el);
    return () => ro.disconnect();
  }, []);
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.key === 'k' && (e.ctrlKey || e.metaKey)) || (e.key === '/' && !(e.target as HTMLElement).closest('input, textarea, .cm-editor'))) {
        e.preventDefault();
        setOpen(true);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);
  const flip = () => {
    const next = theme === 'dark' ? 'light' : 'dark';
    setT(next);
    setTheme(next);
  };
  return (
    <header className="site-head" ref={headRef}>
      <a className="skip" href="#main" onClick={(e) => (e.preventDefault(), document.getElementById('main')?.focus())}>
        {t('skip')}
      </a>
      <a className="brand" href="#/" aria-label="codepedia, home">
        code<span>pedia</span>
      </a>
      <button type="button" className="btn ghost menu-btn" aria-expanded={menu} aria-controls="site-nav" onClick={() => setMenu(!menu)}>
        {menu ? '✕' : '☰'}
        <span className="sr-only">Menu</span>
      </button>
      <nav id="site-nav" className={`site-nav${menu ? ' open' : ''}`} aria-label="Main">
        {NAV.map((n) => (
          <a key={n.key} href={n.href} aria-current={n.match(parts) ? 'page' : undefined}>
            {t(n.key)}
          </a>
        ))}
        <a className="site-jump" href={ML_ATLAS} aria-label={t('otherSite')}>
          ml-atlas
        </a>
        <a className="site-jump" href={DATA_ATLAS} aria-label={t('dataSiteNav')}>
          data-atlas
        </a>
      </nav>
      <div className="head-tools">
        <button type="button" className="search-btn" onClick={() => setOpen(true)} aria-haspopup="dialog">
          <svg className="search-ico" viewBox="0 0 20 20" width="18" height="18" aria-hidden="true">
            <circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" strokeWidth="1.8" />
            <path d="M12.6 12.6 17 17" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
          </svg>
          <span>{t('search')}</span>
          <kbd>/</kbd>
        </button>
        <div className="seg" role="group" aria-label={t('language')}>
          {(['en', 'id'] as const).map((l) => (
            <button key={l} type="button" aria-pressed={locale === l} onClick={() => setLocale(l)} lang={l}>
              {l.toUpperCase()}
            </button>
          ))}
        </div>
        <button type="button" className="btn ghost theme-btn" onClick={flip} aria-label={`${t('theme')}: ${theme === 'dark' ? t('dark') : t('light')}`}>
          {theme === 'dark' ? '☾' : '☀'}
        </button>
      </div>
      {open && <SearchDialog onClose={() => setOpen(false)} />}
    </header>
  );
}

function SearchDialog({ onClose }: { onClose: () => void }) {
  const locale = useLocale();
  const [q, setQ] = useState('');
  const [sel, setSel] = useState(0);
  const input = useRef<HTMLInputElement>(null);
  const [texts, setTexts] = useState<SearchText>({});
  useEffect(() => {
    let live = true;
    void loadSearchText().then((x) => live && setTexts(x));
    return () => void (live = false);
  }, []);
  const hits: Hit[] = search(q, locale, texts);
  useEffect(() => input.current?.focus(), []);
  useEffect(() => setSel(0), [q]);
  const go = (h: Hit) => {
    location.hash = h.href.slice(1);
    onClose();
  };
  return (
    <div className="dialog-back" onMouseDown={(e) => e.target === e.currentTarget && onClose()}>
      <div className="dialog search" role="dialog" aria-modal="true" aria-label={t('search')}>
        <input
          ref={input}
          type="search"
          value={q}
          placeholder={t('searchPlaceholder')}
          aria-label={t('search')}
          aria-controls="search-results"
          onChange={(e) => setQ(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Escape') onClose();
            if (e.key === 'ArrowDown') (e.preventDefault(), setSel((s) => Math.min(s + 1, hits.length - 1)));
            if (e.key === 'ArrowUp') (e.preventDefault(), setSel((s) => Math.max(s - 1, 0)));
            if (e.key === 'Enter' && hits[sel]) go(hits[sel]);
          }}
        />
        <ul id="search-results" className="hits" role="listbox" aria-label={t('search')}>
          {q.trim() && !hits.length && <li className="hit-none">{t('noResults')}</li>}
          {hits.map((h, i) => (
            <li key={h.href} role="option" aria-selected={i === sel}>
              <a href={h.href} onClick={onClose} onMouseEnter={() => setSel(i)}>
                <span className="hit-title">
                  {h.lang && <LangDot lang={h.lang} />}
                  {h.title}
                </span>
                <span className="hit-sub">{h.sub}</span>
              </a>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
