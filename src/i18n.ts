import { useSyncExternalStore } from 'react';

/** Interface text in English and Indonesian. Lessons have their own .en.md / .id.md files. */
export type Locale = 'en' | 'id';

export const STRINGS = {
  tagline: { en: 'An encyclopedia of programming languages, with code you run right on the page.', id: 'Ensiklopedia bahasa pemrograman, dengan kode yang bisa langsung dijalankan di halaman.' },
  intro: {
    en: 'Twelve languages, the same twenty topics in each, from your first line of code to concurrency, memory and testing. Every example runs in your browser with the real compiler or interpreter, nothing is sent to a server.',
    id: 'Dua belas bahasa, dua puluh topik yang sama di tiap bahasa, dari baris kode pertama sampai konkurensi, memori, dan testing. Semua contoh berjalan di browser dengan compiler atau interpreter aslinya, tidak ada yang dikirim ke server.',
  },
  languages: { en: 'Languages', id: 'Bahasa' },
  difference: { en: 'Difference', id: 'Perbedaan' },
  reference: { en: 'Reference', id: 'Referensi' },
  project: { en: 'Project', id: 'Proyek' },
  ide: { en: 'IDE', id: 'IDE' },
  search: { en: 'Search', id: 'Cari' },
  searchPlaceholder: { en: 'Search lessons and concepts…', id: 'Cari pelajaran dan konsep…' },
  noResults: { en: 'Nothing found. Try another word, or a language name.', id: 'Tidak ditemukan. Coba kata lain, atau nama bahasa.' },
  theme: { en: 'Theme', id: 'Tema' },
  light: { en: 'Light', id: 'Terang' },
  dark: { en: 'Dark', id: 'Gelap' },
  language: { en: 'Language', id: 'Bahasa' },
  beginner: { en: 'Beginner', id: 'Pemula' },
  intermediate: { en: 'Intermediate', id: 'Menengah' },
  advanced: { en: 'Advanced', id: 'Mahir' },
  minutes: { en: 'min', id: 'mnt' },
  topics: { en: 'topics', id: 'topik' },
  examples: { en: 'examples', id: 'contoh' },
  example: { en: 'Example', id: 'Contoh' },
  comingSoon: { en: 'Lessons coming soon', id: 'Pelajaran segera hadir' },
  comingSoonText: {
    en: 'The lessons for {lang} are being written. You can already write and run {lang} in the IDE.',
    id: 'Pelajaran {lang} sedang ditulis. Kamu sudah bisa menulis dan menjalankan {lang} di IDE.',
  },
  openIde: { en: 'Open the IDE', id: 'Buka IDE' },
  tryInIde: { en: 'Try {lang} in the IDE', id: 'Coba {lang} di IDE' },
  run: { en: 'Run', id: 'Jalankan' },
  stop: { en: 'Stop', id: 'Hentikan' },
  running: { en: 'Running…', id: 'Berjalan…' },
  output: { en: 'Output', id: 'Output' },
  expectedOutput: { en: 'Output', id: 'Output' },
  input: { en: 'Input (stdin)', id: 'Input (stdin)' },
  inputHint: { en: 'Lines your program reads, one per line', id: 'Baris yang dibaca programmu, satu per baris' },
  compileError: { en: 'Compile error', id: 'Error kompilasi' },
  errorsTitle: { en: 'Errors', id: 'Error' },
  finished: { en: 'Finished in {ms}', id: 'Selesai dalam {ms}' },
  failed: { en: 'Stopped with an error after {ms}', id: 'Berhenti karena error setelah {ms}' },
  timeout: { en: 'Stopped: the program ran longer than 30 seconds.', id: 'Dihentikan: program berjalan lebih dari 30 detik.' },
  stoppedByYou: { en: 'Stopped.', id: 'Dihentikan.' },
  noOutput: { en: '(no output)', id: '(tidak ada output)' },
  reset: { en: 'Reset', id: 'Kembalikan' },
  resetCode: { en: 'Back to the original code', id: 'Kembali ke kode awal' },
  openInIde: { en: 'Open in IDE', id: 'Buka di IDE' },
  copy: { en: 'Copy', id: 'Salin' },
  copied: { en: 'Copied', id: 'Tersalin' },
  share: { en: 'Share', id: 'Bagikan' },
  shareCopied: { en: 'Link copied: it opens this code in the IDE.', id: 'Tautan tersalin: membuka kode ini di IDE.' },
  download: { en: 'Download', id: 'Unduh' },
  settings: { en: 'Settings', id: 'Pengaturan' },
  fontSize: { en: 'Font size', id: 'Ukuran huruf' },
  tabSize: { en: 'Tab width', id: 'Lebar tab' },
  wrap: { en: 'Wrap long lines', id: 'Bungkus baris panjang' },
  lineNumbers: { en: 'Line numbers', id: 'Nomor baris' },
  editorTheme: { en: 'Editor colours', id: 'Warna editor' },
  followSite: { en: 'Same as the site', id: 'Sama dengan situs' },
  layout: { en: 'Output panel', id: 'Panel output' },
  layoutSide: { en: 'Beside the code', id: 'Di samping kode' },
  layoutBelow: { en: 'Below the code', id: 'Di bawah kode' },
  runShortcut: { en: 'Ctrl/⌘ + Enter runs the code', id: 'Ctrl/⌘ + Enter menjalankan kode' },
  savedLocally: { en: 'Your code is saved in this browser, one file per language.', id: 'Kodemu tersimpan di browser ini, satu file per bahasa.' },
  newTemplate: { en: 'Start again from the template', id: 'Mulai lagi dari template' },
  onlineOnly: { en: 'needs internet', id: 'perlu internet' },
  firstDownload: { en: '{mb} MB the first time', id: '{mb} MB saat pertama' },
  inBrowser: { en: 'built into your browser', id: 'bawaan browser' },
  runsWith: { en: 'Runs with', id: 'Dijalankan oleh' },
  onThisPage: { en: 'On this page', id: 'Di halaman ini' },
  previous: { en: 'Previous', id: 'Sebelumnya' },
  next: { en: 'Next', id: 'Berikutnya' },
  sameTopic: { en: 'This topic in other languages', id: 'Topik ini di bahasa lain' },
  quiz: { en: 'Check your understanding', id: 'Uji pemahamanmu' },
  correct: { en: 'Right.', id: 'Benar.' },
  notQuite: { en: 'Not quite.', id: 'Belum tepat.' },
  score: { en: '{n} of {total} right', id: '{n} dari {total} benar' },
  tryAgain: { en: 'Try again', id: 'Coba lagi' },
  levelExamTitle: { en: '{level} exam', id: 'Ujian level {level}' },
  levelExamRules: {
    en: '{q} theory questions drawn from the {n} chapters of this level, then {k} coding tasks. You pass with 100%: every question right and every task passing all its tests, and that opens the next level. A retry draws new questions. Every answer, right or wrong, comes with an explanation.',
    id: '{q} soal teori yang diambil acak dari {n} bab di level ini, lalu {k} soal coding. Kamu lulus dengan nilai 100%: semua soal benar dan setiap soal coding lolos semua tesnya, dan itu membuka level berikutnya. Mengulang akan memberi soal baru. Setiap jawaban, benar atau salah, ada pembahasannya.',
  },
  levelExamCard: { en: '{q} theory questions and {k} coding tasks from this level. You pass with 100%.', id: '{q} soal teori dan {k} soal coding dari level ini. Lulus dengan nilai 100%.' },
  levelExamUnlocks: { en: 'Passing it opens {level}.', id: 'Lulus ujian ini membuka level {level}.' },
  levelExamUnlocksNow: { en: 'This was the last chapter of the level: pass the exam to open {level}.', id: 'Ini bab terakhir di level ini: lulus ujiannya untuk membuka level {level}.' },
  takeLevelExam: { en: 'Take the {level} exam', id: 'Kerjakan ujian {level}' },
  levelLocked: { en: '{level} is locked', id: 'Level {level} masih terkunci' },
  levelLockedText: {
    en: 'Pass the {before} exam with 100% to open the {level} chapters. The exam takes ten theory questions and three coding tasks from the {before} chapters.',
    id: 'Lulus ujian {before} dengan nilai 100% untuk membuka bab-bab {level}. Ujiannya berisi sepuluh soal teori dan tiga soal coding dari bab-bab {before}.',
  },
  levelLockedShort: { en: 'Opens after the {before} exam.', id: 'Terbuka setelah lulus ujian {before}.' },
  levelOpened: { en: '{level} is open: start the first chapter', id: 'Level {level} terbuka: mulai bab pertamanya' },
  locked: { en: 'locked', id: 'terkunci' },
  newQuestions: { en: 'Try again with new questions', id: 'Coba lagi dengan soal baru' },
  readChapter: { en: 'Read the chapter', id: 'Baca babnya' },
  backToLang: { en: 'Back to {lang}', id: 'Kembali ke {lang}' },
  retakeExam: { en: 'Open the exam again', id: 'Buka ujiannya lagi' },
  examTheory: { en: 'Part 1: theory', id: 'Bagian 1: teori' },
  examCoding: { en: 'Part 2: coding', id: 'Bagian 2: coding' },
  examCodingText: {
    en: 'Read the input exactly as described and print only what is asked: no prompts or extra text. Your program runs against every test.',
    id: 'Baca input persis seperti yang dijelaskan dan cetak hanya yang diminta: tanpa teks pertanyaan atau teks tambahan. Programmu dijalankan dengan setiap tes.',
  },
  checkAnswers: { en: 'Check answers', id: 'Periksa jawaban' },
  answerAllFirst: { en: '{n} of {total} answered', id: '{n} dari {total} sudah dijawab' },
  taskN: { en: 'Task {n}', id: 'Soal {n}' },
  runTests: { en: 'Run tests', id: 'Jalankan tes' },
  runningTest: { en: 'Running test {n} of {total}…', id: 'Menjalankan tes {n} dari {total}…' },
  testsPass: { en: '{n} of {total} tests pass', id: '{n} dari {total} tes lolos' },
  testN: { en: 'Test {n}', id: 'Tes {n}' },
  expected: { en: 'Expected', id: 'Seharusnya' },
  yourOutput: { en: 'Your output', id: 'Output-mu' },
  errors: { en: 'Errors', id: 'Error' },
  nothing: { en: '(nothing)', id: '(kosong)' },
  explanation: { en: 'Explanation', id: 'Pembahasan' },
  practice: { en: 'Practice', id: 'Latihan' },
  practiceTitle: { en: 'Practice: {title}', id: 'Latihan: {title}' },
  practiceRules: {
    en: 'The questions and coding tasks of this chapter, to practise as often as you like. Each answer is explained right away, the coding tasks have hints, and nothing here is scored. The level exam picks from the same kind of questions.',
    id: 'Soal dan tugas coding dari bab ini, untuk dilatih sesering yang kamu mau. Setiap jawaban langsung dibahas, tugas coding punya petunjuk, dan tidak ada nilai di sini. Ujian level memilih dari jenis soal yang sama.',
  },
  practiceProgress: { en: 'Questions {a} of {b} right · coding {c} of {d} done', id: 'Soal {a} dari {b} benar · coding {c} dari {d} selesai' },
  practised: { en: 'Practised', id: 'Sudah dilatih' },
  practiceCard: { en: '{q} questions and {k} coding tasks from this chapter, with explanations and hints. No score.', id: '{q} soal dan {k} tugas coding dari bab ini, dengan pembahasan dan petunjuk. Tanpa nilai.' },
  startPractice: { en: 'Practise this chapter', id: 'Latih bab ini' },
  questions: { en: 'Questions', id: 'Soal' },
  miniProject: { en: 'Mini project', id: 'Proyek mini' },
  startMini: { en: 'Build the mini project', id: 'Kerjakan proyek mini' },
  miniDone: { en: 'Mini project done', id: 'Proyek mini selesai' },
  miniStatus: { en: 'Not finished yet: run the tests until they all pass.', id: 'Belum selesai: jalankan tes sampai semuanya lulus.' },
  backToChapter: { en: 'Back to the chapter', id: 'Kembali ke bab' },
  warmUp: { en: 'Warm-up', id: 'Pemanasan' },
  warmUpText: { en: '{n} quick questions from earlier chapters, to keep them fresh', id: '{n} soal singkat dari bab sebelumnya, supaya tidak lupa' },
  warmUpAgain: { en: '{n} quick questions, {k} of them answered wrongly before', id: '{n} soal singkat, {k} di antaranya pernah salah dijawab' },
  missedBefore: { en: 'missed before', id: 'pernah salah' },
  predictTitle: { en: 'Predict the output', id: 'Tebak output-nya' },
  predictText: { en: 'Read each program from this chapter and write exactly what it prints, then check. Guessing before running is how reading code becomes understanding it.', id: 'Baca setiap program dari bab ini dan tulis persis apa yang dicetaknya, lalu periksa. Menebak sebelum menjalankan adalah cara membaca kode berubah menjadi memahaminya.' },
  programN: { en: 'Program {n}', id: 'Program {n}' },
  yourPrediction: { en: 'What does it print?', id: 'Apa yang dicetaknya?' },
  checkPrediction: { en: 'Check my answer', id: 'Periksa jawabanku' },
  showOutput: { en: 'Show the output', id: 'Tampilkan output' },
  predictRight: { en: 'Exactly right.', id: 'Tepat sekali.' },
  predictWrong: { en: 'Not quite. This is what it prints; the marked lines differ from yours:', id: 'Belum tepat. Ini yang dicetaknya; baris yang ditandai berbeda dengan jawabanmu:' },
  predictShown: { en: 'This is what it prints:', id: 'Ini yang dicetaknya:' },
  fixBugTitle: { en: 'Fix the bug', id: 'Perbaiki bug' },
  fixBugText: { en: 'This program solves one of the tasks above, but one small change broke it. Run the tests, find the line, and fix it. Finding someone else\'s mistake is a skill of its own.', id: 'Program ini menyelesaikan salah satu tugas di atas, tetapi satu perubahan kecil membuatnya rusak. Jalankan tes, temukan barisnya, lalu perbaiki. Menemukan kesalahan di kode orang lain adalah keterampilan tersendiri.' },
  bugLineHint: { en: '**Where.** The bug is on line {n}. Compare what the line does with what the task asks for.', id: '**Di mana.** Bug-nya ada di baris {n}. Bandingkan apa yang dilakukan baris itu dengan yang diminta soal.' },
  continueTitle: { en: 'Pick up where you left off', id: 'Lanjutkan dari terakhir kali' },
  continueAt: { en: 'Continue: {lang}, {title}', id: 'Lanjutkan: {lang}, {title}' },
  continueStats: { en: '{n} of {total} chapters read · {levels} of 3 level exams · {minis} of 3 mini projects', id: '{n} dari {total} bab dibaca · {levels} dari 3 ujian level · {minis} dari 3 proyek mini' },
  continueDue: { en: '{n} questions to review', id: '{n} soal untuk diulang' },
  certificate: { en: 'Certificate', id: 'Sertifikat' },
  certNotYet: { en: 'The {lang} certificate is not ready yet', id: 'Sertifikat {lang} belum siap' },
  certNotYetText: { en: 'It opens once all three level exams are passed with 100%.', id: 'Sertifikat terbuka setelah ketiga ujian level lulus dengan nilai 100%.' },
  certYourName: { en: 'Your name on the certificate', id: 'Namamu di sertifikat' },
  certPrint: { en: 'Print or save as PDF', id: 'Cetak atau simpan sebagai PDF' },
  certNote: { en: 'Made on this device from your own progress. It shows what you completed; it is not an official qualification.', id: 'Dibuat di perangkat ini dari progresmu sendiri. Sertifikat ini menunjukkan apa yang sudah kamu selesaikan; ini bukan kualifikasi resmi.' },
  certHeading: { en: 'Certificate of completion', id: 'Sertifikat penyelesaian' },
  certNoName: { en: 'Your name', id: 'Namamu' },
  certText: { en: 'completed all {n} chapters of {lang} on codepedia and passed every level exam with 100%:', id: 'menyelesaikan seluruh {n} bab {lang} di codepedia dan lulus semua ujian level dengan nilai 100%:' },
  certFoot: { en: 'Self-study course · not an official qualification', id: 'Kursus belajar mandiri · bukan kualifikasi resmi' },
  certCard: { en: 'All three level exams passed. Your certificate is ready.', id: 'Ketiga ujian level sudah lulus. Sertifikatmu sudah siap.' },
  aiNav: { en: 'AI & ML', id: 'AI & ML' },
  aiCardTitle: { en: 'Next step: AI and machine learning', id: 'Langkah berikutnya: AI dan machine learning' },
  aiCardText: { en: 'Learnt Python? See how AI, machine learning and deep learning fit together, watch a model learn, and continue with the full course on ml-atlas.', id: 'Sudah belajar Python? Lihat bagaimana AI, machine learning, dan deep learning saling terkait, saksikan sebuah model belajar, lalu lanjutkan dengan kursus lengkap di ml-atlas.' },
  errorMeans: { en: 'What this usually means:', id: 'Biasanya artinya:' },
  hints: { en: 'Hints', id: 'Petunjuk' },
  needHint: { en: 'Need a hint?', id: 'Butuh petunjuk?' },
  hintN: { en: 'Hint {n} of {total}', id: 'Petunjuk {n} dari {total}' },
  nextHint: { en: 'Show hint {n} of {total}', id: 'Tampilkan petunjuk {n} dari {total}' },
  showSolution: { en: 'Show a model solution', id: 'Tampilkan contoh jawaban' },
  hideSolution: { en: 'Hide the model solution', id: 'Sembunyikan contoh jawaban' },
  solutionNote: { en: 'One correct way; yours can differ and still pass.', id: 'Salah satu cara yang benar; jawabanmu boleh berbeda dan tetap lulus.' },
  startOver: { en: 'Start over', id: 'Mulai ulang' },
  examPassed: { en: 'Passed with 100%', id: 'Lulus dengan nilai 100%' },
  examNotYet: { en: 'Not passed yet: {score}%', id: 'Belum lulus: {score}%' },
  examScore: { en: 'Theory {a} of {b} · coding {c} of {d}', id: 'Teori {a} dari {b} · coding {c} dari {d}' },
  compileFailed: { en: 'The program did not compile, so no test could run.', id: 'Program gagal dikompilasi, jadi tidak ada tes yang bisa berjalan.' },
  markDone: { en: 'Mark as read', id: 'Tandai sudah dibaca' },
  done: { en: 'Read', id: 'Sudah dibaca' },
  progress: { en: '{n} of {total} read', id: '{n} dari {total} sudah dibaca' },
  startHere: { en: 'Start with {lang}', id: 'Mulai dengan {lang}' },
  shelfTitle: { en: 'The volumes', id: 'Jilid-jilidnya' },
  howTitle: { en: 'How a topic works', id: 'Cara membaca satu topik' },
  how1: { en: 'Read the idea, with a diagram where a picture helps.', id: 'Baca konsepnya, dengan diagram bila gambar membantu.' },
  how2: { en: 'Run every example, change it, run it again. Open it in the IDE to keep playing.', id: 'Jalankan tiap contoh, ubah, jalankan lagi. Buka di IDE untuk bereksperimen lebih jauh.' },
  how3: { en: 'Answer the questions at the end: each answer explains why.', id: 'Jawab soal di akhir: tiap jawaban ada penjelasannya.' },
  how4: { en: 'Pass the level exam to open the next level, see the differences between languages, then build the project.', id: 'Lulus ujian level untuk membuka level berikutnya, lihat perbedaan antarbahasa, lalu bangun proyeknya.' },
  indexTitle: { en: 'The twenty topics', id: 'Dua puluh topik' },
  indexText: { en: 'Every language covers the same topics in the same order, so you can switch languages at any point.', id: 'Setiap bahasa membahas topik yang sama dengan urutan yang sama, jadi kamu bisa pindah bahasa kapan saja.' },
  compareTitle: { en: 'Difference: one idea, every language', id: 'Perbedaan: satu konsep, semua bahasa' },
  compareText: {
    en: 'Pick a concept to see what really differs between the languages, a fun fact, a one-line summary per language and a complete example in each.',
    id: 'Pilih konsep untuk melihat apa yang benar-benar berbeda antarbahasa, satu fakta menarik, ringkasan satu baris per bahasa, dan contoh lengkap di setiap bahasa.',
  },
  keyDifferences: { en: 'What differs', id: 'Apa yang berbeda' },
  funFact: { en: 'Fun fact', id: 'Fakta menarik' },
  atAGlance: { en: 'At a glance: {what}', id: 'Sekilas: {what}' },
  fullExamples: { en: 'A complete example in each language', id: 'Contoh lengkap di setiap bahasa' },
  referenceTitle: { en: 'Side-by-side reference', id: 'Referensi berdampingan' },
  referenceOf: { en: '{lang} reference', id: 'Referensi {lang}' },
  referenceOneText: { en: 'The syntax of every topic in one language, one short program per concept. Pick another language below.', id: 'Sintaks semua topik dalam satu bahasa, satu program pendek per konsep. Pilih bahasa lain di bawah.' },
  referenceManyText: { en: 'Up to three languages next to each other. The language is named above every column and every snippet.', id: 'Sampai tiga bahasa berdampingan. Nama bahasanya tertulis di atas setiap kolom dan setiap potongan kode.' },
  referenceMode: { en: 'How to show the reference', id: 'Cara menampilkan referensi' },
  referenceOne: { en: 'One language', id: 'Satu bahasa' },
  referenceMany: { en: 'Side by side', id: 'Berdampingan' },
  notWrittenYet: { en: 'not written yet', id: 'belum ditulis' },
  projectTitle: { en: 'The project: Task Notes', id: 'Proyek: Catatan Tugas' },
  projectText: {
    en: 'A small command-line app that uses everything from the twenty topics: it adds, lists, finds, completes and removes tasks, shows statistics and exports them as JSON. The same app, written in each language.',
    id: 'Aplikasi baris perintah kecil yang memakai semua materi dari dua puluh topik: menambah, menampilkan, mencari, menyelesaikan, dan menghapus tugas, menampilkan statistik, dan mengekspornya sebagai JSON. Aplikasi yang sama, ditulis di setiap bahasa.',
  },
  fullProgram: { en: 'The whole program', id: 'Program lengkapnya' },
  ideTitle: { en: 'IDE', id: 'IDE' },
  tryIt: { en: 'Try it: change the text and press Run', id: 'Coba: ubah teksnya lalu tekan Jalankan' },
  notFound: { en: 'This page does not exist.', id: 'Halaman ini tidak ada.' },
  home: { en: 'Home', id: 'Beranda' },
  skip: { en: 'Skip to content', id: 'Lompat ke isi' },
  offlineNote: {
    en: 'Each compiler downloads once, the first time you run that language, then codepedia works offline.',
    id: 'Setiap compiler diunduh sekali, saat pertama kamu menjalankan bahasa itu, lalu codepedia bisa dipakai offline.',
  },
  reportProblem: { en: 'Report a problem with this page', id: 'Laporkan masalah di halaman ini' },
  yourProgress: { en: 'Your progress', id: 'Progresmu' },
  saveProgress: { en: 'save to a file', id: 'simpan ke file' },
  loadProgress: { en: 'load from a file', id: 'muat dari file' },
  progressLoaded: { en: 'Loaded {n} saved values. Reloading…', id: '{n} data tersimpan dimuat. Memuat ulang…' },
  progressBadFile: { en: 'That file could not be loaded: {why}.', id: 'File itu tidak bisa dimuat: {why}.' },
  footer: { en: 'codepedia · MIT licence · lessons written for this project', id: 'codepedia · lisensi MIT · pelajaran ditulis untuk proyek ini' },
  levelOf: { en: 'Level', id: 'Tingkat' },
  allLanguages: { en: 'All languages', id: 'Semua bahasa' },
  lessons: { en: 'lessons', id: 'pelajaran' },
  noLessonInLang: { en: 'No lesson in {lang} yet', id: 'Belum ada pelajaran {lang}' },
  showExpected: { en: 'This is what it prints. Press Run to run it yourself.', id: 'Ini hasil cetaknya. Tekan Jalankan untuk mencoba sendiri.' },
  editHint: { en: 'You can edit the code.', id: 'Kode ini bisa kamu ubah.' },
} as const;

