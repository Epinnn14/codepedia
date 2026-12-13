import concepts from '../content/concepts.json';
import differences from '../content/differences.json';
import topics from '../content/topics.json';
import type { Locale } from './i18n';
import { LANGS, type LangId } from './langs';
import { type Exam, type Lesson, parseExam, parseLesson } from './lib/lesson';
import index from './generated/content-index.json';

export interface Topic {
  slug: string;
  level: 'beginner' | 'intermediate' | 'advanced';
  title: { en: string; id: string };
}
export interface LessonInfo {
  title: string;
  summary: string;
  minutes: number;
  level: string;
  headings: { id: string; text: string }[];
  runnable: number;
}

export const TOPICS = topics as Topic[];
type L10n = { en: string; id: string };
/** the Difference page: what differs between languages for a concept, a fun fact, and one short cell per language */
export const DIFFERENCES = differences as Record<string, { label: L10n; note: L10n; fact: L10n; table: Record<LangId, string | L10n> }>;
export type Level = Topic['level'];
export const LEVELS: Level[] = ['beginner', 'intermediate', 'advanced'];
export const topicsOf = (level: Level) => TOPICS.filter((x) => x.level === level);
export const levelOfTopic = (slug: string): Level => TOPICS.find((x) => x.slug === slug)?.level ?? 'beginner';
/** a level exam asks this many theory questions and coding tasks */
export const THEORY_COUNT = 10;
export const CODING_COUNT = 3;
/** progress key for a passed level exam: "python/level/beginner" */
export const levelKey = (lang: LangId, level: Level) => `${lang}/level/${level}`;
/** Beginner is always open; every next level opens when the level exam before it is passed with 100%. */
export const levelUnlocked = (passed: Set<string>, lang: LangId, level: Level) => {
  const i = LEVELS.indexOf(level);
  return i <= 0 || passed.has(levelKey(lang, LEVELS[i - 1]));
};
export const CONCEPTS = concepts as { id: string; topic: string; title: { en: string; id: string } }[];
const IDX = index as unknown as {
  lessons: Partial<Record<LangId, Record<string, Record<Locale, LessonInfo>>>>;
  exams: Partial<Record<LangId, Record<string, Record<Locale, { questions: number; tasks: number }>>>>;
  minis: Partial<Record<LangId, Partial<Record<Level, Record<Locale, { title: string }>>>>>;
  reference: Partial<Record<LangId, Record<string, string>>>;
  projects: Partial<Record<LangId, { file: string; stdin: string }>>;
};

export const lessonInfo = (lang: LangId, slug: string, locale: Locale): LessonInfo | null => IDX.lessons[lang]?.[slug]?.[locale] ?? null;
export const examInfo = (lang: LangId, slug: string, locale: Locale) => IDX.exams?.[lang]?.[slug]?.[locale] ?? null;
/** progress key for a finished mini project: "python/mini/beginner" */
export const miniKey = (lang: LangId, level: Level) => `${lang}/mini/${level}`;
export const miniInfo = (lang: LangId, level: Level, locale: Locale) => IDX.minis?.[lang]?.[level]?.[locale] ?? null;
export const hasLessons = (lang: LangId) => Object.keys(IDX.lessons[lang] ?? {}).length > 0;
export const lessonCount = (lang: LangId) => Object.keys(IDX.lessons[lang] ?? {}).length;
export const languagesWithLessons = () => LANGS.filter((l) => hasLessons(l.id));
export const referenceOf = (lang: LangId): Record<string, string> => IDX.reference[lang] ?? {};
export const projectOf = (lang: LangId) => IDX.projects[lang] ?? null;
export const topicNumber = (slug: string) => TOPICS.findIndex((t) => t.slug === slug) + 1;

const lessonFiles = import.meta.glob('../content/*/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const examFiles = import.meta.glob('../content/*/exams/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const miniFiles = import.meta.glob('../content/*/mini/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const projectFiles = import.meta.glob('../content/*/project/*', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;

export async function loadLesson(lang: LangId, slug: string, locale: Locale): Promise<Lesson | null> {
  const n = String(topicNumber(slug)).padStart(2, '0');
  const f = lessonFiles[`../content/${lang}/${n}-${slug}.${locale}.md`];
  return f ? parseLesson(await f()) : null;
}

export async function loadExam(lang: LangId, slug: string, locale: Locale): Promise<Exam | null> {
  const n = String(topicNumber(slug)).padStart(2, '0');
  const f = examFiles[`../content/${lang}/exams/${n}-${slug}.${locale}.md`];
  return f ? parseExam(await f()) : null;
}

/** Every chapter exam of a level: the pool a level exam draws its questions and tasks from. */
export async function loadLevelPool(lang: LangId, level: Level, locale: Locale): Promise<{ slug: string; exam: Exam }[]> {
  const all = await Promise.all(topicsOf(level).map(async (tp) => ({ slug: tp.slug, exam: await loadExam(lang, tp.slug, locale) })));
  return all.filter((x): x is { slug: string; exam: Exam } => x.exam !== null);
}

/** The mini project of a level: one larger coding task in the exam format. */
export async function loadMini(lang: LangId, level: Level, locale: Locale): Promise<Exam | null> {
  const f = miniFiles[`../content/${lang}/mini/${level}.${locale}.md`];
  return f ? parseExam(await f()) : null;
}

export async function loadProjectDoc(lang: LangId, locale: Locale): Promise<Lesson | null> {
  const f = lessonFiles[`../content/${lang}/project.${locale}.md`];
  return f ? parseLesson(await f()) : null;
}

export async function loadProjectCode(lang: LangId): Promise<string | null> {
  const p = projectOf(lang);
  const f = p && projectFiles[`../content/${lang}/project/${p.file}`];
  return f ? await f() : null;
}
