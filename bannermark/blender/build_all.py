# Baut alle Modelle von Bannermark und schreibt GLBs nach bannermark/assets/raw.      danach: node bannermark/tools/pack.mjs
#   Blender -b --factory-startup --python bannermark/blender/build_all.py [-- nur=common,b0]
import sys, os, re, bpy, zlib, importlib, math; HERE = os.path.dirname(os.path.abspath(__file__)); EON = os.path.join(HERE, '..', '..', 'eonvale', 'blender'); sys.path.insert(0, EON); sys.path.insert(0, HERE)
from kit import Kit, export
M = {}; SEA, TRACHT = set(), set(); LATE = set(); LIFE = set(); NEU2 = set()
for m in ('halls', 'war', 'works', 'walls', 'neutral', 'units', 'tribes', 'tribes2', 'nations', 'empires', 'east', 'south', 'civic', 'sea', 'props', 'late', 'annex', 'volk_a', 'volk_b', 'volk_c', 'spaet', 'ruestung', 'merc', 'nord', 'steppe', 'nil', 'volk_d', 'annex_d', 'inka', 'mexica', 'mali', 'joseon', 'volk_imm', 'volk_joseon', 'annex_imm', 'annex_joseon', 'dorf', 'wehr', 'eigen', 'spezial', 'eigen_joseon', 'schiffe_joseon', 'route', 'merc2', 'schiffe'):
    if not os.path.exists(os.path.join(HERE, m + '.py')): continue
    try: q = importlib.import_module(m).ALL
    except Exception as e: print('FEHLER in', m + '.py:', repr(e), flush=True); continue
    M |= q; SEA |= set(q) if m in ('sea', 'props', 'merc') else set(); LATE |= set(q) if m == 'late' else set(); LIFE |= set(q) if m == 'dorf' else set(); NEU2 |= set(q) if m == 'merc2' else set(); TRACHT |= set(q) if m.startswith('volk') else set()
