"""KI23.3 — a régi LSJ-cella próbája a 84 nem sablonos sorra (EJSZAKAI_KOZOS 14.): a régi teljes szövege mennyire az új.

m = a régi szöveg hányada az újban, p = az új hányada a régiben (a szaraz_proba.py lefedettsége, a görög váz és az angol szavak minimuma).
Osztály a vak ítélettel együtt (lsj_vak_itelet.tsv; a kivonat csak a szöveg elejét mutatta):
  regi_hibas       a vak ítélő szerint a régi „mas” vagy „vegyes”;
  regi_vegyes_gepi a vak ítélő a régi elejét jónak látta, de az új teljes szövege benne van (p ≥ 0,9), de a régiben más is áll: idegen szócikk vagy Strong-mondat;
  regi_azonos      m ≥ 0,99 és p ≥ 0,97: a régi ugyanaz a szöveg (a 13 sor szókülönbsége kézzel is átnézve: legfeljebb egy utaló alcím helye);
  regi_kerdeses    minden más, ahol a vak ítélő a régit jónak látta;
  nincs_itelet     a sor nem volt a vak mintában.
"""
import collections, os, sys
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ITT)
import szaraz_proba as P  # noqa: E402
from lsj_vak_minta import tabla, J, GY  # noqa: E402
vak = {r['strong']: r for r in tabla('lsj_vak_itelet.tsv')}
nyers = J.nyers_tabla(os.path.join(GY, J.NYERS)); jav = P.javitotabla(GY)      # a módosuló sorokkal
ki = []
for r in tabla('lsj_kiserolap.tsv'):
    s = r['strong']
    if r['regi_proba_eredmeny'] == 'hibas':
        continue
    a, b = P.Elemzett(nyers[s]), P.Elemzett(jav[s]['szoveg'])
    m, p = min(P.gorog_fed(a, b), P.angol_fed(a, b)), min(P.gorog_fed(b, a), P.angol_fed(b, a))
    v = vak.get(s)
    v = v if v and v['masik_fajta'] == 'modul' else None
    if v is None:
        o = 'nincs_itelet'
    elif v['masik_itelet'] in ('mas', 'vegyes'):
        o = 'regi_hibas'
    elif m >= .99 and p >= .97:
        o = 'regi_azonos'
    elif p >= .9:
        o = 'regi_vegyes_gepi'
    else:
        o = 'regi_kerdeses'
    ki.append((s, r['osztaly'], r['modszer'], v['perseus_itelet'] if v else '-', v['masik_itelet'] if v else '-', '%.2f' % m, '%.2f' % p, o))
szoveg = (
    '# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_regi_alak.py | scope=a 84 nem sablonos régi LSJ-cella | forras=LSJ_teljes.tsv + lsj_forras_javitas.tsv + lsj_vak_itelet.tsv | ts=2026-12-23\n'
    + '\n'.join('\t'.join(x) for x in [('strong', 'osztaly', 'modszer', 'uj_vak', 'regi_vak', 'm_regi_az_ujban', 'p_uj_a_regiben', 'eredmeny')] + ki) + '\n')
with open(os.path.join(ITT, 'lsj_regi_alak.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(szoveg)
for k, n in sorted(collections.Counter((x[2], x[7]) for x in ki).items()):
    print(n, *k)
for x in ki:
    if x[7] not in ('regi_hibas',):
        print(*x)
