"""F241-KI23.26, 4. folt: a HAMART-001 azonos indoku csoportjainak osszevonasa (argumentum: a fa gyokere).

Idempotens: masodszor futtatva 0 valtozas; ha a vart regi allapot sincs meg, sem a kesz allapot, hibaval megall.
"""
import collections
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

MID = 'HAMART-001'
HALO = 'karoli'
PROV = ' | scope=manual | forras=naplok/F241_KI23_26_osszevonas.py | ts=2026-12-28'
ELEJE = 'Összesítő sor %d versre (a sor igehelye a blokk egy verse áll): '
ELEJE_RX = re.compile(r'^Összesítő sor (\d+) versre \(a sor igehelye a blokk egy verse áll\): ')
SZAM_RX = re.compile(r'(blokk-sor[^:|]*: )(\d+)( vers)')

# (uj blokknev, megmarado regi blokk, tagblokkok, uj indok a bevezeto nelkul vagy None)
CSOPORTOK = (
    ('romlás|H4288', 'romlás|H4288', ('romlás|osztálytalan/H4288', 'romlás|H4288'), None),
    ('romlás|H7667', 'romlás|H7667', ('romlás|osztálytalan/H7667', 'romlás|H7701/H7667', 'romlás|H7667', 'romlás|H7612'),
     None),
    ('romlás|G0684', 'romlás|osztálytalan/G0684', ('romlás|osztálytalan/G0684', 'romlás|G3639'),
     'Ezekben a versekben a »romlás« a görög ἀπώλεια (apóleia) fordítása.'),
    ('romlás|H6556', 'romlás|osztálytalan/H6556', ('romlás|osztálytalan/H6556', 'romlás|H2723/H6556'), None),
    ('átok|H0423', 'átok|H0423', ('átok|H0423', 'átok|osztálytalan/H0423'), None),
    ('átok|G0331', 'átok|G0331/G0331', ('átok|G0331/G0331', 'átok|osztálytalan/G0331'), None),
    ('erőszak|G0971', 'erőszak|G0971', ('erőszak|G0971', 'erőszak|osztálytalan/G0971'),
     'Ezekben a versekben az »erőszak« a görög βιάζω (biadzó) fordítása.'),
)
INDOK_CSERE = {
    'romlás|H4893': (
        'A Károliban itt is »romlás« áll, de a versben nincs ott a שָׁחַת (sáchat).',
        'Itt a »romlás« a héber מָשְׁחָת (máschát) fordítása: a romlás igéjéből képzett főnév, amely itt az '
        'áldozati állat hibáját jelöli.'),
}


def hiba(uzenet):
    sys.exit('HIBA: %s' % uzenet)


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def ir(ut, sorok):
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(sorok))


def vege(sor):
    return ('\r', sor[:-1]) if sor.endswith('\r') else ('', sor)


def blokk_neve(forras):
    m = re.search(r'halo=%s, blokk=([^),\s]+)\)' % HALO, forras)
    return m.group(1) if m else None


def jel_sorok(sorok):
    """{blokknev: (sorindex, mezok, sorveg)} a motivum karoli osszesito soraira."""
    ki = {}
    for i, s in enumerate(sorok):
        cr, t = vege(s)
        m = t.split('\t')
        if m[0] != MID or len(m) < 14:
            continue
        b = blokk_neve(m[2])
        if b and not SZAM_RX.search(m[2]) and not ELEJE_RX.match(m[4]):
            continue  # nem osszesito sor (pl. egyenkent beepitett vers)
        if not b:
            continue
        if b in ki:
            hiba('ket jeloltsor ugyanarra a blokkra: %s' % b)
        ki[b] = (i, m, cr)
    return ki


def tagok(sorok):
    """{blokknev: [(sorindex, igehely)]} a blokklista karoli soraibol."""
    ki = collections.defaultdict(list)
    for i, s in enumerate(sorok):
        m = vege(s)[1].split('\t')
        if len(m) >= 3 and m[0] == HALO:
            ki[m[1]].append((i, m[2]))
    return ki


def versszam(mezok, nev):
    a = SZAM_RX.search(mezok[2])
    b = ELEJE_RX.match(mezok[4])
    if not a or not b or int(a.group(2)) != int(b.group(1)):
        hiba('%s: a ket versszam nem olvashato vagy elter' % nev)
    return int(b.group(1))


def atir(mezok, regi_nev, uj_nev, n, indok):
    m = list(mezok)
    forras = m[2].replace('blokk=%s)' % regi_nev, 'blokk=%s)' % uj_nev)
    m[2] = SZAM_RX.sub(lambda x: '%s%d%s' % (x.group(1), n, x.group(3)), forras, count=1) + PROV
    torzs = indok if indok is not None else ELEJE_RX.sub('', m[4])
    m[4] = ELEJE % n + torzs
    return m


