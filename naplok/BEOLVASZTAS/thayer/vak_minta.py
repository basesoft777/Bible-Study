#!/usr/bin/env python
"""241 KI23.4: a vak minták feladatfájljai a `valtozaslista.tsv`-ből (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/vak_minta.py [--ellenoriz]

`vak/feladat_1..3.tsv`: (nyelv, osztály) csoportonként 50 véletlen csere (mag 20261223; ha kevesebb van, mind), az
osztálynév nélkül, a régi és az új szöveg véletlen sorrendben (A/B); kulcs: `vak/kulcs.tsv`. `vak/jelzo66_feladat.tsv`:
a 66 javasolt pótlás hiányhelye indok és igazolás nélkül; kulcs: `vak/jelzo66_kulcs.tsv`.
"""
import collections
import os
import random
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import valtozaslista as V  # noqa: E402

B = V.B
MAG = 20261223
DB = 50
SZKRIPT = 'naplok/BEOLVASZTAS/thayer/vak_minta.py'


def lap(szoveg):
    return ' '.join(szoveg.split('\t'))


def ablak(t, a, hossz, kor):
    """±`kor` karakter, a [a, a+hossz) rész ⟦…⟧ között."""
    return lap(('…' if a > kor else '') + t[max(0, a - kor):a] + '⟦' + t[a:a + hossz] + '⟧' + t[a + hossz:a + hossz + kor]
               + ('…' if a + hossz + kor < len(t) else ''))


def angol_ablak(K, en, hu, p, kor=150):
    """Az angol szakasz megfelelő részlete: a magyar hely körüli számok és görög/héber szavak legjobb egyezése, ennek
    híján arányos hely."""
    elotte = [j[0] for j in K.jegyek(hu[:p])][::-1][:6]
    utana = [j[0] for j in K.jegyek(hu[p:p + 160])][:6]
    ej = K.jegyek(en)
    legjobb, hely = 0, None
    for i in range(len(ej) + 1):
        pont = K.egyezo(elotte, [j[0] for j in ej[max(0, i - 6):i]][::-1]) + K.egyezo(utana, [j[0] for j in ej[i:i + 6]])
        if pont > legjobb:
            legjobb, hely = pont, ej[i - 1][2] if i else 0
    if hely is None:
        hely = int(len(en) * p / max(1, len(hu)))
    a, b = max(0, hely - kor), min(len(en), hely + kor)
    return lap(('…' if a else '') + en[a:b] + ('…' if b < len(en) else ''))


def rogzitett_lista():
    """A lista a minta rögzítésekori osztályokkal: a kapitányi döntés 5. óta a `nem_eldontheto` 6 hely `jel` („[…]”),
    a `kulcs.tsv`-be rögzített mintában pótlásként szerepel; itt a pótlás alakja áll vissza a `be_jelzo.tsv`-ből."""
    lista = [r for r in V.tsv_olvas(os.path.join(ITT, 'valtozaslista.tsv'))
             if r['osztaly'] not in V.SORREND_VEGE          # a minta rögzítése után felvett sorok
             and not (r['ok'] == V.KOZVETLEN_OK and r['allapot'] == 'atemelt')]   # a két közvetlen csere is az
    for r in lista:                                         # a B78 alakja, amelyet a vak ítélő látott (G1944: „3:12–13”)
        for (strong, sz, hibas), uj in V.B78_FELULIRAS.items():
            if r['regi'] == hibas and r['uj'] == uj and 'strong=%s|' % strong in r['kulcs'] and 'jelentes_szam=%s|' % sz in r['kulcs']:
                r['uj'] = V.B78_VAK_ALAK[strong, sz, hibas]
    for r in lista:                 # a minta rögzítésekor ez a két sor még „[…]” jelet kapó nyitott `jel` sor volt
        if r['ok'] == V.VESSZO_OK:
            r['osztaly'], r['uj'] = 'jel', ', […];'
    jelolt = {'b78:%s jelzo' % r['b78_sor']: r['jelolt']
              for r in V.tsv_olvas(os.path.join(ITT, 'be_jelzo.tsv')) if r['dontes'] == 'javasolt'}
    alak = {'thayer_forras_javitas %s#%s' % (r['strong'], r['sorszam']): r['javitott_alak']
            for r in V.tsv_olvas(os.path.join(V.GYOKER, 'adat', 'thayer_forras_javitas.tsv')) if r['allapot'] == 'javitva'}
    for r in lista:
        if r['osztaly'] == 'beszuras':            # a minta a beszúrás szóköz nélküli alakjával készült
            r['uj'] = r['regi'] + alak[r['eredet']]
        if r['osztaly'] != 'jel' or not r['ok'].startswith('nem dönthető el'):
            continue
        hely = jelolt[r['eredet']]
        if r['nyelv'] == 'en':
            konyv, cv = hely.rsplit(' ', 1)
            hely = '%s %s' % (V.EN_KONYV[konyv], cv)
        assert r['uj'].count(', […];') == 1, r['azon']
        r['osztaly'], r['uj'] = 'potlas', r['uj'].replace(', […];', ', %s;' % hely)
    return lista


