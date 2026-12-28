# -*- coding: utf-8 -*-
"""F241-KI23.26 („JAVÍTÁS 2”): két hibaok számlálója minden motívumon (adat/hibaokok.tsv). Csak olvas.
Futás a repó gyökeréből: python naplok/F241_KI23_26_szamlalo.py --ok KERESZTHIV-ELVETETT-UTALAS | DONTES-NELKULI-VERS
Az utolsó kiírt egész szám a mért érték."""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, 'eszkozok')


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        return [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]


def elvetett():
    """A lapra jutó előfordulás-jelöltek közül azok, amelyeket csak igazolatlan kereszthivatkozás hozott."""
    from lapgen import bemenet
    from lapgen.bemenet import dontes, kereszthiv
    b = bemenet.Bemenet(os.getcwd())
    t = dontes.jeloltnaplo_tabla(b)
    i, h, tip, f = (t.oszlop(o) for o in ('id', 'igehely', 'jelolt_tipus', 'forras_kereses'))
    return [(s[i], s[h]) for s in t.sorok if s[tip] == 'elofordulas' and kereszthiv.jelolt_kimarad(b, s[f], s[h])]


def dontetlen():
    """A teljesség-mérés versei, amelyeknek sem előfordulásuk, sem jelöltsoruk, sem hivatkozott csoportjuk nincs
    (a döntöttség szabálya a lapgenével közös: `lapgen.dontetlen`, ahogy a `regresszio.py` független számlálója hívja;
    DT-F241dmk 2.)."""
    from lapgen.bemenet.dontes import tartomany_versei
    from lapgen.dontetlen import dontes_nelkul, hivatkozas, hivatkozott_tagok

    def szotar(ut):
        sorok = [[c.rstrip('\r') for c in r] for r in tsv(ut)]
        return [dict(zip(sorok[0], r)) for r in sorok[1:]]

    ki = []
    elo, jel = szotar('adat/elofordulasok.tsv'), szotar('adat/jeloltek.tsv')
    for nev in sorted(os.listdir('naplok')):
        if not (nev.startswith('F123_teljesseg_') and nev.endswith('-001.tsv')):
            continue
        m = nev[len('F123_teljesseg_'):-4]
        meres = {r['igehely'] for r in szotar('naplok/' + nev)}
        bl = 'naplok/%s_blokkok.tsv' % nev[:-4]
        lista = szotar(bl) if os.path.exists(bl) else []
        mind = [r for r in jel if r['id'] == m and r.get('jelolt_tipus') == 'elofordulas']
        tagok = hivatkozott_tagok(lista, (hivatkozas(r['forras_kereses']) for r in mind))
        dontott = [r['igehely'] for r in mind] + [r['igehely'] for r in elo if r['id'] == m]
        ki += [(m, v) for v in dontes_nelkul(meres, dontott, tagok, tartomany_versei)]
    return ki


if __name__ == '__main__':
    ok = {'KERESZTHIV-ELVETETT-UTALAS': elvetett, 'DONTES-NELKULI-VERS': dontetlen}[sys.argv[sys.argv.index('--ok') + 1]]
    lista = ok()
    for sor in lista:
        print('%s %s' % sor)
    print(len(lista))
