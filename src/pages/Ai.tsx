import { useEffect, useState } from 'react';
import { useLocale } from '../i18n';

export const ML_ATLAS = 'https://epinnn14.github.io/ml-atlas/';

type L = { en: string; id: string };
const TEXT = {
  title: { en: 'AI, machine learning and deep learning', id: 'AI, machine learning, dan deep learning' },
  lede: {
    en: 'These words are used as if they meant the same thing. They do not: each one sits inside the one before it. This page shows how they fit together, lets you watch a model learn, and points you to the full course.',
    id: 'Kata-kata ini sering dipakai seolah artinya sama. Padahal tidak: masing-masing berada di dalam yang sebelumnya. Halaman ini menunjukkan bagaimana semuanya saling terkait, memperlihatkan sebuah model belajar, dan mengarahkanmu ke kursus lengkapnya.',
  },
  mapTitle: { en: 'How the words fit together', id: 'Bagaimana istilah-istilah ini saling terkait' },
  ai: { en: 'Artificial intelligence', id: 'Kecerdasan buatan (AI)' },
  aiText: { en: 'Any program that does something we would call intelligent: playing chess, planning a route, answering a question. Many early AI programs were hand-written rules.', id: 'Program apa pun yang melakukan sesuatu yang kita sebut cerdas: bermain catur, merencanakan rute, menjawab pertanyaan. Banyak program AI awal berupa aturan yang ditulis tangan.' },
  ml: { en: 'Machine learning', id: 'Machine learning' },
  mlText: { en: 'AI that learns its rules from examples instead of being told them. You give it data and a way to measure mistakes; it adjusts itself until the mistakes are small.', id: 'AI yang mempelajari aturannya dari contoh, bukan diberi tahu. Kamu memberi data dan cara mengukur kesalahan; model menyesuaikan dirinya sampai kesalahannya kecil.' },
  dl: { en: 'Deep learning', id: 'Deep learning' },
  dlText: { en: 'Machine learning with neural networks of many layers. Each layer turns its input into something a little more useful, which is how it handles pictures, sound and text.', id: 'Machine learning dengan neural network berlapis-lapis. Setiap lapisan mengubah inputnya menjadi sesuatu yang sedikit lebih berguna, dan itulah cara ia menangani gambar, suara, dan teks.' },
  gen: { en: 'Generative models and LLMs', id: 'Model generatif dan LLM' },
  genText: { en: 'Deep networks trained to produce new text, images or sound. Large language models (LLMs) predict the next piece of text, one piece at a time, after reading a huge amount of it.', id: 'Jaringan dalam yang dilatih untuk menghasilkan teks, gambar, atau suara baru. Large language model (LLM) menebak potongan teks berikutnya, satu per satu, setelah membaca teks dalam jumlah sangat besar.' },
  diagramDesc: { en: 'Four nested circles. Artificial intelligence contains machine learning, which contains deep learning, which contains generative models and LLMs.', id: 'Empat lingkaran bersarang. Kecerdasan buatan berisi machine learning, yang berisi deep learning, yang berisi model generatif dan LLM.' },
  learnTitle: { en: 'Watch a model learn', id: 'Lihat sebuah model belajar' },
  learnText: {
    en: 'The dots are examples: hours studied and the score that followed. The line is the model, a guess of the form score = a × hours + b. Its error is the average squared distance from the dots to the line. Each learning step moves a and b a little in the direction that makes the error smaller. That direction is the gradient, and repeating the step is gradient descent, the idea behind almost every model in the course.',
    id: 'Titik-titik adalah contoh: jam belajar dan nilai yang didapat. Garis adalah modelnya, tebakan berbentuk nilai = a × jam + b. Error-nya adalah rata-rata kuadrat jarak titik ke garis. Setiap langkah belajar menggeser a dan b sedikit ke arah yang membuat error lebih kecil. Arah itu disebut gradien, dan mengulang langkahnya disebut gradient descent, ide di balik hampir semua model di kursus ini.',
  },
  step: { en: 'One learning step', id: 'Satu langkah belajar' },
  steps: { en: '20 steps', id: '20 langkah' },
  reset: { en: 'Start again', id: 'Mulai lagi' },
  rate: { en: 'Learning rate', id: 'Learning rate' },
  rateNote: { en: 'Too small and it crawls; too big and it overshoots and the error grows. Try both.', id: 'Terlalu kecil membuatnya lambat; terlalu besar membuatnya kebablasan dan error-nya membesar. Coba keduanya.' },
  stepN: { en: 'step', id: 'langkah' },
  error: { en: 'error', id: 'error' },
  hours: { en: 'hours studied', id: 'jam belajar' },
  score: { en: 'score', id: 'nilai' },
  needTitle: { en: 'What to learn first', id: 'Apa yang perlu dipelajari dulu' },
  need: [
    { en: '**Python** up to the Intermediate level: lists, dictionaries, functions, classes and errors. Almost every machine learning library is used from Python.', id: '**Python** sampai level Menengah: list, dictionary, fungsi, class, dan error. Hampir semua library machine learning dipakai dari Python.' },
    { en: '**School maths**: graphs of lines, powers and averages. The course teaches the rest (vectors, gradients, probability) from the start, with code.', id: '**Matematika sekolah**: grafik garis, pangkat, dan rata-rata. Sisanya (vektor, gradien, peluang) diajarkan dari awal di kursus, lengkap dengan kode.' },
  ],
  startPython: { en: 'Start with Python', id: 'Mulai dengan Python' },
  atlasTitle: { en: 'The full course: ml-atlas', id: 'Kursus lengkapnya: ml-atlas' },
  atlasText: {
    en: 'ml-atlas is a separate site made in the same way as codepedia: short lessons with diagrams and visuals you can play with, quizzes with explanations, and Python exercises that run and are tested in your browser. It is written in English and Indonesian.',
    id: 'ml-atlas adalah situs terpisah yang dibuat dengan cara yang sama seperti codepedia: pelajaran singkat dengan diagram dan visual yang bisa dicoba, kuis dengan pembahasan, dan latihan Python yang dijalankan dan dites di browser. Tersedia dalam bahasa Inggris dan Indonesia.',
  },
  open: { en: 'Open ml-atlas', id: 'Buka ml-atlas' },
  lessons: { en: 'lessons', id: 'pelajaran' },
  blewUp: { en: 'The error is growing with every step: the learning rate is too big, so each step jumps past the best line. Lower it and start again.', id: 'Error-nya membesar di setiap langkah: learning rate terlalu besar, jadi setiap langkah melompati garis terbaik. Turunkan lalu mulai lagi.' },
} satisfies Record<string, L | L[]>;

