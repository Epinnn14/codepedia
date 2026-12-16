import { Arrow, Box, Svg, Txt } from './parts';

const V = {
  en: { title: 'Two sets drawn as circles: Citra and Dewi are in both, so they sit in the overlap', a: 'python_club', b: 'data_club', both: 'A & B', onlyA: 'A - B', onlyB: 'B - A' },
  id: { title: 'Dua himpunan digambar sebagai lingkaran: Citra dan Dewi ada di keduanya, jadi berada di irisan', a: 'python_club', b: 'data_club', both: 'A & B', onlyA: 'A - B', onlyB: 'B - A' },
};

export function SetVenn({ l }: { l: 'en' | 'id' }) {
  const s = V[l];
  return (
    <Svg w={520} h={240} title={s.title}>
      <circle cx={200} cy={125} r={95} className="d-venn d-venn-a" />
      <circle cx={320} cy={125} r={95} className="d-venn d-venn-b" />
      <Txt x={150} y={22} kind="label" anchor="middle">{`A = ${s.a}`}</Txt>
      <Txt x={370} y={22} kind="label" anchor="middle">{`B = ${s.b}`}</Txt>
      <Txt x={150} y={115} kind="mono" anchor="middle">Ana</Txt>
      <Txt x={150} y={140} kind="mono" anchor="middle">Budi</Txt>
      <Txt x={260} y={115} kind="mono" anchor="middle">Citra</Txt>
      <Txt x={260} y={140} kind="mono" anchor="middle">Dewi</Txt>
      <Txt x={370} y={128} kind="mono" anchor="middle">Eko</Txt>
      <Txt x={150} y={190} anchor="middle">{s.onlyA}</Txt>
      <Txt x={260} y={190} anchor="middle">{s.both}</Txt>
      <Txt x={370} y={190} anchor="middle">{s.onlyB}</Txt>
    </Svg>
  );
}

const H = {
  en: { title: 'Storing a password: a random salt is mixed in and the hash is repeated many times; only the salt and the result are stored', pw: 'password', salt: 'random salt', slow: 'slow hash', rounds: 'many thousands of rounds', db: 'database row', row: 'salt + result', never: 'the password itself is never stored' },
  id: { title: 'Menyimpan kata sandi: salt acak dicampur dan hash diulang ribuan kali; hanya salt dan hasilnya yang disimpan', pw: 'kata sandi', salt: 'salt acak', slow: 'hash lambat', rounds: 'ribuan putaran', db: 'baris database', row: 'salt + hasil', never: 'kata sandinya sendiri tidak pernah disimpan' },
};

export function HashSalt({ l }: { l: 'en' | 'id' }) {
  const s = H[l];
  return (
    <Svg w={680} h={200} title={s.title}>
      <Box x={10} y={30} w={140} h={44} label={s.pw} sub='"sunflower"' />
      <Box x={10} y={110} w={140} h={44} label={s.salt} sub="b3f1…" kind="soft" />
      <Box x={240} y={68} w={160} h={50} label={s.slow} sub={s.rounds} kind="accent" />
      <Box x={500} y={68} w={170} h={50} label={s.db} sub={s.row} />
      <Arrow x1={152} y1={52} x2={238} y2={84} />
      <Arrow x1={152} y1={132} x2={238} y2={102} />
      <Arrow x1={402} y1={93} x2={498} y2={93} />
      <Txt x={10} y={188}>{s.never}</Txt>
    </Svg>
  );
}
