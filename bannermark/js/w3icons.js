// Symbole der Völker 54–67: Wappen, Formationen und Befehle. icons.js hängt sie an. Befehle der Völker 54–60 stehen in ICONS_W3A, die der Völker 61–67 in ICONS_W3B
const F = ' fill="var(--fc)"', L = (d, w = 1.2) => `<path d="${d}" stroke="var(--fc)" stroke-width="${w}" fill="none"/>`;
export const SIGN_ICON_W3 = [
  `<path d="M12 1c1.500 2.500 2.800 5 2.800 8v4H9.200V9c0-3 1.300-5.500 2.800-8zM5 7c1.100 1.800 2 3.500 2 5.500V15H3v-2.500C3 10.500 3.900 8.800 5 7zM19 7c1.100 1.800 2 3.500 2 5.500V15h-4v-2.500c0-2 .9-3.700 2-5.500z"/><path d="M1.500 15.500h21V19h-21zM.5 20h23v2.500H.5z"/>${L('M10 6h4M9.600 9.500h4.800M3.700 12h2.600M17.700 12h2.600M4 17.300h16', .9)}`,      // drei Tempeltürme
  `<path d="M4 2.500C12 1 20 6.500 20 14.500c0 2.500-.8 4.500-2 6.500l-2-1.200c1-1.700 1.500-3.300 1.500-5.300C17.500 8.500 11.500 5 4.500 5.500z"/><path d="M14.200 18.500l5.500 3.200-.9 1.600-5.500-3.200z"/><circle cx="8" cy="14" r="5.500"/><circle cx="8" cy="14" r="2"${F}/>${L('M8 9.700v2M8 16.300v2M3.700 14h2M10.300 14h2', 1)}`,      // Schotel und Rundschild
  `<path d="M7 11h10l1.500 9.500c-4 2-9 2-13 0z"/><path d="M8 11c-.5-4 1-7 4-10 .3 2.500 4 4 4 10z"/><path d="M15 4c3-3 6-2.500 8-1-2 0-3.500 1.500-4 3.500-1-1-2.500-1.500-4-2.500z"/>${L('M7 14.500h10M6.500 18h11M10 14.500v3.500M14 14.500v3.500', 1)}`,      // Husarenkalpak mit Feder
  `<path d="M3 20.500V9.500C3 5 6 2 10 2c3 0 4.500 1.500 5.500 3.500l4 1.500 1 3-2 1.500.5 2h-3l-1 7h-3v-6H8v6z"/><path d="M1.500 21h21v2h-21z"/><circle cx="15.500" cy="7.800" r="1"${F}/>${L('M6 6.500c2 0 3 1 3 3M5 10c2 0 3 1 3 3M16.500 10.500h3', 1.1)}`,      // Löwe vom Tor
  `<path d="M12 1.500a10.500 10.500 0 1 0 0 21 10.500 10.500 0 0 0 0-21z"/><circle cx="12" cy="12" r="3"${F}/>${L('M12 3.500v5M12 15.500v5M3.500 12h5M15.500 12h5M6 6l3.500 3.500M14.500 14.500L18 18M18 6l-3.500 3.500M9.500 14.500L6 18', 1.3)}`,      // Rundschild mit Buckel
  `<path d="M3 22l1.500-1.500L15 9.500c-1-2.500 0-5.500 3-8.500 1 1 1.500 1.500 2 2s1 1 2 2c-3 3-6 4-8.500 3L4 19.500z"/><path d="M13 9.500l2.500 2.500-1.500 1.500-2.500-2.500z"${F}/><path d="M4 2l7 8M20 14l-7-2.500M20 22l-6-8" stroke="currentColor" stroke-width="1.600"/>${L('M17.500 4l2 2', 1)}`,      // Taiaha
  `<path d="M12 1a4 4 0 0 1 1.200 7.800V11h4v2.200h-4V20c3-.5 5-2 6-5l-1.700.3L20 11l3 3.500-1.700.2C20 20 17 23 12 23s-8-3-9.300-8.300L1 14.500 4 11l2.500 4.300-1.700-.3c1 3 3 4.500 6 5v-6.800h-4V11h4V8.800A4 4 0 0 1 12 1z"/><circle cx="12" cy="5" r="1.600"${F}/>`,      // Anker
  `<path d="M4 9h13v5c0 4-2.500 6.500-6.500 6.500S4 18 4 14z"/><path d="M17 10.500c4-1 5.500 1 4.500 3.500-.8 2-2.700 3-5 3v-1.800c1.800 0 3-.7 3.400-1.700.5-1.300-.4-2-2.900-1.300z"/><path d="M2 21h17v1.800H2z"/><path d="M8 7c-2-2 1.500-3 0-5.500M12.500 7c-2-2 1.500-3 0-5.500" stroke="currentColor" stroke-width="1.500" fill="none"/>${L('M6.500 12.500h8', 1.200)}`,      // Kaffeetasse
  `<path d="M2 15h20c-1 4-4 6.500-8 6.500h-5c-4 0-6-2.500-7-6.500z"/><path d="M2 15C1 11 2 8 5 6.500L4 9.500c1.500 1 2 3 1.500 5.500zM11 3h1.800v12H11z"/><path d="M13 4.500l7 4.500-7 4z"/>${L('M4.500 18h15', 1.200)}<path d="M1 23h3M7 23h3M13 23h3M19 23h3" stroke="currentColor" stroke-width="1.400"/>`,      // Schiff auf Rollen
  `<path d="M2 22V9h3V6h3v3h1V5a3 3 0 0 1 6 0v4h1V6h3v3h3v13h-6.500v-5a3.500 3.500 0 0 0-7 0v5z"/>${L('M4 12.500h3.500M16.500 12.500H20M4 16h2.500M17.500 16H20', 1.300)}<circle cx="12" cy="8.500" r="1.300"${F}/>`,      // blaues Tor
  `<path d="M12 .5l2.700 5 5.600-1.300-1.300 5.600 5 2.700-5 2.700 1.300 5.600-5.600-1.300-2.700 5-2.700-5-5.600 1.300L5 15.200l-5-2.700 5-2.700L3.700 4.200l5.600 1.300z"/><circle cx="12" cy="12.500" r="3.600"${F}/>${L('M12 4v3M12 18v3M4 12.500h3M17 12.500h3', 1)}`,      // Sternmuster
  `<path d="M3.500 21L8 4l4.500 17zM11.500 21L16 2l4.500 19z"/><path d="M1.500 21h21v2h-21z"/><path d="M7 21v-4h2v4zM15 21v-5h2v5z"${F}/>${L('M6.500 12h3M14 9.500h4', 1)}`,      // steile Pyramiden
  `<path d="M12 2l10.500 18h-21z"/><path d="M12 2l3.200 5.500-1.700 1.500-1.500-1.200-1.500 1.200-1.700-1.500z"${F}/><path d="M1 21h22v2H1z"/>${L('M9 17v-4h6v4M8 13h8M12 13v4', 1.200)}`,      // Schneeberg mit Festung
  `<path d="M2 16c3 1.500 17 1.500 20 0-1 3.500-3.500 5-6 5H8c-2.500 0-5-1.500-6-5z"/><path d="M10 15.500C9 10 11 4 19 1.500c-2 4-1.500 9-4 14zM8.700 15.500C6 12 5.500 7 8.500 2.500c.5 4 0 8 1.200 13z"/>${L('M12 13c.5-4 2-7 4.500-9M4.500 18.500h15', 1.100)}`,      // Krebsscherensegel
];
export const FORM_ICON_W3 = (N, RO, SH) => {
  const ring = c => N(4, i => RO(4.500 + i * 5, 3.500, c)) + N(4, i => RO(4.500 + i * 5, 20.500, c)) + N(2, i => RO(4.500, 9 + i * 6, c)) + N(2, i => RO(19.500, 9 + i * 6, c)), A = '#c08d4f', B = '#d9533c', arc = (n, y, k, c) => N(n, i => RO(12 + (i - (n - 1) / 2) * 3.100, y + (i - (n - 1) / 2) * (i - (n - 1) / 2) * k, c)), up = '<path d="M20.500 8V2M18.300 4.300L20.500 2l2.200 2.300" stroke="#ffd86a" stroke-width="1.400" fill="none"/>';
  return {
    bayonzug: N(5, j => N(3, i => RO(7.500 + i * 4.500, 3 + j * 4.600, j ? A : B))),
    adwa: arc(7, 17, -1.150, B) + arc(5, 20.500, -.9, A),
    scheinflucht: N(3, j => N(1 + j * 2, i => RO(10 + (i - j) * 3.300, 5 + j * 5, j ? A : B))) + '<path d="M21 6c1 6-1 11-6 14M15 16.500V20h3.800" stroke="#ffd86a" stroke-width="1.500" fill="none"/>',
    kadesch: N(3, j => N(3, i => RO(3.500 + i * 8.500, 4 + j * 7.500, j ? A : B)) + N(2, i => RO(6.500 + i * 8.500, 4 + j * 7.500, j ? A : B))),
    schildburg: N(5, i => SH(2.200 + i * 4, 2)) + N(5, i => SH(2.200 + i * 4, 9.500)) + N(5, i => RO(4 + i * 4, 19.500, A)),
    kawau: N(4, j => N(1 + j, i => RO(12 + (i - j / 2) * 4.200, 3.500 + j * 5.200, j ? A : B))) + up,
    quadrado: ring(B) + N(4, i => RO(9.500 + (i % 2) * 5, 9.500 + (i >> 1) * 5, A)),
    theresia: N(3, j => N(7, i => RO(2.700 + i * 3.100, 6 + j * 5.500, j ? A : B))),
    treidelzug: N(5, j => RO(8, 3 + j * 4.500, j ? A : B) + RO(16, 3 + j * 4.500, j ? A : B)) + '<path d="M12 1v22" stroke="#e2bd7a" stroke-width="1.500"/>',
    ziegelverband: N(4, j => N(5 - (j & 1), i => `<path d="M${1.300 + (j & 1) * 2.200 + i * 4.400} ${3 + j * 5}h3.700v3.600h-3.700z" fill="${j ? A : '#4f7fc0'}" stroke="#2a1b10" stroke-width=".5"/>`)),
    karawanenzug: [[3.500, 6], [9.500, 4], [16, 6.500], [21, 3.500], [6, 13], [13, 12], [19.500, 14], [3.500, 20], [11, 19.500], [18, 21]].map(([x, y], i) => RO(x, y, i % 3 ? A : B)).join(''),
    tasetibogen: arc(7, 5, .85, B) + '<path d="M2 14.500h20M12 21V9M9.800 11.300L12 9l2.200 2.300" stroke="#e2bd7a" stroke-width="1.200" fill="none"/>',
    schneekamm: N(3, j => N(5 - (j & 1), i => RO(3.500 + (j & 1) * 2.100 + i * 4.200, 9 + j * 5.500, j ? A : B))) + '<path d="M1.500 5.500L6 1.500l3 3 4-3.500 4 4 2.500-2 3 2.500" stroke="#e6f2fa" stroke-width="1.500" fill="none"/>',
    riffkette: arc(7, 4.500, .5, B) + arc(6, 11.500, .5, A) + '<path d="M2 21c2-2 4-2 5 0s3 2 5 0 3-2 5 0 3 2 5 0" fill="none" stroke="#5fb4e8" stroke-width="1.700"/>',
  };
};
export const ICONS_W3A = {
  fyrd: '<path d="M4 22V5M4 1.500l1.800 4H2.200z" stroke="#a8713f" stroke-width="1.700" fill="#c9ccd2"/><path d="M20 22V9" stroke="#a8713f" stroke-width="1.700"/><path d="M16 9V3M20 9V3M24 9V3M15.500 9h9" stroke="#c9ccd2" stroke-width="1.500" transform="translate(-1)"/><path d="M8 9.500h6l-2-2.200M14 14.500H8l2 2.200" stroke="#ffd86a" stroke-width="1.700" fill="none"/>',
  karte: '<path d="M2 5l6-2.500 8 2.500 6-2.500v17L16 22l-8-2.500L2 22z" fill="#ecd9a8" stroke="#2a1b10" stroke-width=".8"/><path d="M8 2.500v17M16 5v17" stroke="#b9975c" stroke-width="1"/><path d="M4 15c3-4 6 1 9-3s4-3 7-5" stroke="#3f8fc0" stroke-width="1.700" fill="none"/><path d="M17.500 13l3 3M20.500 13l-3 3" stroke="#c0392b" stroke-width="1.600"/>',
};
export const ICONS_W3B = {
  rollen: '<path d="M2 9h20c-1 4-3.500 6-7 6H9c-3.500 0-6-2-7-6z" fill="#a8713f"/><path d="M12 9V1.500l6 5.500z" fill="#ecd9a8"/><circle cx="6" cy="18.500" r="2.200" fill="#c9a06a"/><circle cx="12" cy="18.500" r="2.200" fill="#c9a06a"/><circle cx="18" cy="18.500" r="2.200" fill="#c9a06a"/><path d="M1 22h22" stroke="#6fae5a" stroke-width="1.800"/>',
};
