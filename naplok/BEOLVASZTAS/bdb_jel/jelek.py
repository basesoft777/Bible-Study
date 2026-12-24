"""jelek.py — a BDB futás közbeni jeljavításai tételes listába (írás nélkül), a mai adaton.

  python jelek.py [--gyoker <fa>]      # jel_valtozasok.tsv, jel_nyitott.tsv, osszeg a kimeneten
Két élő szabály dolgozik ma ugyanazon a jelen: a lapgené (`kartya.rovidites`, `takaritas`, `belso_jelek_torlese`,
`digitalizalas_jelei`) és az olvasóé (`szokartya_szoveg.geresh_javit`). Változás csak ott, ahol a szabály egyértelmű; ahol a kettő
mást mond, vagy a törlés kiesett szót takar, a hely név szerint nyitott. A rövidítőjel (geres) új helye csak tanúval változás:
a rövidített betűk (az elöljárók nélkül) a szócikk címszavának valódi kezdete (Strong-szótár vagy a szócikk feje), vagy az önálló
„י” (Jahve; DT-F131z), és a futam más szava nem felel meg ugyanennek. A szkript nem ítél: a csoportot és a tanút adja meg."""
import argparse
import collections
import os
import re
import sys
import unicodedata

from kozos import ITT, REPO, cella_hash, fajl_hash, ir, szotarak, tabla

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', default=REPO)
a = p.parse_args()
sys.path[:0] = [os.path.join(a.gyoker, 'eszkozok', 'olvaso_szerver'), os.path.join(a.gyoker, 'eszkozok')]
import bdb_rovidites as BR  # noqa: E402
import szokartya_szoveg as Z  # noqa: E402

G = Z.GERES
B, J = Z.BETU, Z.JEL
EN, FO, HU = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', 'adat/bdb_szakasz_hu.tsv'


def betui(szo):
    zaro = str.maketrans('ךםןףץ', 'כמנפצ')
    return ''.join(c for c in unicodedata.normalize('NFD', szo) if 'א' <= c <= 'ת').translate(zaro)


CIMSZO = collections.defaultdict(set)
_f, _s = tabla(a.gyoker, 'konkordancia/Strong_szotar.tsv')
for _r in _s:
    if len(_r) > 1 and _r[0].startswith('H') and betui(_r[1]):
        CIMSZO[_r[0]].add(betui(_r[1]))
_f, _s = tabla(a.gyoker, EN)
for _r in _s:
    if _r[_f.index('utvonal')] == 'fej':
        _m = re.search('[%s][%s%s]*' % (B, B, J), _r[_f.index('szoveg')])
        if _m and len(betui(_m.group(0))) > 1:
            CIMSZO[_r[0]].add(betui(_m.group(0)))


def rovid(szo, strong):
    """A szó a címszó rövidítése lehet-e: elöljárók (ו, ה, ב, כ, ל, מ, ש) után a címszó valódi kezdete."""
    b = betui(szo)
    for k in range(len(b)):
        if any(c.startswith(b[k:]) and c != b[k:] for c in CIMSZO[strong]):
            return True
        if b[k] not in 'והבכלמש':
            return False
    return False


_SZO = re.compile('[%s][%s%s]*' % (B, B, J))


def tanu(s, i, uj, strong):
    """A rövidítőjel új helyének tanúja, vagy '' (nincs). `uj`: a hely új szövege, benne a geres a rövidített szó után."""
    szo = re.search('([%s][%s%s]*)%s' % (B, B, J, G), uj)
    if not szo:
        return ''
    szo = szo.group(1)
    if betui(szo) == 'י':
        return 'döntés: DT-F131z (י׳ = Jahve)'
    if not rovid(szo, strong):
        return ''
    # a futam (héber szavak, köztük szóköz vagy kötőjel) más, geres nélküli szava is lehet-e a rövidítés
    k = i
    while k > 0 and re.match('[%s%s%s%s ]' % (B, J, G, Z.MAQQEF), s[k - 1]):
        k -= 1
    v = re.compile('[%s%s%s%s ]*' % (B, J, G, Z.MAQQEF)).match(s, k).end()
    mas = [m.group(0) for m in _SZO.finditer(s, k, v) if betui(m.group(0)) != betui(szo) and rovid(m.group(0), strong)]
    return '' if mas else 'címszó: %s' % '/'.join(sorted(CIMSZO[strong]))


