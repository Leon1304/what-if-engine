// Eigener Faden für das Startbild (intro.js)
import { run } from './intro.js';
let to = null; onmessage = e => { const m = e.data; if (m.cv) to = run(m.cv, m.o, q => postMessage(q)); else to?.(m); };
