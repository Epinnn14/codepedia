import { lazy, Suspense, useEffect } from 'react';
import Footer from './components/Footer';
import Header from './components/Header';
import { t, useLocale } from './i18n';
import { LEVELS, type Level, isTrackId } from './content';
import { isLang } from './langs';
import Home from './pages/Home';
import LangPage from './pages/LangPage';
import { useRoute } from './router';

// Home and the language pages load with the app; every other page (and the editor and runtimes it
// brings) loads the first time it is opened
const Ai = lazy(() => import('./pages/Ai'));
const Certificate = lazy(() => import('./pages/Certificate'));
const Compare = lazy(() => import('./pages/Compare'));
const Exam = lazy(() => import('./pages/Exam'));
const Ide = lazy(() => import('./pages/Ide'));
const Track = lazy(() => import('./pages/Track'));
const Lesson = lazy(() => import('./pages/Lesson'));
const Mini = lazy(() => import('./pages/Mini'));
const Practice = lazy(() => import('./pages/Practice'));
const Project = lazy(() => import('./pages/Project'));
const Reference = lazy(() => import('./pages/Reference'));

export default function App() {
  const { parts, query } = useRoute();
  const locale = useLocale();
  const [a, b, c] = parts;
  const path = parts.join('/');
  useEffect(() => {
    if (a !== 'ide') window.scrollTo(0, 0);
    if ((!b && a !== 'ai' && !isTrackId(a) && a !== 'tracks') || a === 'difference' || a === 'compare' || a === 'project') document.title = 'codepedia';
  }, [path, a, b]);
  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);

  let page: JSX.Element;
  if (!a) page = <Home />;
  else if (a === 'ide') page = <Ide />;
  else if (a === 'ai') page = <Ai />;
  else if (a === 'tracks' && !b) page = <Track key="hub" />;
  else if (isTrackId(a) && !c) page = <Track key={`${a}/${b ?? ''}`} track={a} slug={b} />;
  // #/compare/... is the old name of the Difference page
  else if (a === 'difference' || a === 'compare') page = <Compare concept={b} />;
  else if (a === 'reference') page = <Reference key={b ?? 'many'} lang={b} />;
  else if (a === 'project') page = <Project lang={b && isLang(b) ? b : undefined} />;
  else if (isLang(a) && b === 'certificate' && !c) page = <Certificate lang={a} />;
  else if (isLang(a) && b === 'mini' && LEVELS.includes(c as Level)) page = <Mini key={`${a}/mini/${c}`} lang={a} level={c as Level} />;
  else if (isLang(a) && b === 'level' && LEVELS.includes(c as Level)) page = <Exam key={`${a}/level/${c}`} lang={a} level={c as Level} />;
  // #/<lang>/<topic>/exam is the old address of the chapter exam, which is now the chapter's practice
  else if (isLang(a) && b && (c === 'practice' || c === 'exam')) page = <Practice key={`${a}/${b}/practice`} lang={a} slug={b} />;
  else if (isLang(a) && b) page = <Lesson key={`${a}/${b}/${query.get('read') ?? ''}`} lang={a} slug={b} preview={query.get('read') === '1'} />;
  else if (isLang(a)) page = <LangPage lang={a} />;
  else
    page = (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        <a href="#/">{t('home')}</a>
      </div>
    );

  return (
    <>
      <Header />
      <main id="main" tabIndex={-1} className={a === 'ide' ? 'main-ide' : 'main'}>
        <Suspense fallback={<p className="loading">…</p>}>{page}</Suspense>
      </main>
      {a !== 'ide' && (
        <Footer />
      )}
    </>
  );
}
