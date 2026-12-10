import { useLocale } from '../i18n';
import CallStack from './CallStack';
import ClassInstances from './ClassInstances';
import EventLoop from './EventLoop';
import ExceptionFlow from './ExceptionFlow';
import HashBuckets from './HashBuckets';
import HowCodeRuns from './HowCodeRuns';
import ListIndex from './ListIndex';
import NamesObjects from './NamesObjects';
import Pipeline from './Pipeline';
import ShallowCopy from './ShallowCopy';

const ALL: Record<string, (p: { l: 'en' | 'id' }) => JSX.Element> = {
  'how-code-runs': HowCodeRuns,
  'names-objects': NamesObjects,
  'call-stack': CallStack,
  'list-index': ListIndex,
  'hash-buckets': HashBuckets,
  'class-instances': ClassInstances,
  'exception-flow': ExceptionFlow,
  pipeline: Pipeline,
  'shallow-copy': ShallowCopy,
  'event-loop': EventLoop,
};

export default function Diagram({ name }: { name: string }) {
  const l = useLocale();
  const D = ALL[name];
  return D ? <figure className="diagram">{<D l={l} />}</figure> : null;
}
