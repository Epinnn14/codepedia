import { Arrow, Box, Svg, Txt } from './parts';

const T = {
  en: { title: 'A pipe: the output of each program becomes the input of the next', screen: 'screen', count: 'one number', stderr: 'stderr: errors still go to the screen', lines: 'all lines', some: 'lines with Jakarta' },
  id: { title: 'Pipe: output setiap program menjadi input program berikutnya', screen: 'layar', count: 'satu angka', stderr: 'stderr: error tetap tampil di layar', lines: 'semua baris', some: 'baris berisi Jakarta' },
};

export default function ShellPipe({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  return (
    <Svg w={680} h={190} title={s.title}>
      <Box x={10} y={50} w={140} h={50} label="cat sales.csv" />
      <Box x={200} y={50} w={150} h={50} label="grep Jakarta" />
      <Box x={400} y={50} w={110} h={50} label="wc -l" />
      <Box x={560} y={50} w={110} h={50} label={s.screen} kind="accent" />
      <Arrow x1={152} y1={75} x2={198} y2={75} label="|" />
      <Arrow x1={352} y1={75} x2={398} y2={75} label="|" />
      <Arrow x1={512} y1={75} x2={558} y2={75} />
      <Txt x={175} y={125} anchor="middle">{s.lines}</Txt>
      <Txt x={375} y={125} anchor="middle">{s.some}</Txt>
      <Txt x={535} y={125} anchor="middle">{s.count}</Txt>
      <Txt x={10} y={170}>{s.stderr}</Txt>
    </Svg>
  );
}