const LEVELS: { level: L; tracks: { title: L; n: number; blurb: L }[] }[] = [
  {
    level: { en: 'Beginner', id: 'Pemula' },
    tracks: [{ title: { en: 'Foundations', id: 'Dasar' }, n: 9, blurb: { en: 'NumPy, vectors, gradients, probability and how learning from data works.', id: 'NumPy, vektor, gradien, peluang, dan cara belajar dari data.' } }],
  },
  {
    level: { en: 'Intermediate', id: 'Menengah' },
    tracks: [
      { title: { en: 'Supervised learning', id: 'Supervised learning' }, n: 13, blurb: { en: 'Predicting a label: linear and logistic models, trees, ensembles, SVMs, honest evaluation.', id: 'Menebak label: model linear dan logistik, pohon keputusan, ensemble, SVM, evaluasi yang jujur.' } },
      { title: { en: 'Unsupervised learning', id: 'Unsupervised learning' }, n: 6, blurb: { en: 'Finding structure without labels: clustering, mixtures, PCA, anomalies.', id: 'Menemukan pola tanpa label: clustering, mixture, PCA, anomali.' } },
    ],
  },
  {
    level: { en: 'Advanced', id: 'Mahir' },
    tracks: [
      { title: { en: 'Deep learning', id: 'Deep learning' }, n: 14, blurb: { en: 'From one neuron to CNNs, RNNs, attention, Transformers, VAEs, GANs and diffusion.', id: 'Dari satu neuron sampai CNN, RNN, attention, Transformer, VAE, GAN, dan diffusion.' } },
      { title: { en: 'Advanced topics', id: 'Topik lanjutan' }, n: 14, blurb: { en: 'Bayesian methods, time series, recommenders, reinforcement learning, graphs, LLMs, ML in production.', id: 'Metode Bayes, deret waktu, sistem rekomendasi, reinforcement learning, graf, LLM, ML di produksi.' } },
    ],
  },
];

