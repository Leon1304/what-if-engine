// Symbole der Völker 45–53: Wappen, Formationen und Befehle. icons.js hängt sie an. Befehle der Völker 50–53 stehen in ICONS_W2B
const F = ' fill="var(--fc)"';
export const SIGN_ICON_W2 = [
  `<path d="M8 2.500h8c2.500 1 4 3.500 4 7 0 4-2 6-4.500 6.500L5 22.500c-1 .3-1.600-.5-1.200-1.400L6 15C4.700 13.500 4 11.500 4 9.500c0-3.500 1.500-6 4-7z"/><circle cx="9" cy="8.500" r="2.200"${F}/><circle cx="15" cy="8.500" r="2.200"${F}/>`,      // Schnabelmaske
  `<path d="M10.600 13h2.800l.6 6 4 3.500h-4.500L12 20.500l-1.500 2H6l4-3.500z"/><path d="M12 1c3 0 4.500 1.500 5 3.500 2.500.3 4 2 4 4.300 0 3-2.300 4.700-5 4.700H8c-2.700 0-5-1.700-5-4.700 0-2.300 1.500-4 4-4.300C7.500 2.500 9 1 12 1z"/><path d="M9.500 7.500h1.600M12.900 7.500h1.600M9.500 10.500c1.500 1 3.500 1 5 0" stroke="var(--fc)" stroke-width="1.300" fill="none"/>`,      // Baum mit Gesicht
  `<path d="M12 1C6.500 1 4 6 4 12v10l3-2 2.500 2.500L12 20l2.500 2.500L17 20l3 2V12c0-6-2.500-11-8-11z"/><path d="M7.500 10.500c1.500-1.500 3-1.500 4 .3-1.500 1.200-3 1-4-.3zM16.500 10.500c-1.500-1.500-3-1.500-4 .3 1.500 1.200 3 1 4-.3z"${F}/>`,      // Kapuze
  `<path d="M11 7h2v16h-2zM12 0l2 4h-1v4h-2V4h-1zM4.500 2l2 4H5.300c0 4 2 5.500 6.700 5.500S18.700 10 18.700 6h-1.200l2-4 2 4h-1c0 5.500-3 7.500-8.500 7.500S3.500 11.500 3.500 6h-1z"/><path d="M4 18c1.300-1.300 2.700-1.300 4 0s2.700 1.300 4 0 2.700-1.300 4 0 2.700 1.300 4 0" stroke="var(--fc)" stroke-width="1.600" fill="none"/>`,      // Dreizack
  `<path d="M9 1h5l1 2.500-1.500.8c2 .8 3 2.200 3 4.200 0 1.700-.7 3-2 3.800 3.500.6 5.500 2.700 5.500 6.200V23H4v-4.500c0-3.500 2-5.600 5.500-6.200-1.300-.8-2-2.100-2-3.800 0-2.500 1.300-4 3.500-4.400L9.500 3z"/><path d="M6 17h12M6 20h12M9 14v9M12 14v9M15 14v9" stroke="var(--fc)" stroke-width=".9"/>`,      // Tonkrieger
  `<path d="M3 21c1-7 3-11 7-13L7 3l6 3.500C18 6 21 9 22 13l-4-.5 1 3-4-1.500c-1 3-4 4-6 3.500 1.500-.8 2.500-2 2.500-4C8 15 7 18 7 21z"/><circle cx="15" cy="10" r="1.200"${F}/>`,      // Drachenkopf
  `<path d="M12 2c6 0 10 2.700 10 6s-4 6-10 6S2 11.300 2 8s4-6 10-6zM7 16h10l-1.500 4.500h-7z"/><path d="M9 14v2M15 14v2" stroke="currentColor" stroke-width="1.200"/><path d="M12 2v12M4 5.500c5 1.700 11 1.700 16 0M4 10.500c5-1.700 11-1.700 16 0" stroke="var(--fc)" stroke-width="1" fill="none"/>`,      // Luftschiff
  `<path d="M10.500 1h3l.4 2.700 2 .8L18 3l2.200 2.200L18.500 7.500l.8 2 2.700.4v3l-2.700.5-.8 2 1.700 2.200L18 19.800l-2.200-1.600-2 .8-.4 2.700h-3L10 19l-2-.8-2.200 1.600-2.200-2.200L5.300 15.400l-.8-2L2 12.900v-3l2.600-.4.8-2-1.700-2.300L6 3l2.200 1.500 2-.8z"/><circle cx="12" cy="11.400" r="5"${F}/><path d="M12 8v3.500l2.500 1.500" stroke="currentColor" stroke-width="1.400" fill="none"/>`,      // Zahnrad mit Zeigern
  `<path d="M10.800 6h2.400v17h-2.400z"/><path d="M12 7C9 2 5 1.500 2 3c1.500 3.500 1.500 7 0 10.500C5 15 9 14 12 10c3 4 7 5 10 3.500-1.500-3.500-1.500-7 0-10.500-3-1.500-7-1-10 4z"/><path d="M5 6v5M19 6v5M5 8.500l1.500-1.500M19 8.500l-1.500-1.500" stroke="var(--fc)" stroke-width="1.200"/>`,      // Doppelaxt
];
export const FORM_ICON_W2 = (N, RO, SH) => {
  const ring = c => N(4, i => RO(4.500 + i * 5, 3.500, c)) + N(4, i => RO(4.500 + i * 5, 20.500, c)) + N(2, i => RO(4.500, 9 + i * 6, c)) + N(2, i => RO(19.500, 9 + i * 6, c)), A = '#c08d4f', B = '#d9533c';
  return {
    pestring: ring('#7f9a4e') + RO(12, 12, '#e6dcc0'),
    wurzelnetz: N(3, j => N(5 - (j & 1), i => RO(3.500 + (j & 1) * 2.100 + i * 4.200, 5 + j * 6.500, '#7fa84a'))) + '<path d="M3 21c4-4 6-10 9-16M21 21C17 17 15 11 12 5" stroke="#a8713f" stroke-width="1.100" fill="none"/>',
    nebelzug: [[4, 5], [12, 3.500], [19, 7], [7, 12], [15, 12.500], [21, 17], [4, 19], [12, 20]].map(([x, y]) => RO(x, y, '#8a78b0')).join('') + '<path d="M1.500 9h8M13 17h9" stroke="#b9b4cc" stroke-width="1.300"/>',
    brandung: N(7, i => RO(3 + i * 3, 4 + (i - 3) * (i - 3) * .5, B)) + N(5, i => RO(6 + i * 3, 13 + (i - 2) * (i - 2) * .6, A)) + '<path d="M2 20.500c2-2 4-2 5 0s3 2 5 0 3-2 5 0 3 2 5 0" fill="none" stroke="#5fb4e8" stroke-width="1.800"/>',
    gruftreihen: N(4, j => N(6, i => RO(3.500 + i * 3.400, 5 + j * 4.700, j ? A : B))) + '<path d="M1.500 1.500v21M22.500 1.500v21" stroke="#8a6a44" stroke-width="1.300"/>',
    drachenkeil: N(4, j => N(1 + j * 2, i => RO(12 + (i - j) * 3.100, 4 + j * 5, j ? A : B))),
    windlinie: N(5, i => RO(3 + i * 4.500, 6, B)) + N(4, i => RO(5.250 + i * 4.500, 13.500, A)) + '<path d="M2 20h13c3 0 3-3 1-3" stroke="#a9d0ea" stroke-width="1.500" fill="none"/>',
    zahnkranz: ring('#c9a24a') + '<circle cx="12" cy="12" r="3.400" fill="none" stroke="#c9a24a" stroke-width="1.600"/>',
    eisenwall: N(5, i => SH(2.200 + i * 4, 3)) + N(5, i => RO(4 + i * 4, 13.500)) + N(5, i => RO(4 + i * 4, 19.500, A)),
  };
};
export const ICONS_W2A = {
  ratten: '<path d="M3 16c0-5 4-8 9-8 3 0 4-2 6-2l1 2.500 3 3.500-2 1.500c-1 3-3 4.500-6 4.500H6c-2 0-3-.7-3-2z" fill="#8a7a6a" stroke="#2a1b10" stroke-width=".7"/><path d="M4 17c-3 0-3 4 0 4h6" stroke="#c99a8a" stroke-width="1.500" fill="none"/><circle cx="18.500" cy="10" r=".9" fill="#2a1b10"/>',
  rauch: '<circle cx="8" cy="15" r="5.500" fill="#6a5f86"/><circle cx="15.500" cy="14" r="6" fill="#574c74"/><circle cx="11.500" cy="8.500" r="5" fill="#8a7fa6"/><path d="M8 14h2M14 14h2" stroke="#ffd86a" stroke-width="1.600"/>',
  grabhuegel: '<path d="M1.500 20L9 7h6l7.500 13z" fill="#7a8a4e" stroke="#2a1b10" stroke-width=".7"/><path d="M9.500 20v-5a2.500 2.500 0 0 1 5 0v5z" fill="#3a2a1c"/><circle cx="12" cy="4" r="2.200" fill="#c98a62"/>',
  welle: '<path d="M2 18C2 9 8 4 15 5c4 .6 6 4 5 7-1 2.500-4 3-5.500 1 3-3-3-5-6 0-1.500 2.500-1 4 0 5z" fill="#5fb4e8"/><path d="M1 21h22" stroke="#3f8fc0" stroke-width="2"/>',
};
export const ICONS_W2B = {
  tunnel: '<path d="M1 21c1-8 5-13 11-13s10 5 11 13z" fill="#8a6a48"/><path d="M6 21c0-5 2-8.500 6-8.500s6 3.500 6 8.500z" fill="#1c1410"/><path d="M5.500 21v-6l1.800-2.500M18.500 21v-6l-1.800-2.500M6 13.500h12" fill="none" stroke="#c98f52" stroke-width="1.800"/><circle cx="4" cy="18" r="1.300" fill="#a88a64"/><circle cx="20.500" cy="17.500" r="1.200" fill="#a88a64"/><path d="M12 1v5M9.500 3.800L12 6.500l2.500-2.700" fill="none" stroke="#ffe2a0" stroke-width="1.800"/>',
  uhr: '<circle cx="12" cy="12" r="10.500" fill="#b98a34"/><circle cx="12" cy="12" r="8" fill="#f4e6c4"/><path d="M12 4.800v1.800M12 17.400v1.800M4.800 12h1.800M17.400 12h1.800" stroke="#5d3a1d" stroke-width="1.500"/><path d="M12 12V6.500M12 12l3.800 2.200" stroke="#3a2414" stroke-width="1.800" stroke-linecap="round"/><circle cx="12" cy="12" r="1.300" fill="#b5402f"/>',
};
