#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beir_ismert.py — a nyolcadik beírás: a szerkesztő által jóváhagyott ismert javítások listája (F241-KI23.26). Új szöveget nem ír.

    python …/foproba/beir_ismert.py --mikor elotte|proza_utan [--szotari-ki FÁJL]          próba, a repóba nem ír
    python …/foproba/beir_ismert.py --mikor elotte|proza_utan --ir                          beírás; bármely eltérésnél semmi nem íródik

Bemenet: naplok/BEOLVASZTAS/ismert/csere.tsv (`elotte`), ill. csere_proza_utan.tsv (`proza_utan`: olyan mondat, amelyet a próza-lépés ír be
előbb). Alak: a közös beolvasztó cserelistájáé; kötelező oszlop: `tabla`, `kulcs`, `mezo`, `regi`, `uj`; az `elofordulas` (k/n) hiánya 1/1.
Három út, a `tabla` szerint:
  szótári   amit a beolvaszt.py ír (BDB, Thayer, LSJ …): itt nem íródik; `--szotari-ki` a sorait külön cserefájlba teszi, tanúkapuval megy be
  táblasor  más adat/*.tsv és a naplok/*_blokkok.tsv: a `kulcs` (`oszlop=érték|…`) pontosan egy sort jelöl, a `regi` a cellában n-szer áll
  próza     motivumok/*.md: `kulcs` `sor=N` vagy `-` (az egész fájl); a `regi` ott n-szer áll
Megáll (egy sort sem ír): nem egyező régi szöveg, nem egyértelmű kulcs, generált fájl, ismeretlen út; a jelölés 28 zárt sorának angol szövege
(az `olvasott_frissit.py` az `ismert` láncot nem ismeri); a két cikk olyan új mondata, amelynek nincs ítélete (a próza zárása ott állna meg):
ezek az ismert/allitasok_potlas.tsv-be valók, a forrássoraik a proza_forras_potlas.tsv-be; mindkettőt ez a szkript fűzi a KI16.8 tábláihoz.
Az utolsó sora a futólap várt záró sora (vart.tsv). TSV: split('\\t'), '\\t'.join."""
import argparse
import os
import re
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [os.path.join(GY, 'eszkozok'), os.path.join(GY, 'eszkozok', 'beolvaszto'), os.path.join(GY, 'eszkozok', 'minoseg')]
import beolvaszt as B  # noqa: E402
import minoseg as M  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lista_meret as LM  # noqa: E402

I = 'naplok/BEOLVASZTAS/ismert/'
K = 'naplok/KI16_8_ELOKESZITES/'
LISTA = {'elotte': I + 'csere.tsv', 'proza_utan': I + 'csere_proza_utan.tsv'}
POTLAS = ((I + 'allitasok_potlas.tsv', K + 'allitasok.tsv'), (I + 'proza_forras_potlas.tsv', K + 'proza_forras_bemenet.tsv'))
KELL = ('tabla', 'kulcs', 'mezo', 'regi', 'uj')
ZART = 'naplok/F241_KI23_21_JELOLES/olvasott_folytatas.tsv'
ELOF = 'adat/elofordulasok.tsv'
KET_CIKK = ('HAMART-001', 'ISTENTISZT-001')


class Fa:
    """A fa fájljai soronként; a CRLF-es fájl a saját sorvégével íródik vissza."""

    def __init__(self, gy):
        self.gy, self.t, self.eredeti, self.crlf = gy, {}, {}, set()

    def ut(self, rel):
        return os.path.join(self.gy, *rel.split('/'))

    def __call__(self, rel):
        if rel not in self.t:
            with open(self.ut(rel), encoding='utf-8', newline='') as f:
                s = f.read()
            if '\r\n' in s:
                self.crlf.add(rel)
                s = s.replace('\r\n', '\n')
            self.t[rel] = s.split('\n')
            self.eredeti[rel] = list(self.t[rel])
        return self.t[rel]

    def valtozott(self):
        return sorted(x for x in self.t if self.t[x] != self.eredeti[x])

    def ir(self):
        for rel in self.valtozott():
            with open(self.ut(rel), 'w', encoding='utf-8', newline='') as f:
                f.write(('\r\n' if rel in self.crlf else '\n').join(self.t[rel]))


def tabla(sorok):
    """-> (fejléc, [(sorindex, mezők)]) a `#` és az üres sorok nélkül."""
    m = [(i, x.split('\t')) for i, x in enumerate(sorok) if x and not x.startswith('#')]
    return m[0][1], m[1:]


def lista(fa, rel):
    fej, s = tabla(fa(rel))
    hiany = [x for x in KELL if x not in fej]
    if hiany:
        raise SystemExit('HIBA: %s: hiányzó oszlop: %s (kell: %s)' % (rel, ', '.join(hiany), ', '.join(KELL)))
    for i, x in s:
        if len(x) != len(fej):
            raise SystemExit('HIBA: %s %d. sor: %d mező, a fejléc %d' % (rel, i + 1, len(x), len(fej)))
    return fej, [dict(zip(fej, x), _sor=i + 1) for i, x in s]


def ut_fajta(r):
    """szotari | tablasor | proza | None (nem írható)."""
    t = r['tabla']
    if '..' in t or '\\' in t:
        return None
    if re.fullmatch(r'motivumok/[A-Z]+-\d+\.md', t):
        return 'proza'
    try:
        B.tabla_csalad(t, r['kulcs'])
        return 'szotari'
    except B.Hiba:
        pass
    return 'tablasor' if re.fullmatch(r'adat/[^/]+\.tsv|naplok/[^/]+_blokkok\.tsv', t) else None


def cserel(szoveg, r):
    """-> (új szöveg, None) vagy (None, a baj)."""
    m = re.fullmatch(r'(\d+)/(\d+)', r.get('elofordulas') or '1/1')
    if not m or not 1 <= int(m[1]) <= int(m[2]):
        return None, 'hibás `elofordulas`: %s' % r.get('elofordulas')
    if not r['regi'] or r['regi'] == r['uj']:
        return None, 'üres `regi`, vagy a `regi` és az `uj` azonos'
    p, hely = szoveg.find(r['regi']), []
    while p >= 0:
        hely.append(p)
        p = szoveg.find(r['regi'], p + 1)
    if len(hely) != int(m[2]):
        return None, 'a régi szöveg %d-szer áll, nem %s-szer' % (len(hely), m[2])
    p = hely[int(m[1]) - 1]
    return szoveg[:p] + r['uj'] + szoveg[p + len(r['regi']):], None


def beir(fa, r, fajta):
    """Egy csere a memóriában. -> a baj vagy None."""
    s = fa(r['tabla'])
    if fajta == 'proza':
        m = re.fullmatch(r'sor=(\d+)', r['kulcs'])
        if not m and r['kulcs'] not in ('', '-'):
            return 'a próza kulcsa `sor=N` vagy `-`'
        if m and not 1 <= int(m[1]) <= len(s):
            return 'nincs ilyen sor'
        uj, baj = cserel(s[int(m[1]) - 1] if m else '\n'.join(s), r)
        if baj:
            return baj
        if m:
            s[int(m[1]) - 1] = uj
        else:
            s[:] = uj.split('\n')
        return None
    if '_blokkok.' not in r['tabla'] and any('GENERÁLT' in x for x in s[:3]):
        return 'generált fájl kézzel nem írható'
    fej, sorok = tabla(s)
    felt = dict(x.partition('=')[::2] for x in r['kulcs'].split('|'))
    if r['mezo'] not in fej or any(o not in fej for o in felt):
        return 'nincs ilyen oszlop'
    jo = [(i, x) for i, x in sorok if len(x) == len(fej) and all(x[fej.index(o)] == e for o, e in felt.items())]
    if len(jo) != 1:
        return 'a kulcs %d sorra illik' % len(jo)
    i, x = jo[0]
    uj, baj = cserel(x[fej.index(r['mezo'])], r)
    if baj:
        return baj
    x[fej.index(r['mezo'])] = uj
    s[i] = '\t'.join(x)
    return None


def mondatok(fa, regi):
    """A két cikk mondatai a próza zárásának saját bontójával: {(motívum, kapcsolodas-e, mondat)}; `regi`: az eredeti állapoton."""
    sys.path.insert(0, fa.ut(K.rstrip('/')))
    import egysegek as EG

    def t(rel):
        mai = fa(rel)
        return fa.eredeti[rel] if regi else mai
    ki, mappa = set(), EG.MAPPA
    with tempfile.TemporaryDirectory() as d:
        EG.MAPPA = d
        for m in KET_CIKK:
            with open(os.path.join(d, m + '.md'), 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(t('motivumok/%s.md' % m)))
            ki |= {(m, False, x[2]) for x in EG.motivum_mondatok(m)}
    EG.MAPPA = mappa
    fej, s = tabla(t(ELOF))
    a, c = fej.index('id'), fej.index('kapcsolodas')
    return ki | {(x[a], True, mo) for _i, x in s if x[a] in KET_CIKK for mo in EG.P.mondatok(x[c])}


def itelt_mondatok(fa):
    """Amit a KI16.8 zárása ismer: az ítéletek mondatai (a pótlás már hozzáfűzve) és a javaslatok új mondatai."""
    import egysegek as EG
    fej, s = tabla(fa(K + 'allitasok.tsv'))
    ki = {(d['motivum'], d['hely'] == 'kapcsolodas', d['allitas']) for d in (dict(zip(fej, x)) for _i, x in s)}
    kapcs = {d['azonosito']: d['hely'] == 'kapcsolodas' for d in (dict(zip(fej, x)) for _i, x in s)}
    fej, s = tabla(fa(K + 'javasolt_mondatok.tsv'))
    for d in (dict(zip(fej, x)) for _i, x in s):
        ki |= {(d['motivum'], kapcs.get(d['azonosito'], False), x) for x in EG.P.mondatok(d['uj_mondat'])}
    return ki


def potol(fa):
    """A pótló ítéletek és forrássorok hozzáfűzése a KI16.8 tábláihoz. -> (hozzáfűzött sorok száma, bajok)."""
    n, baj = 0, []
    for honnan, hova in POTLAS:
        if not os.path.exists(fa.ut(honnan)):
            continue
        fej, s = tabla(fa(honnan))
        cel = fa(hova)
        cfej, cs = tabla(cel)
        van = {tuple(x) for _i, x in cs}
        if fej != cfej or any(len(x) != len(cfej) for _i, x in s):
            baj.append('%s: a fejléc vagy a mezőszám nem a(z) %s tábláé' % (honnan, hova))
            continue
        uj = ['\t'.join(x) for _i, x in s if tuple(x) not in van]
        veg = max(i for i, x in enumerate(cel) if x) + 1
        cel[veg:veg] = uj
        n += len(uj)
    return n, baj


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--mikor', choices=tuple(LISTA), required=True)
    ap.add_argument('--gyoker', default=GY)
    ap.add_argument('--szotari-ki', help='a szótári sorok külön cserefájlja (a beolvaszt.py bemenete), a repón kívül')
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args(argv)
    fa = Fa(os.path.abspath(a.gyoker))
    if a.mikor == 'proza_utan' and not os.path.exists(fa.ut(LISTA[a.mikor])):
        print('nincs próza utáni lista\ncsere: 0, táblasor: 0, próza: 0, szótári: 0, pótlás: 0, hiba: 0')
        return 0
    if a.mikor == 'elotte':
        meret = LM.bajok(fa.gy, [LISTA[a.mikor]])
        print('\n'.join(('' if 'kitöltetlen' in x else 'HIBA: ') + x for x in meret) or 'a lista sorszáma a várt')
        if any('kitöltetlen' not in x for x in meret):
            return 1
    fej, sorok = lista(fa, LISTA[a.mikor])
    zart = {tuple(x[:2]) for _i, x in tabla(fa(ZART))[1] if x[2] == 'folytatas'} if os.path.exists(fa.ut(ZART)) else set()
    hiba, szotari, db, mert = [], [], dict(tablasor=0, proza=0), set()
    for r in sorok:
        hely = '%d. sor, %s %s' % (r['_sor'], r['tabla'], r['kulcs'][:80])
        fajta = r['_fajta'] = ut_fajta(r)
        if not fajta or not os.path.exists(fa.ut(r['tabla'])):
            hiba.append('%s: ezt a fájlt a lista nem írhatja (kód és új táblasor: kódcommit, ill. adatfolt)' % hely)
        elif fajta == 'szotari':
            szotari.append(r)
            k = dict(x.partition('=')[::2] for x in r['kulcs'].split('|'))
            if r['tabla'] == 'adat/bdb_szakaszok.tsv' and r['mezo'] in ('szoveg', 'jel') and (k.get('strong'), k.get('sorszam')) in zart:
                hiba.append('%s: a jelölés zárt, olvasott sora: előbb az olvasott_frissit.py `LANCOK` és `VART` listája, új olvasással' % hely)
        else:
            baj = beir(fa, r, fajta)
            if baj:
                hiba.append('%s: %s' % (hely, baj))
                continue
            db[fajta] += 1
            if M.mert_fajl(r['tabla']):
                mert.add(r['tabla'])
    if a.mikor == 'proza_utan' and any(r['_fajta'] != 'proza' and r['tabla'] != ELOF for r in sorok):
        hiba.append('a próza utáni lista csak prózát és %s-sort írhat' % ELOF)
    potlas, baj = potol(fa) if a.mikor == 'elotte' else (0, [])
    hiba += baj
    if any(re.match(r'motivumok/|adat/elofordulasok', x) for x in fa.valtozott()):
        uj = mondatok(fa, False) - mondatok(fa, True)
        for m, kapcs, x in sorted(uj - itelt_mondatok(fa)):
            hiba.append('ítélet nélküli új mondat (allitasok_potlas.tsv kell): %s%s | %s' % (m, ' (kapcsolodas)' if kapcs else '', x[:120]))
    for x in hiba:
        print('HIBA: ' + x)
    print('naplón kívüli mért tábla: %s' % (' '.join(sorted(mert)) or '-'))
    print('változik: %s' % (', '.join(fa.valtozott()) or '-'))
    print('csere: %d, táblasor: %d, próza: %d, szótári: %d, pótlás: %d, hiba: %d'
          % (len(sorok), db['tablasor'], db['proza'], len(szotari), potlas, len(hiba)))
    if hiba:
        return 1
    if a.szotari_ki and szotari:
        with open(a.szotari_ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(['\t'.join(fej)] + ['\t'.join(r[o] for o in fej) for r in szotari]) + '\n')
    if a.ir:
        fa.ir()
    return 0


if __name__ == '__main__':
    sys.exit(main())
