import concepts from '../content/concepts.json';
import topics from '../content/topics.json';
import type { Locale } from './i18n';
import { LANGS, type LangId } from './langs';
import { type Exam, type Lesson, parseExam, parseLesson } from './lib/lesson';
import index from './generated/content-index.json';

/** The three levels with an exam each. */
export type Level = 'beginner' | 'intermediate' | 'advanced';
/** A level, or an extra track for one language (Python: data structures and algorithms, and Python for data), which has no level exam. */
export type Section = Level | 'dsa' | 'data';
/** the extra tracks, in the order they are shown */
export const TRACKS = ['dsa', 'data'] as const;
export const isTrack = (s: string): s is 'dsa' | 'data' => s === 'dsa' || s === 'data';
export interface Topic {
  slug: string;
  level: Section;
  /** only these languages have the topic (the Python data chapters) */
  langs?: string[];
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
export const LEVELS: Level[] = ['beginner', 'intermediate', 'advanced'];
export const topicsOf = (level: Section) => TOPICS.filter((x) => x.level === level);
export const levelOfTopic = (slug: string): Section => TOPICS.find((x) => x.slug === slug)?.level ?? 'beginner';
/** the section a locked section waits for: the level before it, or Intermediate for an extra track */
export const sectionBefore = (s: Section): Level | undefined => (isTrack(s) ? 'intermediate' : LEVELS[LEVELS.indexOf(s) - 1]);
/** a level exam asks this many theory questions and coding tasks */
export const THEORY_COUNT = 10;
export const CODING_COUNT = 3;
/** progress key for a passed level exam: "python/level/beginner" */
export const levelKey = (lang: LangId, level: Level) => `${lang}/level/${level}`;
/** Beginner is always open; every next level opens when the level exam before it is passed with 100%.
 * The Python tracks open with Advanced, after the Intermediate exam. */
export const levelUnlocked = (passed: Set<string>, lang: LangId, level: Section) => {
  const before = sectionBefore(level);
  return !before || passed.has(levelKey(lang, before));
};
export const ML_ATLAS = 'https://epinnn14.github.io/ml-atlas/';
export const CONCEPTS = concepts as { id: string; topic: string; title: { en: string; id: string } }[];
/** A chapter of the Git, GitHub and CI/CD track, which every language shares. */
export interface GitChapter {
  slug: string;
  n: number;
  en: GitInfo;
  id: GitInfo;
}
export interface GitInfo {
  title: string;
  summary: string;
  minutes: number;
  headings: { id: string; text: string }[];
}
const IDX = index as unknown as {
  lessons: Partial<Record<LangId, Record<string, Record<Locale, LessonInfo>>>>;
  exams: Partial<Record<LangId, Record<string, Record<Locale, { questions: number; tasks: number }>>>>;
  minis: Partial<Record<LangId, Partial<Record<Level, Record<Locale, { title: string }>>>>>;
  projects: Partial<Record<LangId, { file: string; stdin: string }>>;
  git: GitChapter[];
};

export const lessonInfo = (lang: LangId, slug: string, locale: Locale): LessonInfo | null => IDX.lessons[lang]?.[slug]?.[locale] ?? null;
export const examInfo = (lang: LangId, slug: string, locale: Locale) => IDX.exams?.[lang]?.[slug]?.[locale] ?? null;
/** progress key for a finished mini project: "python/mini/beginner" */
export const miniKey = (lang: LangId, level: Level) => `${lang}/mini/${level}`;
export const miniInfo = (lang: LangId, level: Level, locale: Locale) => IDX.minis?.[lang]?.[level]?.[locale] ?? null;
export const hasLessons = (lang: LangId) => Object.keys(IDX.lessons[lang] ?? {}).length > 0;
export const lessonCount = (lang: LangId) => Object.keys(IDX.lessons[lang] ?? {}).length;
export const languagesWithLessons = () => LANGS.filter((l) => hasLessons(l.id));
export const projectOf = (lang: LangId) => IDX.projects[lang] ?? null;
export const topicNumber = (slug: string) => TOPICS.findIndex((t) => t.slug === slug) + 1;

const lessonFiles = import.meta.glob('../content/*/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const examFiles = import.meta.glob('../content/*/exams/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const miniFiles = import.meta.glob('../content/*/mini/*.md', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>;
const bugFiles = import.meta.glob('../content/*/bugs.json', { import: 'default' }) as Record<string, () => Promise<Record<string, Bug>>>;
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

/** A chapter's "fix the bug" task: one exam task's model solution with one line changed. */
export interface Bug {
  task: number;
  line: number;
  code: string;
}
export async function loadBug(lang: LangId, slug: string): Promise<Bug | null> {
  const f = bugFiles[`../content/${lang}/bugs.json`];
  return f ? ((await f())[slug] ?? null) : null;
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

/** Git, GitHub and CI/CD: one track for every language, open after the Intermediate exam in any language. */
export const GIT = IDX.git ?? [];
export const gitKey = (slug: string) => `git/${slug}`;
export const gitUnlocked = (passed: Set<string>) => [...passed].some((k) => /^[a-z]+\/level\/(intermediate|advanced)$/.test(k));
export async function loadGitLesson(slug: string, locale: Locale): Promise<Lesson | null> {
  const ch = GIT.find((g) => g.slug === slug);
  const f = ch && lessonFiles[`../content/git/${String(ch.n).padStart(2, '0')}-${slug}.${locale}.md`];
  return f ? parseLesson(await f()) : null;
}
