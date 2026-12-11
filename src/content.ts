import concepts from '../content/concepts.json';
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
  text: string;
}

export const TOPICS = topics as Topic[];
export const CONCEPTS = concepts as { id: string; topic: string; title: { en: string; id: string } }[];
const IDX = index as unknown as {
  lessons: Partial<Record<LangId, Record<string, Record<Locale, LessonInfo>>>>;
  exams: Partial<Record<LangId, Record<string, Record<Locale, { questions: number; tasks: number }>>>>;
  reference: Partial<Record<LangId, Record<string, string>>>;
  projects: Partial<Record<LangId, { file: string; stdin: string }>>;
};

export const lessonInfo = (lang: LangId, slug: string, locale: Locale): LessonInfo | null => IDX.lessons[lang]?.[slug]?.[locale] ?? null;
export const examInfo = (lang: LangId, slug: string, locale: Locale) => IDX.exams?.[lang]?.[slug]?.[locale] ?? null;
export const hasLessons = (lang: LangId) => Object.keys(IDX.lessons[lang] ?? {}).length > 0;
export const lessonCount = (lang: LangId) => Object.keys(IDX.lessons[lang] ?? {}).length;
export const languagesWithLessons = () => LANGS.filter((l) => hasLessons(l.id));
export const referenceOf = (lang: LangId): Record<string, string> => IDX.reference[lang] ?? {};
export const projectOf = (lang: LangId) => IDX.projects[lang] ?? null;
export const topicNumber = (slug: string) => TOPICS.findIndex((t) => t.slug === slug) + 1;

const lessonFiles = import.meta.glob('../content/*/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const examFiles = import.meta.glob('../content/*/exams/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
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

export async function loadProjectDoc(lang: LangId, locale: Locale): Promise<Lesson | null> {
  const f = lessonFiles[`../content/${lang}/project.${locale}.md`];
  return f ? parseLesson(await f()) : null;
}

export async function loadProjectCode(lang: LangId): Promise<string | null> {
  const p = projectOf(lang);
  const f = p && projectFiles[`../content/${lang}/project/${p.file}`];
  return f ? await f() : null;
}
