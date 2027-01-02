# Alle Schiffe im neuen Stil aus einem Lauf: gemeinsame (ss.glb) und eigene der Völker (ss<volk>.glb)
#   Blender -b --factory-startup --python bannermark/blender/stils_alle.py                        alle bauen, danach: node bannermark/tools/pack.mjs ss ss0 ss1 …
#   … -- 8 24 gemein          nur diese Völker (gemein = ss.glb)          … -- bild.png u_war_v8 ship_cog …          nur ansehen
# Tabellen: stils_krieg.py (Kriegsschiffe), stils_last.py (Last- und Truppenschiffe), stils_gemein.py (gemeinsame). Einträge: stils_bau.py. Bauteile und Regeln: stilskit.py
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from stils_bau import *; from stils_krieg import KRIEG; from stils_last import LAST; from stils_gemein import GEMEIN
def volk(f): return {**({f'u_war_v{f}': bau(f'u_war_v{f}', KRIEG[f])} if f in KRIEG else {}), **({f'u_{a}_v{f}': bau(f'u_{a}_v{f}', LAST[f]) for a in ('cog', 'troop')} if f in LAST else {})}
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; V = sorted(set(KRIEG) | set(LAST))
    if A and A[0].endswith('.png'): X = {**GEMEIN, **{n: b for f in V for n, b in volk(f).items()}}; schau({n: X[n] for n in A[1:]}, A[0], 4)
    else:
        w = A or ['gemein', *map(str, V)]; mangel = sum(bauen('ss', GEMEIN, 's') if f == 'gemein' else bauen(f'ss{f}', volk(int(f)), f'{f}s') for f in w); print(f'{len(w)} Dateien, {mangel} Schiffe mit ACHTUNG', flush=True)
