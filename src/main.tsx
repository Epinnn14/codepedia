import '@fontsource/ibm-plex-sans/400.css';
import '@fontsource/ibm-plex-sans/500.css';
import '@fontsource/ibm-plex-sans/600.css';
import '@fontsource/ibm-plex-serif/400.css';
import '@fontsource/ibm-plex-serif/600.css';
import '@fontsource/ibm-plex-serif/400-italic.css';
import '@fontsource/ibm-plex-mono/400.css';
import '@fontsource/ibm-plex-mono/500.css';
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';
import { keepScrollablesFocusable } from './lib/scroll-focus';
import './styles.css';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);

keepScrollablesFocusable();

// ?harness: scripts/check-examples.mjs runs lesson examples through the site's own runtimes
if (new URLSearchParams(location.search).has('harness')) {
  void import('./runtimes').then(({ runtime }) => {
    (window as unknown as Record<string, unknown>).__codepediaRun = (lang: Parameters<typeof runtime>[0], code: string, stdin: string, opts?: { echoInput?: boolean }) =>
      runtime(lang).run(code, stdin, () => {}, opts);
  });
}
