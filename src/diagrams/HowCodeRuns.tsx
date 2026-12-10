import { Arrow, Box, Svg } from './parts';

const T = {
  en: {
    title: 'Three ways source code becomes a running program',
    src: 'source code',
    interp: 'interpreter',
    interpSub: 'reads and runs it',
    compiler: 'compiler',
    machine: 'machine code',
    cpu: 'processor',
    bytecode: 'bytecode',
    vm: 'virtual machine',
    out: 'output',
    r1: 'Interpreted: Python, Ruby, PHP, JavaScript',
    r2: 'Compiled ahead of time: C, C++, Rust, Go',
    r3: 'Bytecode + VM: Java, Kotlin, C#',
  },
  id: {
    title: 'Tiga cara kode sumber menjadi program yang berjalan',
    src: 'kode sumber',
    interp: 'interpreter',
    interpSub: 'membaca lalu menjalankan',
    compiler: 'compiler',
    machine: 'kode mesin',
    cpu: 'prosesor',
    bytecode: 'bytecode',
    vm: 'mesin virtual',
    out: 'output',
    r1: 'Diinterpretasi: Python, Ruby, PHP, JavaScript',
    r2: 'Dikompilasi lebih dulu: C, C++, Rust, Go',
    r3: 'Bytecode + VM: Java, Kotlin, C#',
  },
};

export default function HowCodeRuns({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const row = (y: number, label: string, steps: { label: string; sub?: string; kind?: 'plain' | 'accent' | 'soft' }[]) => {
    const w = 118;
    const gap = 34;
    return (
      <g>
        <text x={10} y={y - 10} className="d-row">
          {label}
        </text>
        {steps.map((st, i) => (
          <g key={i}>
            <Box x={10 + i * (w + gap)} y={y} w={w} label={st.label} sub={st.sub} kind={st.kind} />
            {i < steps.length - 1 && <Arrow x1={10 + i * (w + gap) + w + 2} y1={y + 22} x2={10 + (i + 1) * (w + gap) - 3} y2={y + 22} />}
          </g>
        ))}
      </g>
    );
  };
  return (
    <Svg w={620} h={290} title={s.title}>
      {row(32, s.r1, [{ label: s.src, kind: 'soft' }, { label: s.interp, kind: 'accent' }, { label: s.out }])}
      {row(126, s.r2, [{ label: s.src, kind: 'soft' }, { label: s.compiler, kind: 'accent' }, { label: s.machine }, { label: s.cpu }])}
      {row(220, s.r3, [{ label: s.src, kind: 'soft' }, { label: s.compiler, kind: 'accent' }, { label: s.bytecode }, { label: s.vm }])}
    </Svg>
  );
}
