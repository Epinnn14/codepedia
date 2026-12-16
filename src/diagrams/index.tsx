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
import NumpyShape from './NumpyShape';
import Broadcasting from './Broadcasting';
import GroupBy from './GroupBy';
import BinarySearch from './BinarySearch';
import MergeSort from './MergeSort';
import Bst from './Bst';
import Bfs from './Bfs';
import { GitSimBasic, GitSimBranch } from './GitSim';
import { CiPipeline, GitAreas, GitRemote, PullRequest } from './GitFlow';
import { SqlJoin, SqlShop } from './SqlDiagrams';
import { ShellSimFiles, ShellSimPipes } from './ShellSim';
import ShellPipe from './ShellPipe';
import { HashSalt, SetVenn } from './MathSecurity';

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
  'numpy-shape': NumpyShape,
  broadcasting: Broadcasting,
  groupby: GroupBy,
  'binary-search': BinarySearch,
  'merge-sort': MergeSort,
  bst: Bst,
  bfs: Bfs,
  'git-areas': GitAreas,
  'git-remote': GitRemote,
  'pull-request': PullRequest,
  'ci-pipeline': CiPipeline,
  'shell-sim': ShellSimFiles,
  'shell-sim-pipes': ShellSimPipes,
  'shell-pipe': ShellPipe,
  'set-venn': SetVenn,
  'hash-salt': HashSalt,
  'sql-shop': SqlShop,
  'sql-join': SqlJoin,
  'git-sim': GitSimBasic,
  'git-sim-branch': GitSimBranch,
};

export default function Diagram({ name }: { name: string }) {
  const l = useLocale();
  const D = ALL[name];
  return D ? <figure className="diagram">{<D l={l} />}</figure> : null;
}