def geres_helyek(s):
    """[(csoport, kezd, veg, uj vagy None)] minden szó elején álló geresre."""
    ki = []
    # hova teszi az olvasó: a szabályok külön-külön, az eredeti szövegen
    r1 = {m.end() - 1: m for m in Z._R1.finditer(s)}
    r2 = {m.start(): m for m in Z._R2.finditer(s)}
    lap = {m.start(): m for m in BR.ROVIDITES_RE.finditer(s)}
    r0 = {m.end() - 1: m for m in Z._R0.finditer(s)}
    olv = Z.geresh_javit(s)
    for m in re.finditer(r'(?<![%s%s])%s(?=[%s])' % (B, J, G, B), s):
        i = m.start()
        if i in r0:
            x = r0[i]
            ki.append(('G0: a rafe a kötőjel helyén, a geres a következő szó előtt', x.start(), x.end(),
                       x.group(1) + Z.MAQQEF + x.group(2) + G + x.group(3), False))
        elif i in r1:
            x = r1[i]
            uj = x.group(1) + G + x.group(2)
            if i in lap:
                ki.append(('X1: a lapgen a következő, az olvasó a megelőző szóhoz teszi', x.start(), lap[i].end(), uj + lap[i].group(1), True))
            else:
                ki.append(('G2: a megelőző rövid szó rövidítőjele', x.start(), x.end(), uj, False))
        elif i in lap:
            ki.append(('G1: egybetűs rövidítés, mindkét szabály szerint', i, lap[i].end(), lap[i].group(1) + G, False))
        elif i in r2:
            ki.append(('G3: két-három betűs rövidítés, csak az olvasó szabálya', i, r2[i].end(), r2[i].group(1) + G, False))
        else:
            v = re.compile('%s[%s%s]+' % (G, B, J)).match(s, i)
            ki.append(('X2: a futamban álló egybetűs szó kapná (R3), vagy egyik szabály sem mozdítja', i, v.end(), '', True))
    return ki, olv


IRASJEL = [('I1: szóköz a záró zárójel előtt, héber betű vagy szám után', re.compile(r'(?<=[א-ת%s%s\d])\s+\)' % (J, G)), ')', False),
           ('X6: szóköz más írásjel előtt (kiesett szó helye vagy hármaspont lehet)', re.compile(r'(?<=\S)\s+([,.;:]|(?<![א-ת%s%s\d]\s)\))' % (J, G)), r'\1', True),
           ('X7: dupla vessző (a szavak közti vessző elcsúszott, vagy szó esett ki)', re.compile(r',\s*,'), ',', True),
           ('X8: dupla pontosvessző', re.compile(r';\s*;'), ';', True),
           ('X9: írásjel a záró zárójel előtt (elcsúszott vessző vagy kiesett szó)', re.compile(r'(?<=[^\s(;,·])\s*[;,·]\s*\)'), ')', True),
           ('X10: írásjel a nyitó zárójel után (kiesett szó helye lehet)', re.compile(r'\(\s*[;,·]\s*(?=[^\s)])'), '(', True),
           ('X3: üres zárójel (kiesett szó helye lehet)', re.compile(r'\(\s*[;,·]?\s*\)'), '', True)]


def irasjel(s):
    ki = []
    for nev, rx, uj, nyitott in IRASJEL:
        for m in rx.finditer(s):
            # a vessző előtt eltűnt szó: a „[…]” jel hiányozhat (héber vagy arab futam nélküli „( צְרַר, )”)
            ki.append((nev, m.start(), m.end(), m.expand(uj), nyitott))
    return ki


def egyeb(s):
    ki = []
    for m in re.finditer(r'[%s][%s]{2,}' % (B, J), s):
        k = unicodedata.normalize('NFD', m.group(0))
        if k != m.group(0) and len(k) == len(m.group(0)):
            ki.append(('J1: a kombináló jelek sorrendje nem szabványos', m.start(), m.end(), k, False))
    for m in re.finditer('[%s%s]*%s[%s%s]*' % (B, J, Z.RAFE, B, J), s):
        ki.append(('X4: rafe (elveszett kötőjel nyoma lehet); a lap ma törli', m.start(), m.end(), '', True))
    for m in re.finditer(r'_\d+', s):
        ki.append(('X5: belső számláló („_79”); a lap egy részét ma törli', m.start(), m.end(), '', True))
    return ki


