import { useEffect } from 'react';
import Header from './components/Header';
import { t, useLocale } from './i18n';
import { LEVELS, type Level, levelOfTopic } from './content';
import { isLang } from './langs';
import Compare from './pages/Compare';
import Exam from './pages/Exam';
import Home from './pages/Home';
import Ide from './pages/Ide';
import LangPage from './pages/LangPage';
import Lesson from './pages/Lesson';
import Project from './pages/Project';
import Reference from './pages/Reference';
import { useRoute } from './router';

export default function App() {
  const { parts } = useRoute();
  const locale = useLocale();
  const [a, b, c] = parts;
  const path = parts.join('/');
  useEffect(() => {
    if (a !== 'ide') window.scrollTo(0, 0);
    if (!b || a === 'difference' || a === 'compare' || a === 'project') document.title = 'codepedia';
  }, [path, a, b]);
  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);

  let page: JSX.Element;
  if (!a) page = <Home />;
  else if (a === 'ide') page = <Ide />;
  // #/compare/... is the old name of the Difference page
  else if (a === 'difference' || a === 'compare') page = <Compare concept={b} />;
  else if (a === 'reference') page = <Reference key={b ?? 'many'} lang={b} />;
  else if (a === 'project') page = <Project lang={b && isLang(b) ? b : undefined} />;
  else if (isLang(a) && b === 'level' && LEVELS.includes(c as Level)) page = <Exam key={`${a}/level/${c}`} lang={a} level={c as Level} />;
  // old chapter exam links open the exam of the chapter's level
  else if (isLang(a) && b && c === 'exam') page = <Exam key={`${a}/level/${levelOfTopic(b)}`} lang={a} level={levelOfTopic(b)} />;
  else if (isLang(a) && b) page = <Lesson key={`${a}/${b}`} lang={a} slug={b} />;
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
        {page}
      </main>
      {a !== 'ide' && (
        <footer className="site-foot">
          <p>{t('footer')}</p>
        </footer>
      )}
    </>
  );
}
