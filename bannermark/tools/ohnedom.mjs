// Für Prüfungen ohne Browser: looks_b.js zieht inzwischen Bild- und Textmodule nach, die beim Laden nach der Adresse fragen. Als Erstes einbinden
globalThis.location ??= { search: '', hash: '', href: '' };
