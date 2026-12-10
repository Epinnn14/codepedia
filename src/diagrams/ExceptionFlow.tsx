import { Arrow, Box, PathArrow, Svg, Txt } from './parts';

const T = {
  en: {
    title: 'An exception travels up the call stack until an except catches it',
    calls: 'calls',
    f: ['main()', 'load_settings()', 'read_file("config.json")'],
    sub: ['try … except FileNotFoundError', 'no try here', 'open() raises FileNotFoundError'],
    up1: 'not caught here:',
    up1b: 'the frame ends',
    caught: 'caught: the program continues',
    caughtB: 'after the except block',
    raised: 'raised',
    note: 'If no frame catches it, Python prints the traceback and the program stops.',
  },
  id: {
    title: 'Exception merambat naik di call stack sampai ditangkap except',
    calls: 'memanggil',
    f: ['main()', 'muat_pengaturan()', 'baca_file("config.json")'],
    sub: ['try … except FileNotFoundError', 'tidak ada try di sini', 'open() memunculkan FileNotFoundError'],
    up1: 'tidak ditangkap di sini:',
    up1b: 'frame-nya berakhir',
    caught: 'ditangkap: program berlanjut',
    caughtB: 'setelah blok except',
    raised: 'dimunculkan',
    note: 'Jika tidak ada frame yang menangkapnya, Python mencetak traceback dan program berhenti.',
  },
};

export default function ExceptionFlow({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const y = [24, 112, 200];
  return (
    <Svg w={640} h={296} title={s.title}>
      {s.f.map((f, i) => (
        <Box key={f} x={40} y={y[i]} w={270} h={50} label={f} sub={s.sub[i]} kind={i === 0 ? 'accent' : 'plain'} />
      ))}
      <Arrow x1={70} y1={76} x2={70} y2={109} />
      <Arrow x1={70} y1={164} x2={70} y2={197} />
      <Txt x={80} y={97}>{s.calls}</Txt>
      <Txt x={80} y={185}>{s.calls}</Txt>
      <PathArrow d="M312,225 C360,225 360,137 314,137" dashed />
      <PathArrow d="M312,137 C360,137 360,49 314,49" dashed />
      <Txt x={366} y={226}>{s.raised}</Txt>
      <Txt x={366} y={134}>{s.up1}</Txt>
      <Txt x={366} y={150}>{s.up1b}</Txt>
      <Txt x={366} y={46} kind="label">{s.caught}</Txt>
      <Txt x={366} y={64}>{s.caughtB}</Txt>
      <Txt x={40} y={284}>{s.note}</Txt>
    </Svg>
  );
}
