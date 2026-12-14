import { Arrow, Box, PathArrow, Svg, Txt } from './parts';

type L = { l: 'en' | 'id' };

const AREAS = {
  en: { title: 'Git keeps your work in three places', work: 'Working folder', workSub: 'where you edit', stage: 'Staging area', stageSub: 'ready for the next commit', hist: 'History', histSub: 'saved commits', restore: 'git restore', note: 'git status shows what is in the first two; git log shows the third' },
  id: { title: 'Git menyimpan pekerjaanmu di tiga tempat', work: 'Folder kerja', workSub: 'tempat kamu mengedit', stage: 'Staging area', stageSub: 'siap untuk commit berikutnya', hist: 'Riwayat', histSub: 'commit yang tersimpan', restore: 'git restore', note: 'git status menampilkan isi dua yang pertama; git log menampilkan yang ketiga' },
};
export function GitAreas({ l }: L) {
  const s = AREAS[l];
  return (
    <Svg w={680} h={200} title={s.title}>
      <Box x={20} y={40} w={170} h={56} label={s.work} sub={s.workSub} />
      <Box x={255} y={40} w={170} h={56} label={s.stage} sub={s.stageSub} kind="soft" />
      <Box x={490} y={40} w={170} h={56} label={s.hist} sub={s.histSub} kind="accent" />
      <Arrow x1={192} y1={60} x2={253} y2={60} label="git add" />
      <Arrow x1={427} y1={60} x2={488} y2={60} label="git commit" />
      <PathArrow d="M575,98 C575,142 105,142 105,100" dashed />
      <Txt x={340} y={150} anchor="middle">{s.restore}</Txt>
      <Txt x={20} y={185}>{s.note}</Txt>
    </Svg>
  );
}

const REMOTE = {
  en: { title: 'Your computer and GitHub each have the whole history', local: 'Your computer', localSub: 'local repository', remote: 'GitHub', remoteSub: 'remote "origin"', mate: 'A teammate', mateSub: 'their own clone', note: 'commit works offline; push and pull exchange commits with GitHub' },
  id: { title: 'Komputermu dan GitHub sama-sama punya seluruh riwayat', local: 'Komputermu', localSub: 'repository lokal', remote: 'GitHub', remoteSub: 'remote "origin"', mate: 'Teman setim', mateSub: 'clone miliknya', note: 'commit bisa offline; push dan pull bertukar commit dengan GitHub' },
};
export function GitRemote({ l }: L) {
  const s = REMOTE[l];
  return (
    <Svg w={680} h={200} title={s.title}>
      <Box x={20} y={60} w={170} h={56} label={s.local} sub={s.localSub} />
      <Box x={255} y={60} w={170} h={56} label={s.remote} sub={s.remoteSub} kind="accent" />
      <Box x={490} y={60} w={170} h={56} label={s.mate} sub={s.mateSub} />
      <Arrow x1={192} y1={78} x2={253} y2={78} label="git push" />
      <Arrow x1={253} y1={100} x2={192} y2={100} label="git pull" labelDy={16} />
      <Arrow x1={488} y1={78} x2={427} y2={78} label="git push" />
      <Arrow x1={427} y1={100} x2={488} y2={100} label="git pull" labelDy={16} />
      <Txt x={20} y={170}>{s.note}</Txt>
    </Svg>
  );
}

const PR = {
  en: { title: 'From a branch to main through a pull request', b: 'Branch', bSub: 'commit your work', p: 'Push', pSub: 'to GitHub', pr: 'Pull request', prSub: 'review + checks', m: 'Merge', mSub: 'into main', note: 'main only changes through reviewed, tested pull requests' },
  id: { title: 'Dari branch ke main lewat pull request', b: 'Branch', bSub: 'commit pekerjaanmu', p: 'Push', pSub: 'ke GitHub', pr: 'Pull request', prSub: 'review + check', m: 'Merge', mSub: 'ke main', note: 'main hanya berubah lewat pull request yang sudah di-review dan dites' },
};
export function PullRequest({ l }: L) {
  const s = PR[l];
  const xs = [20, 190, 360, 530];
  const items = [[s.b, s.bSub], [s.p, s.pSub], [s.pr, s.prSub], [s.m, s.mSub]];
  return (
    <Svg w={680} h={170} title={s.title}>
      {items.map(([a, b], i) => <Box key={a} x={xs[i]} y={40} w={130} h={56} label={a} sub={b} kind={i === 2 ? 'accent' : 'plain'} />)}
      {xs.slice(0, 3).map((x, i) => <Arrow key={i} x1={x + 132} y1={68} x2={xs[i + 1] - 2} y2={68} />)}
      <Txt x={20} y={140}>{s.note}</Txt>
    </Svg>
  );
}

const CI = {
  en: { title: 'A CI/CD pipeline: every push goes through the same checks', push: 'git push', pushSub: 'or a pull request', install: 'Install', installSub: 'clean machine', test: 'Test', testSub: 'pytest, lint', build: 'Build', buildSub: 'the app or site', deploy: 'Deploy', deploySub: 'only from main', ci: 'CI: is it still working?', cd: 'CD: ship it', fail: 'a failing step stops the run: a red cross, nothing is deployed' },
  id: { title: 'Pipeline CI/CD: setiap push melewati pemeriksaan yang sama', push: 'git push', pushSub: 'atau pull request', install: 'Install', installSub: 'mesin bersih', test: 'Tes', testSub: 'pytest, lint', build: 'Build', buildSub: 'aplikasi atau situs', deploy: 'Deploy', deploySub: 'hanya dari main', ci: 'CI: apakah masih jalan?', cd: 'CD: kirimkan', fail: 'step yang gagal menghentikan run: silang merah, tidak ada yang di-deploy' },
};
export function CiPipeline({ l }: L) {
  const s = CI[l];
  const xs = [10, 145, 280, 415, 550];
  const items = [[s.push, s.pushSub], [s.install, s.installSub], [s.test, s.testSub], [s.build, s.buildSub], [s.deploy, s.deploySub]];
  return (
    <Svg w={680} h={200} title={s.title}>
      <rect x={140} y={22} width={252} height={98} rx={10} className="d-lane" />
      <rect x={410} y={22} width={256} height={98} rx={10} className="d-lane d-lane-alt" />
      <Txt x={150} y={38} kind="row">{s.ci}</Txt>
      <Txt x={420} y={38} kind="row">{s.cd}</Txt>
      {items.map(([a, b], i) => <Box key={a} x={xs[i]} y={50} w={112} h={56} label={a} sub={b} kind={i === 0 ? 'soft' : i === 4 ? 'accent' : 'plain'} />)}
      {xs.slice(0, 4).map((x, i) => <Arrow key={i} x1={x + 114} y1={78} x2={xs[i + 1] - 2} y2={78} />)}
      <Txt x={10} y={160}>{s.fail}</Txt>
    </Svg>
  );
}
