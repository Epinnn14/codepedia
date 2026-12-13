import { Svg, Txt } from './parts';

const T = {
  en: { title: 'Binary search for 40: every comparison rules out half of what is left', round: 'step', steps: ['19 < 40: the answer is to the right', '31 < 40: still to the right', '40 found after 3 comparisons'], out: 'grey: ruled out' },
  id: { title: 'Binary search mencari 40: setiap perbandingan membuang separuh sisanya', round: 'langkah', steps: ['19 < 40: jawabannya di kanan', '31 < 40: masih di kanan', '40 ketemu setelah 3 perbandingan'], out: 'abu-abu: sudah dibuang' },
};

const VALUES = [3, 8, 12, 19, 25, 31, 40, 52];
const ROUNDS = [
  { lo: 0, hi: 7, mid: 3 },
  { lo: 4, hi: 7, mid: 5 },
  { lo: 6, hi: 7, mid: 6 },
];

export default function BinarySearch({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const x0 = 90;
  const w = 40;
  return (
    <Svg w={680} h={250} title={s.title}>
      {VALUES.map((_, i) => (
        <Txt key={i} x={x0 + i * w + w / 2} y={24} kind="row" anchor="middle">{String(i)}</Txt>
      ))}
      {ROUNDS.map((r, k) => {
        const y = 36 + k * 66;
        return (
          <g key={k}>
            <Txt x={20} y={y + 25} kind="row">{`${s.round} ${k + 1}`}</Txt>
            {VALUES.map((v, i) => {
              const kind = i === r.mid ? 'd-accent' : i < r.lo || i > r.hi ? 'd-soft d-ghost' : 'd-plain';
              return (
                <g key={i} className={`d-box ${kind}`}>
                  <rect x={x0 + i * w} y={y} width={w} height={36} />
                  <text x={x0 + i * w + w / 2} y={y + 23} textAnchor="middle" className="d-mono">{v}</text>
                </g>
              );
            })}
            {r.lo !== r.mid && <Txt x={x0 + r.lo * w + 4} y={y + 52} kind="sub">lo</Txt>}
            <Txt x={x0 + r.mid * w + w / 2} y={y + 52} kind="sub" anchor="middle">{r.lo === r.mid ? 'lo, mid' : 'mid'}</Txt>
            <Txt x={x0 + (r.hi + 1) * w - 4} y={y + 52} kind="sub" anchor="end">hi</Txt>
            <Txt x={x0 + 8 * w + 18} y={y + 23} kind="label">{s.steps[k]}</Txt>
          </g>
        );
      })}
      <Txt x={x0} y={240}>{s.out}</Txt>
    </Svg>
  );
}
