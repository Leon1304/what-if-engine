// Klang-Regie (Leon 04.12.2026 „Musik und Soundeffekte verbessern“): liest den Spielzustand und stellt audio.js/music.js ein.
//   Musik-Stimmung: Titel/Pause → menu (Pause gedämpft) · Einbruch/Razzia → tension · abends/nachts → night · sonst day
//   Hörer: Kamera-Position + Blickrichtung (Raumklang für play(name, { pos }))
//   Raum: Strahl nach oben trifft ein Dach → drinnen (Hallanteil nach Abstand zu den Wänden), sonst Hof (trocken + Echo, Wind, Vögel/Grillen)
//   Radio in Hörweite → Hintergrundmusik weicht (radio.js setzt heard 0..1) · Kiste getragen → schwere Schritte
// Modul (app.use): init · frame(dt) (läuft auch im Menü). Schnittstelle (Tests): app.audioDir.state() → { music, room, size, night }
import * as THREE from 'three';

const STATIC = ((0xffff) << 16) | 1;   // physics.js G.STATIC
const UP = new THREE.Vector3(0, 1, 0), DIRS = [0, 1, 2, 3, 4, 5].map(i => new THREE.Vector3(Math.sin(i * Math.PI / 3), 0, Math.cos(i * Math.PI / 3)));
const _v = new THREE.Vector3();

export class AudioDirector {
  constructor() { this.name = 'audiodir'; this.roomT = 0; this.tenseT = 0; this.out = false; this.size = 14; this.music = 'menu'; }
  init(app) {
    this.app = app; app.audioDir = this;
    app.on(n => {   // Gast: kein eigener Einbrecher-/Polizei-Zustand → Ereignisse halten die Spannung (mit Zeitlimit)
      if (n === 'burglaryStart' || n === 'raidStart') this.tenseT = performance.now() + 240000;
      else if (n === 'burglaryEnd' || n === 'raidDone' || n === 'newGame' || n === 'loaded') this.tenseT = 0;
    });
  }
  tense() {
    const a = this.app;
    return !!(a.burglars?.R || a.police?.R || performance.now() < this.tenseT || (a.coop?.guest && a.burglars?.mir?.hud));
  }
  frame(dt) {
    const a = this.app, au = a.audio; if (!au?.ctx) return;
    const mode = a.ui?.mode, inGame = mode === 'play' || mode === 'laptop';
    this.music = !inGame ? 'menu' : this.tense() ? 'tension' : (a.light?.lampK ?? 0) > .5 ? 'night' : 'day';
    au.setMusic(this.music); au.mood(inGame ? 'play' : 'menu'); au.muffle(mode === 'pause');
    au.setNight(Math.max(0, Math.min(1, ((a.light?.lampK ?? 0) - .3) / .5)));
    au.radioNear(inGame ? a.radio?.heard || 0 : 0);
    au.carry = !!a.interact?.carry;
    const cam = a.camera; if (!cam) return;
    cam.getWorldPosition(_v); au.listen(_v.x, _v.y, _v.z, a.player?.yaw || 0);
    if ((this.roomT -= dt) > 0 || !a.phys?.ray) return; this.roomT = .4;
    try {
      const roof = a.phys.ray(_v, UP, 40, STATIC);
      let sum = 0; for (const d of DIRS) { const h = a.phys.ray(_v, d, 30, STATIC); sum += h ? h.toi : 30; }
      const out = !roof, size = sum / DIRS.length;
      if (out !== this.out || Math.abs(size - this.size) > 2) { this.out = out; this.size = size; au.setRoom(out, size); }
    } catch (e) { /* Physik noch nicht bereit */ }
  }
  state() { return { music: this.music, room: this.out ? 'out' : 'hall', size: Math.round(this.size), night: this.app.audio?.night ?? 0 }; }
}
