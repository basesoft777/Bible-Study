"""KI23.3 — az LSJ-javítótábla mind az 1024 sorának állapota egy helyen: lsj_zaras.tsv (a többi lsj_*.tsv listából; adatot nem ír).

allapot: `irhato` (a D62 betűje szerint) · `nem_hiba` (a régi szöveg azonos az újjal; kapitányi döntés, 2026-12-23) · `uritheto` (csak helykitöltő) · `nyitott` (név szerint, okkal).
"""
import collections, os, sys
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ITT)
from lsj_vak_minta import tabla, J, GY  # noqa: E402
from sornaplo import alap_commit  # noqa: E402
import lsj_elotag as EL  # noqa: E402  (KI23.3; a GY/eszkozok a lsj_vak_minta importjával kerül az útra)
import regi_proba as RP  # noqa: E402
import szaraz_proba as P  # noqa: E402
# a gazda ítélete (manual): a Macula vagy a Strong-szótár itt más szót vagy más tövet ad (MERES.md 5.)
ELLENTMOND = {'G0471', 'G0925', 'G1452', 'G2082', 'G2277', 'G3391', 'G4275', 'G4668',
              'G2046', 'G2442', 'G4483', 'G4833', 'G5315'}
# a gazda ítélete (manual, KI23.3): névvel nyitott sor, a régi cella marad
KEZI_NYITOTT = {'G3501': 'a régi cella a νέος és a νεώτερος Perseus-szócikkét is hordozza (mért: a régi szöveg 100%-a megvan a két '
                        'szócikkben, eng14#n70364 + eng14#n70613); a csere a νεώτερος szócikkét elvenné, ezért a régi cella marad',
                'G1857': 'a régi cella ugyanaz a szócikk (ἐξωτέρω), csak a modul torz címszava (ἐξωìτερος) áll előtte; a régi szöveg '
                         'próbája nem hibás, ezért a régi cella marad',
                 'G2908': 'a régi cellában nincs ψ, a csere új hibát vinne a nyers adatba (a forrás Beta-jele `y`, az átíró ψ-nek olvassa; a jod-olvasatra nincs tanú); a javítótábla mai sora marad (kapitányi döntés, 2026-12-25)',
                 'G2909': 'a régi cellában nincs ψ, a csere új hibát vinne a nyers adatba (a forrás Beta-jele `y`, az átíró ψ-nek olvassa; a jod-olvasatra nincs tanú); a javítótábla mai sora marad (kapitányi döntés, 2026-12-25)',
                 'G3627': 'a régi cellában nincs ψ, a csere új hibát vinne a nyers adatba (a forrás Beta-jele `y`, az átíró ψ-nek olvassa; a jod-olvasatra nincs tanú); a javítótábla mai sora marad (kapitányi döntés, 2026-12-25)'}
regi = {r['strong']: r for r in tabla('lsj_regi_alak.tsv')}
vak = {r['strong']: r for r in tabla('lsj_vak_itelet.tsv') if not r['csoport'].startswith('ep_')}
ki = []
for r in tabla('lsj_kiserolap.tsv'):
    s, m = r['strong'], r['modszer']
    e = regi[s]['eredmeny'] if s in regi else 'regi_hibas'
    uj = vak[s]['perseus_itelet'] if s in vak else '-'
    if e == 'regi_azonos':
        a = ('nem_hiba', 'a régi szöveg azonos az újjal' + ('; a szülőszócikk-jelzés nem kerül az adatba' if m == 'dontes_szulo' else ''))
    elif s in ELLENTMOND:
        a = ('nyitott', 'ellentmondó lemma-tanú')
    elif e == 'nincs_itelet':
        a = ('nyitott', 'a régi cella kevert, vak ítélet nincs')
    elif e == 'regi_kerdeses':
        a = ('nyitott', 'a régi alak hibája nem igazolt')
    elif uj not in ('-', 'sajat', 'szulo'):
        a = ('nyitott', 'az új szövegben idegen homográf is áll')
    elif m == 'gepi_lemma_egyezes':
        a = ('irhato', 'mért tanú; a régi cella pótszöveg')
    else:
        a = ('irhato', 'minden sora vakon megítélve, ez a sor jó (a szerkesztő, 2026-12-23: „Igen, elég”)')
    nevvel = dict(KEZI_NYITOTT, **EL.nyitott())
    if a[0] in ('irhato', 'nem_hiba') and s in nevvel:
        a = ('nyitott', nevvel[s])
    ki.append((s, r['tipus'], m) + a)
