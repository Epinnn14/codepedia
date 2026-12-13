// Data only the Reference and Difference pages use, kept out of the first bundle.
import differences from '../content/differences.json';
import reference from './generated/reference.json';
import type { LangId } from './langs';

type L10n = { en: string; id: string };
/** the Difference page: what differs between languages for a concept, a fun fact, and one short cell per language */
export const DIFFERENCES = differences as Record<string, { label: L10n; note: L10n; fact: L10n; table: Record<LangId, string | L10n> }>;
const REF = reference as Partial<Record<LangId, Record<string, string>>>;
export const referenceOf = (lang: LangId): Record<string, string> => REF[lang] ?? {};
