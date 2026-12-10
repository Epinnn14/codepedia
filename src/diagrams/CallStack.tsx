import { Box, PathArrow, Svg, Txt } from './parts';

const T = {
  en: { title: 'The call stack while factorial(5) runs', top: 'top: the call running now', bottom: 'bottom: where the program started', ret: 'returns', frame1: 'each call gets its own frame', frame2: 'with its own n', base: 'base case: stops the calls' },
  id: { title: 'Call stack saat faktorial(5) berjalan', top: 'atas: panggilan yang sedang berjalan', bottom: 'bawah: tempat program dimulai', ret: 'mengembalikan', frame1: 'setiap panggilan punya frame', frame2: 'dengan n miliknya sendiri', base: 'kasus dasar: menghentikan panggilan' },
};

export default function CallStack({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const fn = l === 'id' ? 'faktorial' : 'factorial';
  const frames = ['<module>', ...[5, 4, 3, 2, 1].map((n) => `${fn}(n=${n})`)];
  const results = [120, 24, 6, 2, 1];
  const y = (i: number) => 262 - i * 40;
  return (
    <Svg w={640} h={326} title={s.title}>
      <Txt x={40} y={y(5) - 12} kind="row">{s.top}</Txt>
      {frames.map((f, i) => (
        <Box key={i} x={40} y={y(i)} w={220} h={36} label={f} kind={i === 5 ? 'accent' : i === 0 ? 'soft' : 'plain'} />
      ))}
      <Txt x={40} y={318} kind="row">{s.bottom}</Txt>
      {results.map((r, k) => {
        const from = y(k + 1) + 18;
        const to = y(k) + 18;
        return (
          <g key={k}>
            <PathArrow d={`M262,${from} C300,${from} 300,${to} 265,${to}`} />
            <Txt x={304} y={(from + to) / 2 + 4}>{`${s.ret} ${r}`}</Txt>
          </g>
        );
      })}
      <Txt x={430} y={y(5) + 23}>{s.base}</Txt>
      <Txt x={430} y={y(3) + 14}>{s.frame1}</Txt>
      <Txt x={430} y={y(3) + 30}>{s.frame2}</Txt>
    </Svg>
  );
}
