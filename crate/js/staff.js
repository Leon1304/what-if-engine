// Personal-Figuren mit Laufwege-Netz und Aufgaben (Lagerist, Monteur, Packer, Fahrer) – Modul (app.use). Siehe crate/AUSBAU.md und die Haken in main.js.
export class Staff {
  constructor() { this.name = 'staff'; }
  init(app) { this.app = app; }
  refresh() {}
  update(dt) {}
  save() { return null; }
  load(d) {}
  clear() {}
}
