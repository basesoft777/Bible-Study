"""probasertes.py — a versszám-átváltás próbasértései (a terv 4. szakaszának 7. pontja) a javított másolaton: mindnek buknia kell.

  python probasertes.py --elotte <fa> --utana <fa> --kep-elotte a.json --kep-utana b.json"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

import kozos  # noqa: F401  (utf-8 kimenet)

p = argparse.ArgumentParser(description=__doc__)
for x in ('elotte', 'utana', 'kep-elotte', 'kep-utana'):
    p.add_argument('--' + x, required=True)
a = p.parse_args()
VJ = 'adat/bdb_vers_jelentes.tsv'
rossz = []


def jelent(nev, jo_, mit):
    print('%s: %s (%s)' % ('rendben' if jo_ else 'HIBA', nev, mit))
    if not jo_:
        rossz.append(nev)


def merce(vj=None, kep=None):
    cmd = [sys.executable, os.path.join(kozos.ITT, 'osszevet.py'), '--elotte', a.elotte, '--utana', a.utana, '--kep-elotte',
           a.kep_elotte, '--kep-utana', kep or a.kep_utana, '--csak-merce'] + (['--vj-utana', vj] if vj else [])
    r = subprocess.run(cmd, capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    ki = r.stdout.decode('utf-8').replace('\r', '')
    if 'MÉRCE:' not in ki:
        raise SystemExit('HIBA: a mérce nem futott le: %s' % r.stderr.decode('utf-8', 'replace')[-1500:])
    return r.returncode, [x[6:170] for x in ki.split('\n') if x.startswith('HIBA:')]


kod, h = merce()
if kod:
    raise SystemExit('HIBA: a mérce már sértés nélkül is bukik: %s' % h)
print('sértés nélkül: a mérce teljesül')
tmp = tempfile.mkdtemp()


def tablaval(nev, valt):
    """A `valt(sor)` az első illő sort módosítja; a mércének buknia kell."""
    ut, kesz = os.path.join(tmp, 'vj.tsv'), False
    with open(os.path.join(a.utana, VJ), encoding='utf-8', newline='') as f, open(ut, 'w', encoding='utf-8', newline='') as g:
        for x in f:
            m = x.rstrip('\n').split('\t')
            if not kesz and not x.startswith('#') and len(m) > 12 and valt(m):
                kesz, x = True, '\t'.join(m) + '\n'
            g.write(x)
    if not kesz:
        raise SystemExit('HIBA: a próbasértésnek nem volt sora: %s' % nev)
    kod, h = merce(vj=ut)
    jelent(nev, kod != 0, h[0] if h else '—')


def regi(m):
    if m[6] == 'Préd 4:17' and m[8] == 'atkulcsolt_verstabla':
        m[7], m[8], m[12] = '', 'nincs_karoli', 'nincs_karoli'
        return True


def lovas(m):
    if m[0] == 'H5483' and m[6] == 'Neh 7:68':
        m[7], m[8], m[12] = 'Neh 7:69', 'atkulcsolt_verstabla', ''
        return True


def ujra(m):
    if m[6] == 'Préd 5:12' and m[7] == 'Préd 5:13':
        m[7] = 'Préd 5:14'
        return True


def szoveg(m):
    if m[6] == 'Préd 5:12':
        m[4] = m[4].replace('5:12', '5:13')
        return True


tablaval('régi `nincs_karoli` sor visszatéve', regi)
tablaval('lovas hely átírva', lovas)
tablaval('már átváltott szám a táblában újra eltolva', ujra)
tablaval('a tábla más mezője (`nyers`) átírva', szoveg)


def keppel(nev, strong, regi_, uj):
    with open(a.kep_utana, encoding='utf-8') as f:
        k = json.load(f)
    if regi_ not in k['cikk'][strong]:
        raise SystemExit('HIBA: a próbasértés szövege nincs a cikkben: %s %s' % (strong, regi_))
    k['cikk'][strong] = k['cikk'][strong].replace(regi_, uj, 1)
    ut = os.path.join(tmp, 'kep.json')
    with open(ut, 'w', encoding='utf-8') as f:
        json.dump(k, f, ensure_ascii=False)
    kod, h = merce(kep=ut)
    jelent(nev, kod != 0, h[0] if h else '—')


keppel('a cikk szövege a számon kívül változik', 'H7451', 'rossz', 'gonosz')
# --- a felismerő és az átváltó függvény a másolat kódjával, a régi mintával összevetve
sys.path[:0] = [os.path.join(os.path.abspath(a.utana), 'eszkozok'), os.path.join(os.path.abspath(a.utana), 'eszkozok', 'olvaso_szerver')]
os.chdir(a.utana)
import re  # noqa: E402
import lexikon_general as LG  # noqa: E402
from lapgen.bemenet import kartya as K  # noqa: E402

T = LG.KaroliTerkep({('Hós', '2', '25'): ('2', '22'), ('Náh', '2', '14'): ('2', '13'), ('Préd', '5', '1'): ('5', '2'),
                     ('Préd', '5', '2'): ('5', '3'), ('Zak', '2', '13'): ('2', '9'), ('2Sám', '19', '1'): ('18', '33'),
                     ('Préd', '10', '1'): ('9', '21'), ('Préd', '10', '10'): ('10', '7'), ('1Krón', '12', '5'): ('12', '4')})
T.tartalek = set(T) - {('Zak', '2', '13')}
REGI = re.compile(r'(?P<k>(?<![\w])(?:[1-5])?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6})\s(?P<c>\d{1,3}):(?P<v>\d{1,3})(?![\d:])'
                  r'|(?<![\w:.])(?P<c2>\d{1,3}):(?P<v2>\d{1,3})(?![\d:])|(?<=, )(?P<v3>\d{1,3})(?![\d:])')
ESETEK = [('kettőspontos alak', 'Hós 2:25: x', 'Hós 2:22 (héber számozás: 2:25): x', True),
          ('szóközös alak', 'Náh 2 :14; x', 'Náh 2:13 (héber számozás: 2:14); x', True),
          ('a Siralmak száma az előző könyvé', 'Zak 9:9; JSir 2:13; x', 'Zak 9:9; JSir 2:13; x', True),
          ('nyelvtani személy versnek véve', '2Sám 19:20, 1. egyes szám', '2Sám 19:20, 1. egyes szám', True),
          ('folytatás más fejezetből', 'Préd 10:1, 10', 'Préd 9:21 (héber számozás: 10:1), 10:7 (héber számozás: 10:10)', False),
          ('más kiadás száma', '1Krón 12:4 (van d. H. 12:5)', '1Krón 12:4 (van d. H. 12:5)', False)]


for nev, be, var, regivel in ESETEK:
    ki = LG.karoli_szamozas(be, T)
    jelent('a jó kód a(z) „%s” esetet kezeli' % nev, ki == var, ki)
    if regivel:
        uj, LG._HIV_TOK = LG._HIV_TOK, REGI
        ki = LG.karoli_szamozas(be, T)
        LG._HIV_TOK = uj
        jelent('régi felismerő: %s' % nev, ki != var, ki)
egyszer = LG.karoli_szamozas('Préd 5:1; 5:2, 1', T)
jelent('átváltott szöveg újra átváltva: változatlan', LG.karoli_szamozas(egyszer, T) == egyszer, egyszer)
jo = LG.atvaltott
LG.atvaltott = lambda *x: False
ketszer = LG.karoli_szamozas(egyszer, T)
LG.atvaltott = jo
jelent('az őr nélkül a kétszeres átváltás elromlana', ketszer != egyszer, ketszer[:80])
jelent('a lapgen és a lexikon_general felismerője azonos', LG._HIV_TOK.pattern == K._HIV_TOK.pattern, 'minta')
print('próbasértés: %s' % ('HIBA: %s' % rossz if rossz else 'mind rendben'))
sys.exit(1 if rossz else 0)
