// Startet das Startbild, noch bevor das Spiel geladen ist, und nimmt dessen Meldungen entgegen. main.js ruft load(0…1), ready() und stop().
//   Erster Besuch ganz (rund 10 s), danach kurz (rund 4 s); ?intro=1 zeigt es immer ganz, ?intro=0 nie. Bei „Bewegung reduzieren“ nur eine Überblendung.
const $ = s => document.querySelector(s), L = $('#load'), Q = new URLSearchParams(location.search), seen = () => { try { return localStorage.getItem('bannermark.intro'); } catch { return 1; } }, low = matchMedia('(pointer:coarse)').matches, calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const de = (() => { try { return (Q.get('lang') || localStorage.getItem('bannermark.lang') || navigator.language || 'de').startsWith('de'); } catch { return false; } })();
export const intro = { on: false, dive: 0, isReady: false, end: null, snd: null, load() {}, quiet: async () => 0, warm() {}, ready() { this.isReady = true; }, stop() { fin(); } };
const full = Q.get('intro') === '1', off = Q.get('intro') === '0' || window.__ohneIntro || calm; let w = null, cv = null, send = () => {}, done; intro.end = new Promise(r => { done = r; }); let go; intro.start = new Promise(r => { go = r; });
// Alles weg, das Spiel ist zu sehen
function fin() { if (!intro.on && !cv) { go(0); done(); return; } intro.on = false; removeEventListener('resize', size); removeEventListener('pointerdown', skip, true); removeEventListener('keydown', skip, true); send({ k: 'drop' }); const q = w; w = null; if (q) setTimeout(() => q.terminate(), 300); cv?.remove(); cv = null; L.classList.remove('intro', 'live', 'dive', 'ok'); go(0); done(); }
const size = () => send({ k: 'size', w: innerWidth, h: innerHeight, dpr: devicePixelRatio }), skip = e => { if (e.type === 'keydown' && (e.key === 'Tab' || e.metaKey || e.ctrlKey || e.altKey)) return; if (intro.mute?.() && !tapped) { tapped = 1; setTimeout(hint, 60); return; } if (intro.isReady) send({ k: 'skip' }); else L.classList.add('ok'); };
function hear(m) {
  if (!intro.on) return; if (m.k === 'hold') held(); else if (m.k === 'first') { live = 1; intro.first = performance.now(); intro.snd?.('first'); hint(); L.classList.add('live'); clearTimeout(dog); } else if (m.k === 'snd') intro.snd?.(m.s); else if (m.k === 'g') L.style.setProperty('--g', m.v);
  else if (m.k === 'dive') { intro.dive = m.at; L.classList.add('dive'); try { localStorage.setItem('bannermark.intro', '1'); } catch { /* dann jedes Mal ganz */ } go(m.at); } else if (m.k === 'end') fin(); else if (m.k === 'fail') { console.warn('Startbild', m.m); fin(); }
}
let tapped = 0; const hint = () => { $('#skip').textContent = intro.mute?.() && !tapped ? (de ? 'Klick für Musik' : 'Click for music') : de ? 'Klick zum Überspringen' : 'Click to skip'; if (intro.mute?.() && !tapped) L.classList.add('ok'); };
let dog = 0, live = 0, held; const hold = new Promise(r => { held = r; });
if (!off) {
  try {
    cv = document.createElement('canvas'); cv.id = 'war'; L.prepend(cv); L.classList.add('intro'); const o = { w: innerWidth, h: innerHeight, dpr: devicePixelRatio, low, stil: Q.get('stil') !== '0', short: !full && (!!seen() || !!Q.get('join')) }; $('#skip').textContent = de ? 'Klick zum Überspringen' : 'Click to skip'; intro.on = true; intro.short = o.short;
    const main = async c => { const { run } = await import('./intro.js'); send = run(c, o, hear); };
    if (cv.transferControlToOffscreen && window.Worker) { w = new Worker(new URL('./intro-worker.js', import.meta.url), { type: 'module' }); w.onmessage = e => hear(e.data); w.onerror = e => hear({ k: 'fail', m: e.message || 'Worker' }); const c = cv.transferControlToOffscreen(); w.postMessage({ cv: c, o }, [c]); send = m => w?.postMessage(m); } else main(cv).catch(e => hear({ k: 'fail', m: String(e) }));
    // Ist das Spiel fertig und das Startbild hängt noch, geht es ohne weiter
    // quiet(): wann das Spiel seine Programme übersetzen darf, ohne dass die Fahrt stockt: sofort, solange noch alles dunkel ist (→ 1), sonst erst beim Halt vor dem Siegel (→ 0). warm(): fertig übersetzt
    intro.quiet = async () => { if (!live) { send({ k: 'warming' }); return 1; } await Promise.race([hold, intro.end, new Promise(r => setTimeout(r, 9000))]); return 0; }; intro.warm = () => { performance.mark('warm'); send({ k: 'warm' }); }; intro.hint = hint;
    intro.load = v => send({ k: 'load', v }); intro.ready = () => { intro.isReady = true; L.classList.add('ok'); send({ k: 'ready' }); if (!L.classList.contains('live')) dog = setTimeout(fin, 5000); setTimeout(() => { if (!intro.dive) fin(); }, 20000); }; addEventListener('resize', size); addEventListener('pointerdown', skip, true); addEventListener('keydown', skip, true);
  } catch (e) { console.warn('Startbild', e); fin(); }
} else { go(0); done(); }
