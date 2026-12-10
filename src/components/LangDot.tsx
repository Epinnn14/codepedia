import { LANG, type LangId } from '../langs';

export default function LangDot({ lang }: { lang: LangId }) {
  return <span className="lang-dot" style={{ background: LANG[lang].color }} aria-hidden="true" />;
}