def adatok():
    import keszit as K
    lista = rogzitett_lista()
    tablak = B.Tablak(V.GYOKER)
    f, elo, _ = V.TP._szakaszok(tablak)
    sz = tablak.tabla(V.SZ_TABLA)
    angol = {(sz.cella(i, 'strong'), 'sz' + sz.cella(i, 'sorszam')): sz.cella(i, 'szoveg') for i in sz.adat_sorok()}
    most, sorok = {}, []
    for r in lista:
        if not r['regi']:
            continue
        kulcs = (r['tabla'], r['kulcs'], r['mezo'])
        if kulcs not in most:
            t = tablak.tabla(r['tabla'])
            most[kulcs] = t.cella(t.keres(r['kulcs']), r['mezo'])
        t = most[kulcs]
        k, n = map(int, r['elofordulas'].split('/'))
        pozik = B.elofordulasok(t, r['regi'])
        assert len(pozik) == n, r['azon']
        p = pozik[k - 1]
        uj = t[:p] + r['uj'] + t[p + len(r['regi']):]
        most[kulcs] = uj
        d = B.kulcs_bont(r['kulcs'])
        szakasz = d.get('jelentes_szam') or 'sz' + d['sorszam']
        sorok.append(dict(r, p=p, elotte=t, utana=uj, strong=d['strong'], szakasz=szakasz))
    return K, sorok, angol, lista


def mintak():
    K, sorok, angol, lista = adatok()
    veletlen = random.Random(MAG)
    csoport = collections.defaultdict(list)
    for r in sorok:
        csoport[r['nyelv'], r['osztaly']].append(r)
    valasztott = []
    for k in sorted(csoport):
        v = csoport[k]
        valasztott.extend(veletlen.sample(v, min(DB, len(v))))
    veletlen.shuffle(valasztott)
    feladat, kulcs = [], []
    for i, r in enumerate(valasztott, 1):
        regi = ablak(r['elotte'], r['p'], len(r['regi']), 150)
        uj = ablak(r['utana'], r['p'], len(r['uj']), 150)
        melyik = veletlen.choice('AB')
        a, b = (regi, uj) if melyik == 'A' else (uj, regi)
        en = angol.get((r['strong'], r['szakasz']))
        feladat.append(dict(sorszam=i, strong=r['strong'], A=a, B=b,
                            angol=angol_ablak(K, en, r['elotte'], r['p']) if r['nyelv'] == 'hu' and en else '-'))
        kulcs.append(dict(sorszam=i, azon=r['azon'], osztaly='%s:%s' % (r['nyelv'], r['osztaly']), melyik_a_regi=melyik))
    return K, feladat, kulcs, lista, angol