def main(gyoker):
    j_ut = os.path.join(gyoker, 'adat', 'jeloltek.tsv')
    b_ut = os.path.join(gyoker, 'naplok', 'F123_teljesseg_%s_blokkok.tsv' % MID)
    j_regi, b_regi = olvas(j_ut), olvas(b_ut)
    jel, tg = jel_sorok(j_regi), tagok(b_regi)
    j_uj, b_uj = list(j_regi), list(b_regi)
    torlendo, atnevezes, valtozott_j = set(), {}, set()

    for uj_nev, marad, tagblokkok, indok in CSOPORTOK:
        regiek = [t for t in tagblokkok if t != uj_nev]
        kesz = (uj_nev in jel and PROV in jel[uj_nev][1][2]
                and not any(t in jel or t in tg for t in regiek))
        if kesz:
            if versszam(jel[uj_nev][1], uj_nev) != len(tg.get(uj_nev, ())):
                hiba('%s: kesz allapot, de a versszam es a tagszam elter' % uj_nev)
            continue
        if any(t not in jel or t not in tg for t in tagblokkok):
            hiba('%s: a vart regi allapot hianyos: %s' % (uj_nev, [t for t in tagblokkok if t not in jel or t not in tg]))
        osszes = 0
        for t in tagblokkok:
            n = versszam(jel[t][1], t)
            if n != len(tg[t]):
                hiba('%s: versszam %d, tagszam %d' % (t, n, len(tg[t])))
            osszes += n
        versek = [v for t in tagblokkok for _i, v in tg[t]]
        if len(set(versek)) != len(versek):
            hiba('%s: ketszer szereplo vers a tagok kozt' % uj_nev)
        i0, m0, cr0 = jel[marad]
        ref = [x for x in m0[13].split(' · ') if x]
        for t in tagblokkok:
            if t == marad:
                continue
            i, m, _cr = jel[t]
            for k in (0, 3, 5, 6, 7, 8, 9, 10, 11, 12):
                if m[k] and m[k] != m0[k]:
                    hiba('%s: a megszuno sor %d. mezoje elter a megmaradotol' % (t, k))
            ref += [x for x in m[13].split(' · ') if x and x not in ref]
            torlendo.add(i)
        m = atir(m0, marad, uj_nev, osszes, indok)
        m[13] = ' · '.join(ref)
        j_uj[i0] = '\t'.join(m) + cr0
        valtozott_j.add(i0)
        for t in regiek:
            for i, _v in tg[t]:
                atnevezes[i] = (t, uj_nev)

    for nev, (regi_indok, uj_indok) in INDOK_CSERE.items():
        if nev not in jel:
            hiba('%s: nincs jeloltsor' % nev)
        i, m0, cr = jel[nev]
        torzs = ELEJE_RX.sub('', m0[4])
        if torzs == uj_indok:
            continue
        if torzs != regi_indok:
            hiba('%s: a vart regi indok nincs meg' % nev)
        j_uj[i] = '\t'.join(atir(m0, nev, nev, versszam(m0, nev), uj_indok)) + cr
        valtozott_j.add(i)

    for i, (t, uj_nev) in atnevezes.items():
        cr, s = vege(b_uj[i])
        m = s.split('\t')
        m[1] = uj_nev
        b_uj[i] = '\t'.join(m) + cr

    # ellenorzes iras elott
    for i, (a, b) in enumerate(zip(j_regi, j_uj)):
        if a != b and i not in valtozott_j:
            hiba('nem szandekolt valtozas a jeloltek %d. soran' % (i + 1))
    for i, (a, b) in enumerate(zip(b_regi, b_uj)):
        if a != b:
            x, y = a.split('\t'), b.split('\t')
            if i not in atnevezes or x[:1] + x[2:] != y[:1] + y[2:]:
                hiba('nem szandekolt valtozas a blokklista %d. soran' % (i + 1))
    j_kesz = [s for i, s in enumerate(j_uj) if i not in torlendo]
    jel_uj, tg_uj = jel_sorok(j_kesz), tagok(b_uj)
    halmaz = lambda t: collections.Counter(v for x in t.values() for _i, v in x)
    if halmaz(tg) != halmaz(tg_uj):
        hiba('a csoporttag versek halmaza valtozott')
    uj_blokk = {t: u for u, _m, ts, _i in CSOPORTOK for t in ts}
    elotte = collections.Counter((uj_blokk.get(b, b), v) for b, x in tg.items() for _i, v in x)
    if elotte != collections.Counter((b, v) for b, x in tg_uj.items() for _i, v in x):
        hiba('egy vers csoporttagsaga elveszett vagy atkerult')
    for b, (_i, m, _cr) in jel_uj.items():
        if versszam(m, b) != len(tg_uj.get(b, ())):
            hiba('%s: versszam %d, tagszam %d' % (b, versszam(m, b), len(tg_uj.get(b, ()))))
    osszeg = lambda j: sum(versszam(m, b) for b, (_i, m, _c) in j.items())
    if osszeg(jel) != osszeg(jel_uj):
        hiba('az osszesitett versszam valtozott: %d -> %d' % (osszeg(jel), osszeg(jel_uj)))

    if j_kesz != j_regi:
        ir(j_ut, j_kesz)
    if b_uj != b_regi:
        ir(b_ut, b_uj)
    print('jeloltsor: %d modositva, %d torolve; blokklista: %d sor atnevezve; karoli osszesito sor %d -> %d; '
          'versszam %d -> %d; tag %d -> %d' % (len(valtozott_j), len(torlendo), len(atnevezes), len(jel), len(jel_uj),
                                               osszeg(jel), osszeg(jel_uj), sum(halmaz(tg).values()),
                                               sum(halmaz(tg_uj).values())))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('hasznalat: 04_osszevonas.py <fa gyokere>')
    main(sys.argv[1])