export type Key = keyof typeof STRINGS;

let locale: Locale = initial();
const listeners = new Set<() => void>();

function initial(): Locale {
  try {
    const saved = localStorage.getItem('codepedia:locale');
    if (saved === 'en' || saved === 'id') return saved;
  } catch {
    /* private mode */
  }
  return typeof navigator !== 'undefined' && /^id\b|^in\b/i.test(navigator.language) ? 'id' : 'en';
}

export function setLocale(l: Locale) {
  locale = l;
  try {
    localStorage.setItem('codepedia:locale', l);
  } catch {
    /* fine */
  }
  document.documentElement.lang = l;
  listeners.forEach((f) => f());
}

export const getLocale = () => locale;

export function useLocale(): Locale {
  return useSyncExternalStore(
    (f) => (listeners.add(f), () => listeners.delete(f)),
    () => locale,
    () => locale,
  );
}

export function t(key: Key, vars: Record<string, string | number> = {}, l: Locale = locale): string {
  let s: string = STRINGS[key][l];
  for (const [k, v] of Object.entries(vars)) s = s.replaceAll(`{${k}}`, String(v));
  return s;
}

/** "1.2 s" / "340 ms" */
export const duration = (ms: number) => (ms >= 1000 ? `${(ms / 1000).toFixed(1)} s` : `${ms} ms`);