const md = (s: string) => s.split(/(\*\*[^*]+\*\*)/).map((part, i) => (part.startsWith('**') ? <strong key={i}>{part.slice(2, -2)}</strong> : part));

export default function Ai() {
  const locale = useLocale();
  const x = (k: keyof typeof TEXT) => (TEXT[k] as L)[locale];
  useEffect(() => {
    document.title = `${x('title')} · codepedia`;
  });
  return (
    <div className="ai-page">
      <header className="vol-head">
        <p className="eyebrow-line">AI · ML · DL</p>
        <h1>{x('title')}</h1>
        <p className="lesson-sum">{x('lede')}</p>
      </header>

      <section aria-labelledby="ai-map-h">
        <h2 id="ai-map-h">{x('mapTitle')}</h2>
        <div className="ai-map">
          <Nested locale={locale} />
          <dl className="ai-terms">
            {(['ai', 'ml', 'dl', 'gen'] as const).map((k, i) => (
              <div key={k} className={`ai-term ring-${i}`}>
                <dt>{x(k)}</dt>
                <dd>{x(`${k}Text` as keyof typeof TEXT)}</dd>
              </div>
            ))}
          </dl>
        </div>
      </section>

      <section aria-labelledby="ai-learn-h">
        <h2 id="ai-learn-h">{x('learnTitle')}</h2>
        <p>{x('learnText')}</p>
        <LineFit t={x} />
      </section>

      <section aria-labelledby="ai-need-h">
        <h2 id="ai-need-h">{x('needTitle')}</h2>
        <ul>
          {TEXT.need.map((n, i) => (
            <li key={i}>{md(n[locale])}</li>
          ))}
        </ul>
        <p>
          <a className="btn ghost" href="#/python">
            {x('startPython')}
          </a>
        </p>
      </section>

      <section aria-labelledby="ai-atlas-h" className="ai-atlas">
        <h2 id="ai-atlas-h">{x('atlasTitle')}</h2>
        <p>{x('atlasText')}</p>
        <div className="levels">
          {LEVELS.map((lv) => (
            <div key={lv.level.en} className="level-col">
              <h3>{lv.level[locale]}</h3>
              <ul className="ai-tracks">
                {lv.tracks.map((tr) => (
                  <li key={tr.title.en}>
                    <strong>{tr.title[locale]}</strong> <span className="muted small">· {tr.n} {x('lessons')}</span>
                    <span className="tl-sum">{tr.blurb[locale]}</span>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
        <p>
          <a className="btn" href={ML_ATLAS} target="_blank" rel="noopener">
            {x('open')} ↗
          </a>
        </p>
      </section>
    </div>
  );
}

function Nested({ locale }: { locale: 'en' | 'id' }) {
  const labels = (['ai', 'ml', 'dl', 'gen'] as const).map((k) => (TEXT[k] as L)[locale]);
  const rings = [
    { r: 150, cy: 160 },
    { r: 112, cy: 198 },
    { r: 76, cy: 234 },
    { r: 42, cy: 268 },
  ];
  return (
    <svg className="ai-nested" viewBox="0 0 320 320" role="img" aria-labelledby="ai-nested-t ai-nested-d">
      <title id="ai-nested-t">{TEXT.mapTitle[locale]}</title>
      <desc id="ai-nested-d">{TEXT.diagramDesc[locale]}</desc>
      {rings.map((c, i) => (
        <circle key={i} className={`ring ring-${i}`} cx="160" cy={c.cy} r={c.r} />
      ))}
      {rings.map((c, i) => (
        <text key={i} x="160" y={i === 3 ? c.cy + 4 : c.cy - c.r + (i === 0 ? 30 : 22)} textAnchor="middle" className={`ring-label ring-${i}`}>
          {i === 3 ? 'LLM' : labels[i].replace(/ \(.*\)/, '')}
        </text>
      ))}
    </svg>
  );
}

// hours studied and score, a small made-up class
const DATA: [number, number][] = [
  [1, 52], [2, 55], [2.5, 61], [3, 58], [4, 66], [4.5, 70], [5, 69], [6, 77], [7, 80], [8, 88],
];
const loss = (a: number, b: number) => DATA.reduce((s, [h, y]) => s + (a * h + b - y) ** 2, 0) / DATA.length;
const RATES = [0.002, 0.01, 0.03, 0.045];

function LineFit({ t }: { t: (k: keyof typeof TEXT) => string }) {
  const [state, setState] = useState({ a: 0, b: 40, n: 0 });
  const [rate, setRate] = useState(1);
  const step = (k: number) =>
    setState((s) => {
      let { a, b } = s;
      for (let i = 0; i < k; i++) {
        // the gradient of the mean squared error with respect to a and b
        const ga = DATA.reduce((sum, [h, y]) => sum + 2 * (a * h + b - y) * h, 0) / DATA.length;
        const gb = DATA.reduce((sum, [h, y]) => sum + 2 * (a * h + b - y), 0) / DATA.length;
        a -= RATES[rate] * ga;
        b -= RATES[rate] * 10 * gb; // b is on a larger scale, so it gets a bigger step
        if (Math.abs(a) > 1e6) break; // it has blown up; the readout says so
      }
      return { a, b, n: s.n + k };
    });
  const W = 420;
  const H = 260;
  const px = (h: number) => 40 + (h / 9) * (W - 60);
  const py = (y: number) => H - 30 - ((y - 30) / 70) * (H - 50);
  const clampY = (y: number) => Math.max(20, Math.min(110, y));
  const e = loss(state.a, state.b);
  const fmt = (v: number) => (Math.abs(v) < 1e5 ? v.toFixed(1) : v.toExponential(1));
  return (
    <div className="linefit">
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={`score = ${fmt(state.a)} × hours + ${fmt(state.b)}; ${t('error')} ${fmt(e)}`}>
        <line className="axis" x1="40" y1={H - 30} x2={W - 10} y2={H - 30} />
        <line className="axis" x1="40" y1="10" x2="40" y2={H - 30} />
        <text className="axis-label" x={W - 10} y={H - 8} textAnchor="end">
          {t('hours')}
        </text>
        <text className="axis-label" x="44" y="18">
          {t('score')}
        </text>
        {DATA.map(([h, y], i) => (
          <g key={i}>
            <line className="residual" x1={px(h)} y1={py(y)} x2={px(h)} y2={py(clampY(state.a * h + state.b))} />
            <circle className="dot" cx={px(h)} cy={py(y)} r="5" />
          </g>
        ))}
        <line className="fit" x1={px(0)} y1={py(clampY(state.b))} x2={px(9)} y2={py(clampY(state.a * 9 + state.b))} />
      </svg>
      <p className="linefit-readout" aria-live="polite">
        <code>
          score = {fmt(state.a)} × hours + {fmt(state.b)}
        </code>{' '}
        · {t('stepN')} {state.n} · {t('error')} <strong>{fmt(e)}</strong>
      </p>
      {e > 5000 && state.n > 0 && <p className="linefit-warn">{t('blewUp')}</p>}
      <p className="exam-actions">
        <button type="button" className="btn" onClick={() => step(1)}>
          {t('step')}
        </button>
        <button type="button" className="btn ghost" onClick={() => step(20)}>
          {t('steps')}
        </button>
        <button type="button" className="btn ghost" onClick={() => setState({ a: 0, b: 40, n: 0 })}>
          {t('reset')}
        </button>
      </p>
      <label className="linefit-rate">
        {t('rate')}: <strong>{RATES[rate]}</strong>
        <input type="range" min={0} max={RATES.length - 1} step={1} value={rate} onChange={(ev) => setRate(Number(ev.target.value))} />
      </label>
      <p className="muted small">{t('rateNote')}</p>
    </div>
  );
}