if os.path.exists(os.path.join(HERE, 'reuse.py')): M |= importlib.import_module('reuse').ALL
import karten1; KARTEN1 = set(karten1.ALL); M |= karten1.ALL      # Bauwerke und Tiere der Karten aus maps_a.js (karten1.glb)
import karten3; KARTEN3 = set(karten3.ALL); M |= karten3.ALL      # Bauwerke der Karten aus js/maps_c.js (karten3.glb)
import karten4; KARTEN4 = set(karten4.ALL); M |= karten4.ALL      # Bauwerke und Figuren der Karten aus js/maps_d.js (karten4.glb)
import karte_riese; RIESE = set(karte_riese.ALL); M |= karte_riese.ALL      # Leib, Herz und Bauten der Karte „Der schlafende Riese“ (karte_riese.glb)
import karte_stadt; KARTE_STADT = set(karte_stadt.ALL); M |= karte_stadt.ALL      # Die letzte Stadt
import karte_himmel; HIMMEL = set(karte_himmel.ALL); M |= karte_himmel.ALL      # Himmelsinseln aus js/maps_himmel.js (karte_himmel.glb)
import orte; ORTE = set(orte.ALL); M |= orte.ALL      # eroberbare Orte in der Kartenmitte und Feldlager des Helden (places.glb)
import lands_b; LANDS_B = set(lands_b.ALL); M |= lands_b.ALL      # Bauwerke und Tiere der Karten aus js/maps_b.js (lands_b.glb)
for m in ('polen', 'volk_polen', 'annex_polen', 'eigen_polen', 'schiffe_polen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 22 Polen-Litauen
for m in ('perser', 'volk_perser', 'annex_perser', 'eigen_perser', 'schiffe_perser'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 23 Perser
for m in ('ming', 'volk_ming', 'annex_ming', 'eigen_ming', 'schiffe_ming'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 24 Chinesen (Ming)
for m in ('schotten', 'volk_schotten', 'annex_schotten', 'eigen_schotten', 'schiffe_schotten'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 25 Schotten
for m in ('byzanz', 'volk_byzanz', 'annex_byzanz', 'eigen_byzanz', 'schiffe_byzanz'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 26 Byzantiner
for m in ('schweiz', 'volk_schweiz', 'annex_schweiz', 'eigen_schweiz', 'schiffe_schweiz'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 27 Schweizer
for m in ('franzosen', 'volk_franzosen', 'annex_franzosen', 'eigen_franzosen', 'schiffe_franzosen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 28 Franzosen
for m in ('englaender', 'volk_englaender', 'annex_englaender', 'eigen_englaender', 'schiffe_englaender'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 29 Engländer
for m in ('spanier', 'volk_spanier', 'annex_spanier', 'eigen_spanier', 'schiffe_spanier'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 30 Spanier
for m in ('preussen', 'volk_preussen', 'annex_preussen', 'eigen_preussen', 'schiffe_preussen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 31 Preußen
for m in ('russen', 'volk_russen', 'annex_russen', 'eigen_russen', 'schiffe_russen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 32 Russen
for m in ('orden', 'volk_orden', 'annex_orden', 'eigen_orden', 'schiffe_orden'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 33 Deutscher Orden
for m in ('gallier', 'volk_gallier', 'annex_gallier', 'eigen_gallier', 'schiffe_gallier'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 34 Gallier
for m in ('assyrer', 'volk_assyrer', 'annex_assyrer', 'eigen_assyrer', 'schiffe_assyrer'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 35 Assyrer
for m in ('araber', 'volk_araber', 'annex_araber', 'eigen_araber', 'schiffe_araber'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 36 Araber
for m in ('inder', 'volk_inder', 'annex_inder', 'eigen_inder', 'schiffe_inder'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 37 Inder
for m in ('makedonen', 'volk_makedonen', 'annex_makedonen', 'eigen_makedonen', 'schiffe_makedonen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 38 Makedonen
for m in ('hunnen', 'volk_hunnen', 'annex_hunnen', 'eigen_hunnen', 'schiffe_hunnen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 39 Hunnen
for m in ('venezianer', 'volk_venezianer', 'annex_venezianer', 'eigen_venezianer', 'schiffe_venezianer'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 40 Venezianer
for m in ('kosaken', 'volk_kosaken', 'annex_kosaken', 'eigen_kosaken', 'schiffe_kosaken'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 41 Kosaken
for m in ('niederlaender', 'volk_niederlaender', 'annex_niederlaender', 'eigen_niederlaender', 'schiffe_niederlaender'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 42 Niederländer
for m in ('berber', 'volk_berber', 'annex_berber', 'eigen_berber', 'schiffe_berber'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 43 Berber
for m in ('vietnamesen', 'volk_vietnamesen', 'annex_vietnamesen', 'eigen_vietnamesen', 'schiffe_vietnamesen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 44 Vietnamesen
for m in ('pestaerzte', 'volk_pestaerzte', 'annex_pestaerzte', 'eigen_pestaerzte', 'schiffe_pestaerzte'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 45 pestaerzte
for m in ('waldgeister', 'volk_waldgeister', 'annex_waldgeister', 'eigen_waldgeister', 'schiffe_waldgeister'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 46 waldgeister
for m in ('schattenorden', 'volk_schattenorden', 'annex_schattenorden', 'eigen_schattenorden', 'schiffe_schattenorden'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 47 schattenorden
for m in ('atlanter', 'volk_atlanter', 'annex_atlanter', 'eigen_atlanter', 'schiffe_atlanter'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 48 atlanter
for m in ('terrakotta', 'volk_terrakotta', 'annex_terrakotta', 'eigen_terrakotta', 'schiffe_terrakotta'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 49 terrakotta
for m in ('drachenreiter', 'volk_drachenreiter', 'annex_drachenreiter', 'eigen_drachenreiter', 'schiffe_drachenreiter'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 50 drachenreiter
for m in ('himmelsflotte', 'volk_himmelsflotte', 'annex_himmelsflotte', 'eigen_himmelsflotte', 'schiffe_himmelsflotte'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 51 himmelsflotte
for m in ('uhrwerker', 'volk_uhrwerker', 'annex_uhrwerker', 'eigen_uhrwerker', 'schiffe_uhrwerker'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 52 uhrwerker
for m in ('zwerge', 'volk_zwerge', 'annex_zwerge', 'eigen_zwerge', 'schiffe_zwerge'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 53 zwerge
for m in ('khmer', 'volk_khmer', 'annex_khmer', 'eigen_khmer', 'schiffe_khmer'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 54 khmer
for m in ('aethiopier', 'volk_aethiopier', 'annex_aethiopier', 'eigen_aethiopier', 'schiffe_aethiopier'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 55 aethiopier
for m in ('ungarn', 'volk_ungarn', 'annex_ungarn', 'eigen_ungarn', 'schiffe_ungarn'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 56 ungarn
for m in ('hethiter', 'volk_hethiter', 'annex_hethiter', 'eigen_hethiter', 'schiffe_hethiter'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 57 hethiter
for m in ('angelsachsen', 'volk_angelsachsen', 'annex_angelsachsen', 'eigen_angelsachsen', 'schiffe_angelsachsen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 58 angelsachsen
for m in ('maori', 'volk_maori', 'annex_maori', 'eigen_maori', 'schiffe_maori'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 59 maori
for m in ('portugiesen', 'volk_portugiesen', 'annex_portugiesen', 'eigen_portugiesen', 'schiffe_portugiesen'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 60 portugiesen
for m in ('oesterreicher', 'volk_oesterreicher', 'annex_oesterreicher', 'eigen_oesterreicher', 'schiffe_oesterreicher'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 61 oesterreicher
for m in ('waraeger', 'volk_waraeger', 'annex_waraeger', 'eigen_waraeger', 'schiffe_waraeger'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 62 waraeger
for m in ('babylonier', 'volk_babylonier', 'annex_babylonier', 'eigen_babylonier', 'schiffe_babylonier'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 63 babylonier
for m in ('seldschuken', 'volk_seldschuken', 'annex_seldschuken', 'eigen_seldschuken', 'schiffe_seldschuken'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 64 seldschuken
for m in ('nubier', 'volk_nubier', 'annex_nubier', 'eigen_nubier', 'schiffe_nubier'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 65 nubier
for m in ('tibeter', 'volk_tibeter', 'annex_tibeter', 'eigen_tibeter', 'schiffe_tibeter'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 66 tibeter
for m in ('polynesier', 'volk_polynesier', 'annex_polynesier', 'eigen_polynesier', 'schiffe_polynesier'): M |= importlib.import_module(m).ALL if os.path.exists(os.path.join(HERE, m + '.py')) else {}      # Volk 67 polynesier
for m in sorted(f[:-3] for f in os.listdir(HERE) if re.match(r'(wohn_\w+|stege)\.py$', f)): M |= importlib.import_module(m).ALL      # Wohnhaus-Varianten _b/_c je Volk, Verbindungen zwischen Häusern
import luft; LUFT = set(luft.ALL); M |= luft.ALL      # Flieger des Test-Volks (luft.glb, js/flugview.js)
import fein; M |= fein.alle_fein(M)      # Nahmodelle hi_<figur> (assets/hi<volk>.glb)
def names(): return list(M)
def match(p): return [n for n in names() if n == p or (p.endswith('*') and n.startswith(p[:-1]))]
def solo(k):
    # Doppelseitige Flächen (Fahnen, Segel, Umhänge): je Seite eigene Ecken, sonst wirft der GLB-Export die Rückseite als doppelt weg
    for V, F, *_ in k.L.values():
        S = set()
        for i, q in enumerate(F):
            if frozenset(q) in S: n = len(V); V.extend([V[a] for a in q]); F[i] = list(range(n, n + len(q)))
            else: S.add(frozenset(q))
def make(n, coll):
    k = Kit(zlib.crc32(n.encode()) % 9973); M[n](k); solo(k); return k, k.build(n, coll)
WELLE1 = {'u_khanzelt': 'n39', 'u_sp41b_v41_1': 'v41', 'p_rakete': 'v37', 'p_lasso': 'v39', 'p_pavese': 'v40', 'p_grube_0': 'v44', 'p_grube_1': 'v44', 'p_pfahl': 'm44', **{f'k_eleh_{i}': 'v37' for i in range(1, 6)}}
# Welle 2 (45–53): Geschosse, Zubehör und Zusatzmodelle, die der Name allein nicht zuordnet
WELLE2 = {'p_phiole': 'v45', 'p_ratten': 'v45', 'p_irrlicht': 'v46', 'p_wurzel': 'v46', 'p_schoessling': 'v46', 'p_schatten': 'v47', 'p_strahl': 'v48', 'p_welle': 'v48', 'p_scherben': 'v49', 'u_sp51b_v51_1': 'v51', 'p_schrott': 'v52', 'p_erdhaufen': 'v53'}
# Welle 3 (54–67): wie WELLE2, Namen in modellnamen_w3.md
WELLE3 = {'p_rollen': 'v62', 'u_archer_v59_1': 'v59', 'u_archer_v67_1': 'v67'}
def group(n):
    if n.startswith('hi_'): return 'hi' + (re.search(r'_[fv](\d+)(?:_1)?$', n) or ('', 'held'))[1]      # Nahmodelle (fein.py)
    if n in NEU2: return 'soeldner'                              # Söldner mit Fähigkeit und ihr Zubehör (merc2.py, js/mercs.js)
    v = re.match(r'u_(?:war|gun|cog|troop|boat|fire)_v(\d+)$', n)
    if v: return 'm' + v[1]                                      # eigene Schiffe eines Volkes (schiffe.py, js/ships.js)
    if n in ORTE: return 'places'
    if n in KARTEN1: return 'karten1'
    if n in KARTEN3: return 'karten3'
    if n in KARTEN4: return 'karten4'
    if n in RIESE: return 'karte_riese'
    if n in KARTE_STADT: return 'karte_stadt'
    if n in HIMMEL: return 'karte_himmel'
    if n in LANDS_B: return 'lands_b'
    if n in LATE: return 'late'                                  # Kaiser- und Dampfzeit: Truppen und Große Werke
    if n.startswith('rt_'): return 'route'                       # Handelsroute: Posten, Kutsche, Bahn, Handelsschiffe
    if n in LUFT: return 'luft'                                  # Platzhalter-Flieger (luft.py, js/flugview.js)
    if n in LIFE: return 'life'                                  # Dorfleben: Kinder, Ball, Reifen, Feuerstelle (js/life.js)
    if n == 'u_yurtcart': return 'n15'                           # Jurtenkarren der Mongolen
    if n in ('p_wood', 'p_flame', 'p_sabel'): return {'p_wood': 'v18', 'p_flame': 'v19', 'p_sabel': 'v36'}[n]      # Geschosse der Spezialeinheiten beim Volk (spezial.py)
    if n in WELLE1: return WELLE1[n]                             # Welle 1 (37–44): Geschosse, Setzschild, Großzelt, Gruben, Pfähle, liegender Plastun
    if n in WELLE2: return WELLE2[n]
    if n in WELLE3: return WELLE3[n]
    if n == 'u_sp22a_v22_1': return 'v22'                        # Haiduk mit Berdysch in der Hand (volk_polen.py, js/pose.js)
    v = re.match(r'l[45]_(?:hall_2_|fhome_|n)(\d+)', n)
    if v: return 'l' + v[1]                                      # Anbauten an die Bauten eines Volkes
    v = re.match(r'u_(?:[a-z]+|sp\d+[ab])_v(\d+)$', n)
    if v: return 'v' + v[1]                                      # eigene Truppen eines Volkes (eigen.py)
    v = re.match(r'u_(?:guard|rep|cuir)_f(\d+)$', n)
    if v: return 'l' + v[1]                                      # Truppen der späten Zeit in der Tracht des Volkes
    q = n.split('_'); v = re.match(r'u_(?:[a-z]+_)?f(\d+)(?:_1)?$', n)
    if v and (int(v[1]) >= 8 or n in TRACHT): return 'n' + v[1]          # Figuren liegen beim Volk; nur die älteren der Völker 0–7 in common und extra
    if n in SEA or n in ('well', 'kettle', 'a_cow', 'log_roll', 'pit_open') or n.split('_')[0] in ('spikes', 'caltrop', 'pit', 'bolt', 'logs', 'blast'): return 'extra'
    if q[0] == 'k': return 'gear'                           # Ausrüstung verbesserter Truppen
    if n in ('wonder', 'castle_2', 'siege_2', 'gtower'): return 'b2'
    if q[0] == 'work': return 'b' + str(int(q[1]) - 1)
    if re.match(r'[ns]\d+$', q[0]) and len(q) > 1: return q[0]          # Bauten eines Volkes: n<volk>_<art>_<stufe>
    if q[0] == 'hall': return 'n' + q[2]
    if q[0] in ('uniq', 'fhome'): return 'n' + q[1]
    if q[0] in ('hall', 'barracks', 'range', 'stable', 'market', 'temple', 'farm', 'home', 'tower', 'know', 'arms', 'store', 'wood', 'stone', 'harbor'): return 'b' + q[1]
    return 'common'
if __name__ == '__main__':
    only = next((a[4:].split(',') for a in sys.argv if a.startswith('nur=')), None); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; raw = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(raw, exist_ok=True); C = {}; tot = {}
    for n in names():
        g = group(n)
        if only and g not in only: continue
        if g not in C: C[g] = bpy.data.collections.new(g); sc.collection.children.link(C[g])
        k, o = make(n, C[g]); tot[g] = tot.get(g, 0) + k.tris(); V = [(p, q) for nm, L in k.L.items() for p in L[0] for q in [k.parts.get(nm, {'p': (0, 0, 0)})['p']]]; X = [p[0] + q[0] for p, q in V]; Z = [p[2] + q[2] for p, q in V]; Y = [p[1] + q[1] for p, q in V]
        print('MODELL', n, g, k.tris(), 'x %.2f..%.2f z %.2f..%.2f y..%.2f' % (min(X), max(X), min(Z), max(Z), max(Y)), 't', any(m == 't' for L in k.L.values() for m in L[3]), flush=True)
        for q in C[g].objects:
            if q.get('part') and q.parent is None and q.get('m') == n: q.parent = o
    for g, c in C.items(): export(os.path.join(raw, g + '.glb'), c); print('GLB', g, len([o for o in c.objects if not o.get('part')]), 'Modelle', tot[g], 'Dreiecke')