def jelzo66(K, lista, angol):
    veletlen = random.Random(MAG + 1)
    be = [r for r in V.tsv_olvas(os.path.join(ITT, 'be_jelzo.tsv')) if r['dontes'] == 'javasolt']
    veletlen.shuffle(be)
    azonok = {r['eredet']: r['azon'] for r in lista if r['nyelv'] == 'hu' and r['osztaly'] == 'potlas'}
    feladat, kulcs = [], []
    for i, r in enumerate(be, 1):
        n = int(r['b78_sor'])
        s = K.B78[n]
        strong, szakasz = s[1], s[2]
        _k, p0 = K.nyers_hely(n)
        cella = K.CELLA[strong, szakasz]
        import re
        m = re.search(r',(?: ?;)+', s[3])
        p, q = p0 + m.start(), p0 + m.end()
        hu = cella[:p] + ', ⟦???⟧;' + cella[q:]
        h = p + 2
        hu_r = lap(('…' if h > 250 else '') + hu[max(0, h - 250):h + 5 + 250] + ('…' if h + 255 < len(hu) else ''))
        en = angol[strong, szakasz]
        res = K.res_parosit(en, cella, p, q)
        if res is None:
            en_r = '(az angol hely gépileg nem azonosítható) ' + angol_ablak(K, en, cella, p, 250)
        else:
            e = en[:res[0]] + ', ⟦???⟧;' + en[res[1]:]
            h = res[0] + 2
            en_r = lap(('…' if h > 250 else '') + e[max(0, h - 250):h + 5 + 250] + ('…' if h + 255 < len(e) else ''))
        feladat.append(dict(sorszam=i, strong=strong, cimszo=r['cimszo'], magyar=hu_r, angol=en_r,
                            javasolt_igehely=r['jelolt']))
        kulcs.append(dict(sorszam=i, azon=azonok['b78:%d jelzo' % n], b78_sor=n, strong=strong, szakasz=szakasz,
                          javasolt_igehely=r['jelolt']))
    return feladat, kulcs


def main(argv):
    K, feladat, kulcs, lista, angol = mintak()
    f66, k66 = jelzo66(K, lista, angol)
    forras = 'valtozaslista.tsv, adat/forditasok.tsv, adat/thayer_szakaszok.tsv, be_jelzo.tsv'

    def bajt(leiras, oszlopok, sorok):
        return V.tsv_bajt(leiras, forras, oszlopok, sorok, szkript=SZKRIPT)
    ki = {}
    resz = (len(feladat) + 2) // 3
    for i in range(3):
        ki['feladat_%d.tsv' % (i + 1)] = bajt('vak minta, %d/3 rész' % (i + 1), ('sorszam', 'strong', 'A', 'B', 'angol'),
                                              feladat[i * resz:(i + 1) * resz])
    ki['kulcs.tsv'] = bajt('vak minta kulcsa', ('sorszam', 'azon', 'osztaly', 'melyik_a_regi'), kulcs)
    ki['jelzo66_feladat.tsv'] = bajt('66 javasolt hely, vakon', ('sorszam', 'strong', 'cimszo', 'magyar', 'angol',
                                                                 'javasolt_igehely'), f66)
    ki['jelzo66_kulcs.tsv'] = bajt('a 66 hely kulcsa', ('sorszam', 'azon', 'b78_sor', 'strong', 'szakasz',
                                                        'javasolt_igehely'), k66)
    mappa = os.path.join(ITT, 'vak')
    os.makedirs(mappa, exist_ok=True)
    elteres = 0
    for nev, bajtok in ki.items():
        ut = os.path.join(mappa, nev)
        if '--ellenoriz' in argv:
            jo = B.fajl_bajtok(ut) == bajtok
            elteres += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'wb') as f:
                f.write(bajtok)
            print('%s: %d bájt' % (nev, len(bajtok)))
    cs = collections.Counter(r['osztaly'] for r in kulcs)
    print('minta: %d sor; csoportok: %s' % (len(feladat), dict(sorted(cs.items()))))
    print('jelzo66: %d sor' % len(f66))
    return 1 if elteres else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