for r in tabla('lsj_potszoveg.tsv'):
    ki.append((r['strong'], 'nincs_szocikk', '-', r['allapot'], r['ok'] + ('; a szerkesztő, 2026-12-23: „Igen, törölhető”' if r['allapot'] == 'uritheto' else '')))
assert len(ki) == 1024 == len({x[0] for x in ki})
# Mindhárom lista szövege az írásra nyitás előtt áll össze (az `alap_commit` és az ellenőrzések itt állhatnak meg):
# hibánál egyik fájl sem változik.
zaras_szoveg = ('# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_zaras.py | scope=adat/lsj_forras_javitas.tsv 1024 sora | forras=lsj_kiserolap, lsj_regi_alak, lsj_vak_itelet, lsj_nincs_szocikk | ts=2026-12-23\n'
    + '\n'.join('\t'.join(x) for x in [('strong', 'tipus', 'modszer', 'allapot', 'ok')] + sorted(ki)) + '\n')
for k, n in sorted(collections.Counter((x[3], x[4], x[2] if x[1] != 'nincs_szocikk' else '-') for x in ki).items()):
    print(n, *k, sep=' | ')

# a beadandó csere-lista: az `irhato` sorok a lsj_csere.tsv-ből; a nem sablonos régi cellánál a régi alak kézi ítéletével
jo = {x[0]: x for x in ki if x[3] == 'irhato'}
sorok = tabla('lsj_csere.tsv')
J_JAV, eredmeny = P.javitotabla(GY), []      # a mai tábla + a módosuló sorok
ARANY = '%.1f' % (4271 * 1000 // 4274 / 10)     # a hibafajtán (egy szócikkes kulcs) mért arány, lefelé kerekítve (MERES.md 5.)
fej = list(sorok[0])
csere_reszek = ['# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_zaras.py | scope=a lsj_zaras.tsv `irhato` perseus_* sorai | forras=lsj_csere.tsv + lsj_vak_itelet.tsv + lsj_regi_alak.tsv | alap=%s | ts=2026-12-23\n' % alap_commit('konkordancia/LSJ_teljes.tsv') + '\t'.join(fej) + '\n']
for r in sorok:
    s = r['kulcs'].split('=')[1]
    if s not in jo:
        continue
    # KI23.3: a hibás Perseus-előtag javítva a cellába kerülő szövegben; az eredménytábla a nyers Perseus-szöveg marad
    r['uj'], r['indok'] = EL.javit(s, r['uj']), EL.indoklas(s, r['indok'])
    r['regi_proba'] = RP.lsj_mezo(s, r['regi'], r['uj'])[1]      # soronként mérve
    perseus = EL.nyers(s, J_JAV[s]['szoveg'])      # a javítótábla a beírás után már javított: a tanúszöveg a nyers Perseus
    idezet = EL.idezet(s, perseus)[:80].strip()      # két szócikkes sornál is a cellába kerülő szöveg eleje
    assert '::' not in idezet and ';;' not in idezet, s
    r['tanuk'] = 'PERSEUS_XML@%s::%s::igazol::%s' % (ARANY, r['kulcs'], idezet)
    if EL.tanu(s):
        r['tanuk'] += ' ;; ' + EL.tanu(s)
    eredmeny.append((r['kulcs'], s, J_JAV[s]['modszer'], J_JAV[s]['perseus_azonosito'], perseus))
    csere_reszek.append('\t'.join(r[o] for o in fej) + '\n')
assert set(EL.javitasok()) <= set(jo), sorted(set(EL.javitasok()) - set(jo))      # egy javítás sem maradhat ki csendben
# a mért tanú eredménytáblája (mert_tanuk.tsv `ut`): soronként a Perseus-szócikk szövege, a javított sor kulcsával
eredmeny_szoveg = ('# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_zaras.py | scope=a beadandó LSJ-sorok | forras=PerseusDL/lexica@1c34cdf756c63cf37db61bd366d733431dbd7aa0 (a módosuló sorok: lsj_javitosor_valtozas.tsv) | ts=2026-12-23\n'
    + '\n'.join('\t'.join(x) for x in [('kulcs', 'strong', 'modszer', 'perseus_azonosito', 'szoveg')] + eredmeny) + '\n')
for nev, szoveg in (('lsj_zaras.tsv', zaras_szoveg), ('lsj_csere_irhato.tsv', ''.join(csere_reszek)),
                    ('lsj_perseus_eredmeny.tsv', eredmeny_szoveg)):
    with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
print('beadandó csere:', len(jo))