def ket_jel(s, k, v):
    """X11: a futam előtt árva ׳ áll (szóközzel, nyitó zárójellel vagy anélkül), és a hátsó (elcsúszott) jel után rövid héber szó következik:
    két rövidített szó, két elcsúszott jel. Az elülső a kötött szóé, a hátsó a következőé (vak minta, 2026-12-24)."""
    g = s.find(G, k, v)
    i = k
    while i > 0 and re.match(r'[%s%s%s%s \(\[]' % (B, J, Z.RAFE, Z.MAQQEF), s[i - 1]):
        i -= 1
    if g < 0 or i == 0 or s[i - 1] != G or i - 1 == g or (i > 1 and re.match('[%s%s%s]' % (B, J, Z.RAFE), s[i - 2])):
        return False
    m = _SZO.match(s, g + 1)
    return bool(m) and len(betui(m.group(0))) <= 3


def vak_igazolt():
    """A vakon egyenként megítélt és igazolt helyek (`vak/eredmeny_jel2.tsv`)."""
    ut = os.path.join('vak', 'eredmeny_jel2.tsv')
    return {(r['kulcs'], r['elofordulas'], r['regi']) for r in szotarak(ITT, ut) if r['egyezik'] == 'igen'}


def fo():
    valt, nyit, db = [], [], collections.Counter()
    igazolt = vak_igazolt()
    for rel, mezo in ((EN, 'szoveg'), (FO, 'forditas_hu')):
        fej, sorok = tabla(a.gyoker, rel)
        i = {n: k for k, n in enumerate(fej)}
        for r in sorok:
            if rel == FO:
                if r[i['szotar']] != 'BDB' or r[i['mezo']] != 'forditas_hu':
                    continue
                kulcs = 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (
                    r[i['strong']], r[i['entry_id']], r[i['jelentes_szam']])
            else:
                kulcs = 'strong=%s|sorszam=%s' % (r[i['strong']], r[i['sorszam']])
            s = r[i[mezo]]
            if not s:
                continue
            h = cella_hash(s)
            g, _olv = geres_helyek(s)
            g = [(n, k, v, u, x, '' if x or not u else tanu(s, k, u, r[i['strong']])) for n, k, v, u, x in g]
            g = [(n if x or t else n.replace('G', 'N', 1) + ' — nincs tanú', k, v, u, x or not t, t) for n, k, v, u, x, t in g]
            e = [(n, k, v, u, x, '' if x else 'alaki') for n, k, v, u, x in irasjel(s) + egyeb(s)]
            for nev, k, v, uj, nyitott, tan in sorted(g + e, key=lambda x: (x[1], x[0])):
                regi = s[k:v]
                if not nyitott and uj == regi:
                    continue
                elof = s[:k].count(regi) + 1 if regi else 1
                if not nyitott and nev.startswith('G'):
                    if ket_jel(s, k, v):
                        nev, nyitott = 'X11: két rövidített szó, két elcsúszott jel (%s)' % nev[:2], True
                    elif nev.startswith('G0') and (kulcs, str(elof), regi) not in igazolt:
                        nev, nyitott = 'X12: G0, vakon nem igazolt', True
                db[(nev, rel)] += 1
                db[(nev, rel, 'cella', kulcs)] = 1
                sor = [nev, rel, kulcs, mezo, elof, regi, uj or '—', s[max(0, k - 40):v + 30], tan or '—', h]
                (nyit if nyitott else valt).append(sor)
    fej = ['csoport', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'kornyezet', 'tanu', 'cella_hash']
    forras = 'jelek.py + ' + ', '.join('%s@%s' % (r, fajl_hash(a.gyoker, r)[:12]) for r in (EN, FO))
    ir('jel_valtozasok.tsv', 'a teljes BDB, angol és magyar réteg', fej, valt, forras)
    ir('jel_nyitott.tsv', 'a teljes BDB, angol és magyar réteg', fej, nyit, forras)
    ir('jel_felretett.tsv', 'a teljes BDB, angol és magyar réteg; a beadható listából félretett jelek', fej + ['miert'],
       [r + ['alaki osztályra vár' if r[0].startswith('G') else 'a kapu ma nem fogadja: nincs hozzá alaki szabály (%s)' % r[0][:2]]
        for r in valt], forras)
    print('| Csoport | angol hely (cella) | magyar hely (cella) |\n|---|---|---|')
    for nev in sorted({k[0] for k in db}):
        c = [sum(1 for k in db if len(k) == 4 and k[0] == nev and k[1] == rel) for rel in (EN, FO)]
        print('| %s | %d (%d) | %d (%d) |' % (nev, db[(nev, EN)], c[0], db[(nev, FO)], c[1]))
    # hány geres-hely marad elöl az olvasóban, és hány cellát ír át ma futás közben az olvasó
    print('változás összesen: %d hely, nyitott: %d hely' % (len(valt), len(nyit)))


if __name__ == '__main__':
    fo()
