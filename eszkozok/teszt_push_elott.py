#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_push_elott.py -- F216: a `eszkozok/push_elott.py` tesztje.

Fut: python eszkozok/teszt_push_elott.py (a CI szabály-teszt lépésében is). Kilépési kód: 0 = zöld.
"""

import io
import os
import subprocess
import sys
from contextlib import redirect_stdout

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_elott as P

HIBAK = []


def ellenoriz(feltetel, nev):
    if feltetel:
        print('RENDBEN  ' + nev)
    else:
        print('BUKOTT   ' + nev)
        HIBAK.append(nev)


def valos_workflow():
    with open(P.WORKFLOW, encoding='utf-8') as f:
        return f.read()


def gyors_alap_teszt():
    """Ideiglenes repó: a gyors pont után beolvasztott main-változás nem kerül az ág fájljai közé."""
    import tempfile
    regi_root = P.ROOT
    with tempfile.TemporaryDirectory(prefix='gyors_alap_') as d:
        def g(*a):
            r = subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'] + list(a),
                               cwd=d, capture_output=True, encoding='utf-8')
            if r.returncode != 0:
                raise RuntimeError('git %s: %s' % (' '.join(a), r.stderr.strip()))
            return r.stdout.strip()

        def commit(fajl, uzenet):
            with open(os.path.join(d, fajl), 'w', encoding='utf-8') as f:
                f.write(uzenet)
            g('add', fajl)
            g('commit', '-q', '-m', uzenet)
            return g('rev-parse', 'HEAD')

        g('init', '-q', '-b', 'main')
        commit('alap.txt', 'alap')
        g('checkout', '-q', '-b', 'ag')
        commit('ag1.txt', 'ag egy')
        pont = commit('ag2.txt', 'ag ketto')       # az utolsó zöld gyors próba feje
        P.ROOT = d
        try:
            # a) a main előrehaladt, de nincs beolvasztva: a pont marad az alap (a gyors próba csak az újat méri)
            g('checkout', '-q', 'main')
            m1 = commit('main1.txt', 'main egy')
            g('checkout', '-q', 'ag')
            commit('ag3.txt', 'ag harom')
            alap = g('merge-base', 'main', 'HEAD')
            ellenoriz(P.gyors_alap(pont, alap) == pont, 'gyors alap: a main előrehaladt, de nincs beolvasztva: a pont marad az alap')
            ellenoriz(alap == g('merge-base', 'main', pont), 'gyors alap: a merge-base az elágazás')
            # b) main-beolvasztás a pont után
            g('merge', '-q', '--no-edit', 'main')
            g('checkout', '-q', 'main')
            commit('main2.txt', 'main ketto')
            g('checkout', '-q', 'ag')
            g('merge', '-q', '--no-edit', 'main')
            fej = g('rev-parse', 'HEAD')
            alap = g('merge-base', 'main', fej)
            hibas = g('diff', '--name-only', pont, fej).splitlines()
            ellenoriz('main1.txt' in hibas and 'main2.txt' in hibas,
                      'gyors alap (előfeltétel): a régi módszer (pont..fej) a main változását is hozná')
            kapott = P.gyors_alap(pont, alap)
            ellenoriz(kapott is None, 'gyors alap: main-beolvasztás a pont után: nincs gyors alap, az ág alapja marad')
            jo = g('diff', '--name-only', (kapott or alap), fej).splitlines()
            ellenoriz('main1.txt' not in jo and 'main2.txt' not in jo,
                      'gyors alap: a main beolvasztott változása nem jelenik meg az ág fájljai között')
            ellenoriz('ag3.txt' in jo and 'ag1.txt' in jo, 'gyors alap: az ág saját változása megmarad a mérésben')
            # c) a pont a beolvasztás után frissül: a következő gyors próba ismét a ponttól mér
            uj_pont = commit('ag4.txt', 'ag negy')
            alap = g('merge-base', 'main', 'HEAD')
            ellenoriz(P.gyors_alap(g('rev-parse', 'HEAD~1'), alap) == g('rev-parse', 'HEAD~1'),
                      'gyors alap: a beolvasztás utáni zöld pont már használható')
            ellenoriz(g('diff', '--name-only', uj_pont + '~1', uj_pont).splitlines() == ['ag4.txt'],
                      'gyors alap: az új pont óta csak az új változás látszik')
            # d) a kapu() bekötése (gyors_pont_alapja): a jegyzőfájl a .git alatt
            import json
            jegyzo = os.path.join(d, '.git', P.GYORS_FAJL)
            fej = g('rev-parse', 'HEAD')
            ellenoriz(P.gyors_pont_alapja(fej, alap)[0] is None, 'gyors bekötés: nincs jegyzőfájl: az ág alapja')
            with open(jegyzo, 'w', encoding='utf-8') as f:
                json.dump({'fej': pont}, f)
            ellenoriz(P.gyors_pont_alapja(fej, alap)[0] is None, 'gyors bekötés: main-beolvasztás a pont után: az ág alapja')
            with open(jegyzo, 'w', encoding='utf-8') as f:
                json.dump({'fej': fej}, f)
            ellenoriz(P.gyors_pont_alapja(fej, alap)[0] == fej, 'gyors bekötés: pont == fej: nincs mit futtatni')
            with open(jegyzo, 'w', encoding='utf-8') as f:
                json.dump({'fej': g('rev-parse', 'HEAD~1')}, f)
            ellenoriz(P.gyors_pont_alapja(fej, alap)[0] == g('rev-parse', 'HEAD~1'),
                      'gyors bekötés: a beolvasztás utáni zöld pont az alap')
        finally:
            P.ROOT = regi_root


def sorban_teszt():
    """F252: a teljes kapu csak dokumentum-diffnél nem áll be a gép sorába; különben igen."""
    import argparse
    import gepsor
    belepett = []

    class Sor(object):
        def __init__(self, *a, **k):
            pass

        def __enter__(self):
            belepett.append(1)
            return self

        def __exit__(self, *e):
            return False

    regi = (P.kapu, P.dokumentum_diff, gepsor.Sor, P.csak_dokumentum_pr)
    args = argparse.Namespace(reszleges=False, lepes=None, gyors=False, alap=None, helyi_lapgen=True)
    try:
        P.kapu = lambda a: 0
        gepsor.Sor = Sor
        # a valódi ág diffje ne döntsön: csak dokumentumot érintő PR-on a CI-ben a sorban() a gyors útra ment (F276)
        P.csak_dokumentum_pr = lambda *a, **k: False
        kapott = {}
        P.dokumentum_diff = lambda v, **k: (kapott.update(k), (True, 'teszt'))[1]
        P.sorban(args)
        ellenoriz(belepett == [], 'sorban: dokumentum-diff: a teljes kapu nem áll sorba')
        ellenoriz(bool(kapott.get('alap')), 'F272: a sorban() átadja az alapot a dokumentum_diff-nek (%s)' % kapott)
        P.dokumentum_diff = lambda v, **k: (False, 'teszt')
        P.sorban(args)
        ellenoriz(belepett == [1], 'sorban: más diff: a teljes kapu sorba áll')
    finally:
        P.kapu, P.dokumentum_diff, gepsor.Sor, P.csak_dokumentum_pr = regi


def lap_sor_fej_teszt():
    """DT-F296: a `lap_sor` kötetlen (a futó kapu futás közbeni commitja nem szakítja meg)."""
    import gepsor
    kapott = {}
    regi = gepsor.Sor
    gepsor.Sor = lambda leiras, **k: kapott.update(k)
    try:
        P.lap_sor('teszt')
    finally:
        gepsor.Sor = regi
    ellenoriz(kapott.get('fej_kotes') is False, 'lap_sor: a futó kapu belső jegye kötetlen (%s)' % kapott)
    ellenoriz(gepsor.ELAVULT_FEJ_KOD == 4 and issubclass(gepsor.ElavultFej, gepsor.Elavult), 'ElavultFej: 4-es kód, az Elavult leszármazottja')


def zold_jegyez_teszt():
    """DT-F296: futás közbeni commit (elmozdult fej) → a kapu végigfut, de nem jegyez zöldet; változatlan fejnél a jegyzés a régi."""
    zold = {'E': 'regi'}
    ellenoriz(P.zold_jegyez(zold, {'E': True, 'F': False}, 'a' * 40, (0, 'a' * 40, '')) and zold == {'E': 'a' * 40},
              'zold_jegyez: változatlan fej: jegyez (%s)' % zold)
    zold = {'E': 'regi', 'F': 'regi'}
    buf = io.StringIO()
    with redirect_stdout(buf):
        jegyzett = P.zold_jegyez(zold, {'E': True, 'F': False}, 'a' * 40, (0, 'b' * 40, ''))
    ellenoriz(not jegyzett and zold == {'E': 'regi', 'F': 'regi'}, 'zold_jegyez: elmozdult fej: nem jegyez (%s)' % zold)
    ellenoriz('futás közben elmozdult' in buf.getvalue() and 'zöld jegyzés nem történt' in buf.getvalue(), 'zold_jegyez: egysoros jelzés')
    zold = {}
    ellenoriz(P.zold_jegyez(zold, {'E': True}, 'a' * 40, (1, '', 'hiba')) and zold == {'E': 'a' * 40},
              'zold_jegyez: olvashatatlan HEAD nem ítél')


def dontesfajl_teszt():
    """F272: a döntésfájl (B51) tartalma szerint érinti a lapot (ideiglenes git-repó a valódi jegyzékkel)."""
    import tempfile
    # a cellák: 0 azonosító, 1-4 mezők (az 1. a dátum), 5 állapot, 6 döntés (a lapgen `b51_dontesek` oszlopai)
    sor = lambda k, allapot='', dontes='d', datum='2026-12-07': '| %s | %s | m | m | m | %s | %s |' % (k, datum, allapot, dontes)
    with tempfile.TemporaryDirectory(prefix='b51_') as d:
        def g(*a):
            r = subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'] + list(a),
                               cwd=d, capture_output=True, encoding='utf-8')
            if r.returncode != 0:
                raise RuntimeError('git %s: %s' % (' '.join(a), r.stderr.strip()))
            return r.stdout.strip()

        def ir(ut, szoveg):
            os.makedirs(os.path.join(d, os.path.dirname(ut)), exist_ok=True)
            with open(os.path.join(d, ut), 'w', encoding='utf-8', newline='') as f:
                f.write(szoveg)
        with open(os.path.join(P.ROOT, 'adat', 'lapgen_bemenetek.tsv'), encoding='utf-8') as f:
            ir('adat/lapgen_bemenetek.tsv', f.read())
        g('init', '-q')
        ir('DONTESEK.md', 'fejléc\n' + sor('DT272') + '\n' + sor('DT-F300a') + '\n')
        ir('dontesek/uj/a.md', 'fejléc\n' + sor('DT-F301a') + '\n')
        g('add', '-A'); g('commit', '-qm', 'alap'); alap = g('rev-parse', 'HEAD')

        def fej_commit(fajlok_tart):
            for ut, t in fajlok_tart.items():
                ir(ut, t)
            g('add', '-A'); g('commit', '-qm', 'fej')
            return g('rev-parse', 'HEAD')

        def erint(ut, alap_ref, fej_ref):
            return P.lap_erintes([ut], d, alap=alap_ref, fej=fej_ref)[0]
        # (a) csak új DT-F sor egy új döntésfájlban: nem érint; a csak-dokumentum diff igaz
        fej = fej_commit({'dontesek/uj/b.md': 'fejléc\n' + sor('DT-F302a') + '\n'})
        ellenoriz(not erint('dontesek/uj/b.md', alap, fej), 'F272 (a): új DT-F… sor új döntésfájlban: nem érinti a lapot')
        ellenoriz(P.dokumentum_diff([('A', 'dontesek/uj/b.md')], lap_fn=lambda f, **k: P.lap_erintes(f, d, **k),
                                    e28_fn=lambda f: False, alap=alap, fej=fej)[0], 'F272 (a): a csak-dokumentum diff igaz')
        ellenoriz(P.lap_erintes(['dontesek/uj/b.md'], d)[0], 'F272 (d): alap nélkül a döntésfájl érinti (mai viselkedés)')
        ellenoriz(P.lap_erintes(['dontesek/uj/b.md'], d, alap='nincsilyenref')[0], 'F272: ismeretlen alap: érinti')
        # a prózaszerkesztés (nem táblasor) nem érint
        fej2 = fej_commit({'dontesek/uj/a.md': 'fejléc, átírva\n' + sor('DT-F301a') + '\n'})
        ellenoriz(not erint('dontesek/uj/a.md', fej, fej2), 'F272: a nem táblasor átírása: nem érinti a lapot')
        # (b) a DT272 sor dátumváltozása: érint
        fej3 = fej_commit({'DONTESEK.md': 'fejléc\n' + sor('DT272', datum='2026-12-08') + '\n' + sor('DT-F300a') + '\n'})
        ellenoriz(erint('DONTESEK.md', fej2, fej3), 'F272 (b): DT272 dátumváltozása: érinti')
        # új végleges számú sor és törölt végleges sor: érint
        fej4 = fej_commit({'dontesek/uj/b.md': 'fejléc\n' + sor('DT-F302a') + '\n' + sor('DT999') + '\n'})
        ellenoriz(erint('dontesek/uj/b.md', fej3, fej4), 'F272: új végleges számú sor: érinti')
        fej5 = fej_commit({'dontesek/uj/b.md': 'fejléc\n' + sor('DT-F302a') + '\n'})
        ellenoriz(erint('dontesek/uj/b.md', fej4, fej5), 'F272: a végleges számú sor törlése: érinti')
        # (c) a DT-F sor, amelyre egy másik sor FELÜLÍRVA → kulccsal mutat: érint (a mutató sor akár másik fájlban)
        fej6 = fej_commit({'dontesek/uj/a.md': 'fejléc, átírva\n' + sor('DT-F301a', '⛔ érvénytelen', '**FELÜLÍRVA → DT-F302a**') + '\n',
                           'dontesek/uj/b.md': 'fejléc\n' + sor('DT-F302a', datum='2026-12-09') + '\n'})
        ellenoriz(erint('dontesek/uj/b.md', fej5, fej6), 'F272 (c): a utódként hivatkozott DT-F… sor változása: érinti')
        fej7 = fej_commit({'dontesek/uj/b.md': 'fejléc\n' + sor('DT-F302a', datum='2026-12-10') + '\n' + sor('DT-F303a') + '\n'})
        ellenoriz(erint('dontesek/uj/b.md', fej6, fej7), 'F272 (c): az utódként hivatkozott kulcs további változása: érinti')
        ellenoriz(not erint('dontesek/uj/b.md', fej7, fej7), 'F272: változatlan fájl: nem érinti')
        # (i) nem üres utódcél-halmaz mellett egy nem célzott, új DT-F… sor nem érint
        ir('dontesek/uj/c.md', 'fejléc\n' + sor('DT-F304a') + '\n')
        g('add', '-A'); g('commit', '-qm', 'c'); fej9 = g('rev-parse', 'HEAD')
        ellenoriz(not erint('dontesek/uj/c.md', fej7, fej9), 'F272 (i): nem célzott, új DT-F… sor nem üres utódcél-halmaz mellett: nem érint')
        # meglévő DT-F… sor ⛔-re vált (a régi generátor a lapszövegben feloldja): érint
        fej10 = fej_commit({'dontesek/uj/c.md': 'fejléc\n' + sor('DT-F304a', '⛔ érvénytelen', '**FELÜLÍRVA → DT-F305a**') + '\n'})
        ellenoriz(erint('dontesek/uj/c.md', fej9, fej10), 'F272: meglévő DT-F… sor ⛔-re vált: érint')
        fej11 = fej_commit({'dontesek/uj/c.md': 'fejléc\n'})
        ellenoriz(erint('dontesek/uj/c.md', fej10, fej11), 'F272: meglévő DT-F… sor törlése: érint')
        # új DT-F… sor, de ⛔ + utódos: érint (a régi generátor a felülíróra cserélné)
        fej12 = fej_commit({'dontesek/uj/c.md': 'fejléc\n' + sor('DT-F306a', '⛔ érvénytelen', '**FELÜLÍRVA → DT1080**') + '\n'})
        ellenoriz(erint('dontesek/uj/c.md', fej11, fej12), 'F272: új, de ⛔ és utódos DT-F… sor: érint')
        # hibakezelés: nem létező gyökér: érint
        ellenoriz(P._B51Valtozas(os.path.join(d, 'nincs_ilyen'), alap, fej12).erinti('dontesek/uj/c.md', []), 'F272: nem létező gyökér: érint')
        # a törölt fájl: érint (a hívó a `git diff --name-only` útját adja)
        os.remove(os.path.join(d, 'dontesek/uj/b.md'))
        g('add', '-A'); g('commit', '-qm', 'torol'); fej8 = g('rev-parse', 'HEAD')
        ellenoriz(erint('dontesek/uj/b.md', fej11, fej8), 'F272: törölt döntésfájl: érinti')
        # a nem B51 bemenet változatlanul működik alap mellett is
        ellenoriz(P.lap_erintes(['adat/elofordulasok.tsv'], d, alap=alap, fej=fej)[0], 'F272: a közös bemenet alappal is érinti')

    # (e) a minták egyeznek a lapgen sorfelismerőjével
    try:
        from lapgen.bemenet import alap as LA
    except ImportError as e:
        ellenoriz(False, 'F272 (e): a lapgen.bemenet.alap nem importálható: %s' % e)
        return
    ellenoriz(P._B51_SOR_RX.pattern == LA._DONTES_SOR_RX.pattern, 'F272 (e): a sorfelismerő regex egyezik a lapgenével')
    ellenoriz(P._B51_UTOD_RX.pattern == LA._UTOD_RX.pattern, 'F272 (e): az utód-regex egyezik a lapgenével')
    import dontes_allapot as DA
    ellenoriz(P._B51_SOR_RX.pattern == DA.SOR_RX.pattern and P._B51_UTOD_RX.pattern == DA.UTOD_RX.pattern,
              'F272 (e): a regexek a dontes_allapot.py mintáival is egyeznek')
    ellenoriz(P._B51_DATUM_RX.pattern == LA._DATUM_RX.pattern, 'F272 (e): a dátum-regex egyezik a lapgenével')
    ellenoriz(P._B51_ERVENYTELEN_JEL == LA._ERVENYTELEN_JEL, 'F272 (e): az érvénytelen-jel egyezik a lapgenével')
    ellenoriz(P._bemenet_mintak(P.ROOT, 'B51') != [], 'F272: a B51 útvonalai a jegyzékből olvashatók')
    ellenoriz(not P.lap_erintes(['adat/hibaokok.tsv'], P.ROOT)[0] and P._bemenet_mintak(P.ROOT, 'B83') != [],
              'GK-01: a csak a mérce olvasta B83 (hibaok-tábla) változása nem lapérintés, a sora a jegyzékben áll')
    szoveg = 'x\n' + sor('DT10') + '\n' + sor('DT-F11a', '⛔ x', '**FELÜLÍRVA → DT12**') + '\n'
    ellenoriz(P.b51_kulcsok(szoveg) == {'DT10': (True, None, ('2026', '12', '07')), 'DT-F11a': (False, 'DT12', ('2026', '12', '07'))},
              'F272: a kulcsonkénti bontás (érvényes, utód, dátum)')


def kapuritkitas_teszt():
    """F276: a sablontábla puszta szövegváltozása nem kér lapgen-tesztsort; a részleges mód nem futtatja újra a tesztsort dokumentum-commit után;
    az osztálykapu lépés és a workflow-egyezés."""
    import tempfile
    fej = '# megjegyzés\nkulcs\tmondat\tparameterek\tszakasz\teredet\tdontes\n'
    sor = lambda k, m, p='n:szam', sz='2': '%s\t%s\t%s\t%s\tuj\t-\n' % (k, m, p, sz)
    alap = fej + sor('a.egy', 'Egy hely: {n}.') + sor('a.tobb', 'Több hely: {n}.')
    cs = P.sablon_csak_szoveg
    ellenoriz(cs(alap, alap.replace('Több hely', 'Több igehely')), 'F276: csak a mondat szövege változott: szövegváltozás')
    ellenoriz(not cs(alap, alap.replace('a.tobb', 'a.sok')), 'F276: a kulcs (változatjelölő) változott: nem szövegváltozás')
    ellenoriz(not cs(alap, alap.replace('n:szam', 'n:szam, m:szam', 1)), 'F276: a paraméterlista változott: nem szövegváltozás')
    ellenoriz(not cs(alap, alap.replace('\t2\t', '\t3\t', 1)), 'F276: a szakasz változott: nem szövegváltozás')
    ellenoriz(not cs(alap, alap + sor('b', 'Új.')), 'F276: új sor: nem szövegváltozás')
    ellenoriz(not cs(alap, alap.replace('# megjegyzés', '# más')), 'F276: a megjegyzéssor változott: nem szövegváltozás')
    ellenoriz(not cs(alap, alap.replace('mondat\t', 'szoveg\t', 1)), 'F276: a fejléc változott: nem szövegváltozás')
    ellenoriz(not cs(alap, alap.replace('Több hely: {n}', 'Több hely: {m}')), 'F276: új, nem deklarált helyőrző: nem szövegváltozás')
    ellenoriz(cs(alap, alap.replace('Egy hely: {n}', 'Egy hely')), 'F276: elhagyott helyőrző: szövegváltozás')
    ellenoriz(not cs('', ''), 'F276: üres tábla: nincs fejléc: nem szövegváltozás (a tesztsor fut)')

    regi_root = P.ROOT
    with tempfile.TemporaryDirectory(prefix='kapuritk_') as d:
        def g(*a):
            r = subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'] + list(a),
                               cwd=d, capture_output=True, encoding='utf-8')
            if r.returncode != 0:
                raise RuntimeError('git %s: %s' % (' '.join(a), r.stderr.strip()))
            return r.stdout.strip()

        def commit(fajlok):
            for ut, tart in fajlok.items():
                os.makedirs(os.path.join(d, os.path.dirname(ut)), exist_ok=True)
                with open(os.path.join(d, ut), 'w', encoding='utf-8') as f:
                    f.write(tart)
                g('add', ut)
            g('commit', '-q', '-m', 'c')
            return g('rev-parse', 'HEAD')

        T = P.LAP_SABLON_TABLA
        g('init', '-q', '-b', 'main')
        c0 = commit({T: alap, 'adat/lapgen_bemenetek.tsv': 'kod\tutvonal\nB1\tadat/elofordulasok.tsv\n'})
        c_szoveg = commit({T: alap.replace('Több hely', 'Több igehely')})
        c_param = commit({T: alap.replace('n:szam', 'n:szam, m:szam', 1)})
        P.ROOT = d
        try:
            kell = lambda fajlok, a, f: P.lapgen_teszt_kell(fajlok, d, a, f)
            ellenoriz(not kell([T], c0, c_szoveg), 'F276: a sablontábla szövegváltozása nem kér lapgen-tesztsort')
            ellenoriz(kell([T], c_szoveg, c_param), 'F276: a sablontábla paraméterlista-változása kéri a tesztsort')
            ellenoriz(kell([T], None, 'HEAD'), 'F276: alap nélkül a tábla kódnak számít: a tesztsor fut')
            ellenoriz(kell([T, 'eszkozok/lapgen/szamitas/x.py'], c0, c_szoveg), 'F276: szöveg + .py: a tesztsor fut')
            ellenoriz(kell([T, 'adat/lapgen_bemenetek.tsv'], c0, c_szoveg), 'F276: szöveg + más lapgen-tábla: a tesztsor fut')
            ellenoriz(kell(['adat/lapgen_ismert_bukasok.tsv'], c0, c_szoveg), 'F276: a kapu ismert-listája továbbra is kéri')
            ellenoriz(P.lap_erintes([T], d)[0], 'F276: a szövegváltozás a lapot érinti (a generálás nem marad ki, csak a tesztsor)')
            ellenoriz(kell([T], c0, 'nincs-ilyen-ref'), 'F276: olvashatatlan fej: a tesztsor fut (biztonságos irány)')

            # a részleges mód: az utolsó zöld tesztsor óta változott fájlok döntenek
            class _A:
                def __init__(self, **k):
                    self.reszleges = k.get('reszleges', True)
                    self.lepes = k.get('lepes')
                    self.gyors = k.get('gyors', False)
                    self.helyi_lapgen = False
            py = 'eszkozok/lapgen/szamitas/x.py'
            c_py = commit({py: 'x = 1\n'})
            c_dok = commit({'naplok/F276_jelentes.md': 'jelentés\n'})
            c_dok2 = commit({'naplok/F276_masik.md': 'más\n'})
            teljes = [py, 'naplok/F276_jelentes.md', 'naplok/F276_masik.md']
            f = lambda zold, a=None, fej_=None, **k: P.f251_kell(teljes, a or _A(**k), c0, fej_ or c_dok2, d, zold)
            ellenoriz(not f({P.F251_KULCS: c_py}), 'F276: zöld tesztsor a .py után, azóta csak dokumentum: a tesztsor nem fut újra')
            ellenoriz(f({}), 'F276: nincs zöld jegyzés: a tesztsor fut')
            ellenoriz(f({P.F251_KULCS: c0}), 'F276: a zöld jegyzés óta .py változott: a tesztsor fut')
            ellenoriz(f({P.F251_KULCS: 'f' * 40}), 'F276: a jegyzett fej nincs meg: a tesztsor fut')
            ellenoriz(f({P.F251_KULCS: c_py}, reszleges=False), 'F276: teljes kapu (nem részleges): a tesztsor fut a jegyzés ellenére is')
            ellenoriz(f({P.F251_KULCS: c_py}, lepes='F251'), 'F276: --lepes: a teljes diff dönt')
            ellenoriz(not f({P.F251_KULCS: c_dok2}), 'F276: a jegyzés a fej: nincs mit futtatni')
            ellenoriz(not P.f251_kell(['naplok/x.md'], _A(), c0, c_dok2, d, {}), 'F276: dokumentum-diff, jegyzés nélkül sem kell')
            # a helyi gép megállása ugyanazt a döntést követi (a jegyzés a .git alatt)
            P.zold_ment(P.zold_utvonal(), {P.F251_KULCS: c_py})
            ellenoriz(P.zold_beolvas(P.zold_utvonal()) == {P.F251_KULCS: c_py}, 'F276: a zöld jegyzés őrzi az F251 kulcsot')
            ellenoriz(not P.lapgen_helyben_megall(teljes, _A(), 'nt', alap=c0, fej=c_dok2),
                      'F276: részleges mód, a zöld tesztsor óta csak dokumentum: a helyi gép sem áll meg')
            ellenoriz(P.lapgen_helyben_megall(teljes, _A(reszleges=False), 'nt', alap=c0, fej=c_dok2),
                      'F276: teljes kapu: a helyi gép megáll (a tesztsor fut)')
        finally:
            P.ROOT = regi_root

    # az osztálykapu a lépéslistán: a sablontábla és a kapu fájljai érintik, a dokumentum nem
    ellenoriz(P.L_OSZTALY in P.LEPES_AZON, 'F276: az osztálykapu kihagyható lépés (részleges mód)')
    ellenoriz(P.L_OSZTALY in P.fajl_lepesei('adat/lapgen_sablonok.tsv'), 'F276: a sablontábla érinti az osztálykaput')
    ellenoriz(P.L_OSZTALY in P.fajl_lepesei('eszkozok/sablon_osztalykapu.py'), 'F276: a kapu kódja érinti az osztálykaput')
    ellenoriz(P.L_OSZTALY not in P.fajl_lepesei('naplok/F276_jelentes.md'), 'F276: a jelentés nem érinti az osztálykaput')
    ellenoriz(P.L_OSZTALY in P.gyors_lepesek(['adat/lapgen_sablonok.tsv']), 'F276: a gyors próba futtatja az osztálykaput a tábla változásán')
    ellenoriz(P.L_OSZTALY not in P.gyors_lepesek(['naplok/F276_jelentes.md']), 'F276: a gyors próba nem futtatja dokumentumon')
    zold = {l: 'a' * 40 for l in P.LEPES_AZON}
    fut_, _ = P.lepesek_futtatasa(zold, 'b' * 40, lambda a, b: [('M', 'naplok/F276_jelentes.md'), ('M', 'F276_X_BRIEF.md')])
    ellenoriz(fut_ == {P.L_E18}, 'F276: jelentés + brief-fejléc után csak az E18 fut (%s)' % sorted(fut_))
    fut_, _ = P.lepesek_futtatasa(zold, 'b' * 40, lambda a, b: [('M', 'adat/lapgen_sablonok.tsv')])
    ellenoriz(P.L_OSZTALY in fut_, 'F276: a sablontábla változása után az osztálykapu fut')

    # F276 (3): a csak dokumentumot érintő PR gyors próbát kap (a teljes kaput a CI adja); adatot, kódot, sablont, törlést érintő diff teljes kaput
    nem_lap = lambda f: (False, [])
    nem_e28 = lambda f: False
    dok = lambda v: P.csak_dokumentum_pr(v, lambda x: P.dokumentum_diff(x, lap_fn=nem_lap, e28_fn=nem_e28))
    ellenoriz(dok([('M', 'naplok/F276_jelentes.md'), ('A', 'dontesek/uj/f276.md'), ('A', 'nyitott/uj/f276.md'), ('M', 'IRANY.md'),
                   ('M', 'F276_KAPURITKITAS_BRIEF.md')]), 'F276 (3) jó példa: csak naplok, gyökér-*.md, dontesek/uj, nyitott/uj: gyors út')
    ellenoriz(not dok([('M', 'naplok/F276_jelentes.md'), ('M', 'adat/lapgen_sablonok.tsv')]), 'F276 (3) rossz példa: adatot is érintő diff: teljes kapu')
    ellenoriz(not dok([('M', 'naplok/x.md'), ('M', 'eszkozok/push_elott.py')]), 'F276 (3) rossz példa: kód is: teljes kapu')
    ellenoriz(not dok([('M', 'naplok/x.md'), ('M', 'lexikon/HAMART-001_TUDOMANYOS.md')]), 'F276 (3) rossz példa: lexikon/ is: teljes kapu')
    ellenoriz(not dok([('M', 'naplok/x.md'), ('M', 'sablonok/a.md')]), 'F276 (3) rossz példa: sablon is: teljes kapu')
    ellenoriz(not dok([('M', 'naplok/x.tsv')]) and not dok([('M', 'naplok/x.py')]), 'F276 (3) rossz példa: naplok/ nem .md fájlja: teljes kapu')
    ellenoriz(not dok([('D', 'naplok/x.md')]) and not dok([('R', 'naplok/x.md')]), 'F276 (3) rossz példa: törlés, átnevezés: teljes kapu')
    ellenoriz(not dok([]) and not P.csak_dokumentum_pr(None), 'F276 (3) rossz példa: üres, olvashatatlan diff: teljes kapu')
    ellenoriz(not dok([('M', 'dontesek/DONTESEK_x.md')]) and not dok([('M', 'eszkozok/README.md')]),
              'F276 (3) rossz példa: más könyvtár .md-je: teljes kapu')
    ellenoriz(not P.csak_dokumentum_pr([('M', 'naplok/x.md')], lambda v: (True and False, '')),
              'F276 (3) a lapot vagy E28-at érintő doc-diff (dokumentum_diff hamis): teljes kapu')

    # a workflow-egyezés a sablon-osztalykapu workflow-t is figyeli
    with open(P.OSZTALYKAPU_WORKFLOW, encoding='utf-8') as f:
        ow = f.read()
    wf = valos_workflow()
    ellenoriz(P.ci_egyezes(wf, ow) == [], 'F276: a valódi sablon-osztalykapu workflow egyezik a lépéslistával')
    ellenoriz(P.ci_egyezes(wf) == [], 'F276: a második workflow nélkül (szöveg megadva) nincs mit egyeztetni')
    ellenoriz(any('teszt_sablon_osztalykapu' in h for h in P.ci_egyezes(wf, ow.replace('teszt_sablon_osztalykapu.py', 'teszt_masik.py'))),
              'F276: a workflow másik tesztet hív: HIBA')
    ellenoriz(any('--alap' in h for h in P.ci_egyezes(wf, ow.replace('--alap', '--x-alap'))), 'F276: kiesett --alap: HIBA')
    ellenoriz(any('elnémítva' in h for h in P.ci_egyezes(wf, ow.replace('--kapu\n', '--kapu || true\n', 1))), 'F276: || true: HIBA')
    ellenoriz(any('feltétel nélküli' in h for h in P.ci_egyezes(wf, ow.replace('python eszkozok/sablon_osztalykapu.py --kapu\n', 'echo kiesett\n', 1))),
              'F276: a sima --kapu lépés kiesik (a --alap-os marad): HIBA')
    ellenoriz(P.L_E18 in P.gyors_lepesek(['naplok/F276_jelentes.md']) and P.L_E18 not in P.gyors_lepesek(['naplok/F276_atado.md']),
              'F276: a gyors próba a jelentésen futtatja az E18-at (Code-review szakasz), a többi naplón nem')
    ellenoriz(any('continue-on-error' in h for h in P.ci_egyezes(wf, ow.replace('- name: A kapu tesztjei', '- name: A kapu tesztjei\n        continue-on-error: true'))),
              'F276: continue-on-error: HIBA')
    ellenoriz(any('push_elott.py osztálykapu-lépésein nincs' in h for h in P.ci_egyezes(wf, ow + '      - run: python eszkozok/uj_kapu.py\n')),
              'F276: új szkript a workflow-ban, a lépéslistán kívül: HIBA')


def main():
    wf = valos_workflow()

    # 1. a valódi workflow egyezik a lépéslistával
    ellenoriz(P.ci_egyezes() == [], 'a valódi workflow egyezik a lépéslistával')

    # 2. egy hiányzó tesztlépés a workflow-ból -> HIBA
    csonka = wf.replace('python eszkozok/teszt_gyokerok_kapuk.py', 'echo kihagyva')
    hibak = P.ci_egyezes(csonka)
    ellenoriz(any('teszt_gyokerok_kapuk.py' in h for h in hibak), 'hiányzó teszt a workflow-ból: HIBA')

    # 3. megváltozott állandó argumentum (--szigoru kiesik) -> HIBA
    gyenge = wf.replace('allitas_adat.py --minden --szigoru', 'allitas_adat.py --minden')
    ellenoriz(any('allitas_adat.py' in h for h in P.ci_egyezes(gyenge)), 'kiesett --szigoru: HIBA')

    # 4. a workflow-ban van egy új, a listán kívüli szkript -> HIBA
    uj = wf.replace('python eszkozok/teszt_proza_allitas.py', 'python eszkozok/teszt_proza_allitas.py\n          python eszkozok/teszt_uj_kapu.py')
    ellenoriz(any('teszt_uj_kapu.py' in h for h in P.ci_egyezes(uj)), 'új szkript a workflow-ban, a listán kívül: HIBA')

    # 5. az egyezés-lépés hiánya -> HIBA
    ellenoriz(any('egyezés-lépés' in h for h in P.ci_egyezes(wf.replace('--ci-egyezes', ''))), 'az egyezés-lépés hiánya: HIBA')

    # 6. a megjegyzéssor nem számít hívásnak
    ellenoriz(P.python_hivasok('# python eszkozok/x.py\n  run: python eszkozok/y.py a b\n') == [('eszkozok/y.py', ' a b')],
              'a megjegyzéssor nem hívás')

    # 7. a sorvégi folytatás egy hívássá áll össze
    folyt = P.python_hivasok('python eszkozok/z.py \\\n  --a 1 \\\n  --b 2\n')
    ellenoriz(folyt and '--a 1' in folyt[0][1] and '--b 2' in folyt[0][1], 'a sorvégi folytatás összevonva')

    # 7a. F216 / 1. ellenőrzés 1.: az egyezés-kapu nem megkerülhető
    ki = wf.replace('python eszkozok/push_elott.py --ci-egyezes', '# python eszkozok/push_elott.py --ci-egyezes')
    ellenoriz(any('egyezés-lépés' in h for h in P.ci_egyezes(ki)), 'a kikommentelt egyezés-lépés: HIBA')
    ellenoriz(any('--diff-alap' in h for h in P.ci_egyezes(wf.replace('--diff-alap', '--x-alap'))),
              'a futtat.py hívásból kiesett kötelező argumentum: HIBA')
    ellenoriz(any('--pr-alap' in h for h in P.ci_egyezes(wf.replace('--pr-alap', '--x-alap'))),
              'a feladatok.py hívásból kiesett --pr-alap: HIBA')
    ellenoriz(any('elnémítva' in h for h in P.ci_egyezes(wf.replace('python eszkozok/teszt_push_elott.py', 'python eszkozok/teszt_push_elott.py || true'))),
              'a hívás után || true: HIBA')
    ellenoriz(any('continue-on-error' in h for h in P.ci_egyezes(wf.replace('- name: Szabaly-tesztek', '- name: Szabaly-tesztek\n        continue-on-error: true'))),
              'a bukó lépésen continue-on-error: HIBA')
    ellenoriz(any('K12' in h for h in P.ci_egyezes(wf.replace(' || [ "$K12" != "0" ]', ''))),
              'a K12 kilépési kód kiesik a feltételből: HIBA')
    ellenoriz(any('TESZT_KILEPES' in h for h in P.ci_egyezes(wf.replace('"$TESZT_KILEPES" != "0"', '"0" != "0"'))),
              'az összegző feltételből kiesik egy kilépési kód: HIBA')

    # 7b. F216 / 1. ellenőrzés 2.: az elmaradt ág száma (nem HIBA, figyelmeztetés)
    ellenoriz(P.lemaradas_szama('HEAD') == 0, 'a HEAD-hez képest nincs lemaradás')
    ellenoriz(P.lemaradas_szama('nincs-ilyen-ref') == 0, 'nem létező alap: 0 (nem HIBA)')
    rc, _, _ = P.git('rev-parse', 'HEAD~1')
    if rc == 0:
        ellenoriz(P.lemaradas_szama('HEAD') == 0, 'a lemaradás a HEAD..alap irányú')

    # 8. a lépés-futtató: bukó lépés HIBA-sorral és nyilvántartással, rendben lévő lépés nem
    fut = P.Futas()
    puf = io.StringIO()
    with redirect_stdout(puf):
        rc_jo, _ = fut.lepes('jó', [sys.executable, '-c', 'print("rendben")'])
        rc_rossz, _ = fut.lepes('rossz', [sys.executable, '-c', 'print("- `HIBA` x.md:1 -- baj"); raise SystemExit(1)'])
    ki = puf.getvalue()
    ellenoriz(rc_jo == 0 and rc_rossz == 1 and len(fut.hibas) == 1 and fut.hibas[0][0] == 'rossz', 'a futtató csak a bukó lépést jegyzi')
    ellenoriz('HIBA     rossz' in ki and '`HIBA` x.md:1' in ki, 'a bukó lépés HIBA-sora kiíródik')

    # 9. a parancssori --ci-egyezes a valódi fájlon 0
    r = subprocess.run([sys.executable, os.path.join(P.ROOT, 'eszkozok', 'push_elott.py'), '--ci-egyezes'],
                       capture_output=True, encoding='utf-8', cwd=P.ROOT)
    ellenoriz(r.returncode == 0, '--ci-egyezes kilépési kódja 0')

    # 10. F223: a részleges mód leképezése és a biztonsági szabály
    mind = frozenset(P.LEPES_AZON)
    ellenoriz(P.erintett_lepesek([('M', 'F223_RESZLEGES_KAPU_BRIEF.md')])[0] == {P.L_E18},
              'brief-fejléc-változás: csak az E18 érintett (a csomag-, adat- és tesztlépések kimaradnak)')
    ellenoriz(P.erintett_lepesek([('M', 'FELADATOK.md'), ('M', 'FELADATTERKEP.html'), ('M', 'feladatterkep.json')])[0] == {P.L_E18},
              'a feladatkövető generált fájljai: csak az E18 érintett')
    ellenoriz(P.erintett_lepesek([('M', 'naplok/F223_jelentes.md'), ('A', 'dontesek/uj/x.md'), ('M', '.claude/commands/kovetkezo.md')])[0] == set(),
              'csak .md napló/döntés/parancs: egyik kihagyható lépés sem érintett')
    ellenoriz(P.erintett_lepesek([('M', 'eszkozok/x.py')])[0] == mind, 'ismeretlen kódfájl: minden lépés érintett (biztonságos irány)')
    ellenoriz(P.erintett_lepesek([('M', '.github/workflows/ellenorzes.yml')])[0] == mind, 'workflow-változás: minden lépés érintett')
    adat = P.erintett_lepesek([('M', 'adat/elofordulasok.tsv')])[0]
    ellenoriz(adat == mind,
              'adatváltozás: minden lépés érintett (az E18 és az osztálykapu is olvas adattáblát; F290 javítóköre)')
    for ismeretlen in ('valami.xyz', 'naplok/szkript.py', 'naplok/adat.tsv', '.claude/settings.json', 'uj_konyvtar/x.md'):
        ek, ok = P.erintett_lepesek([('M', 'F223_RESZLEGES_KAPU_BRIEF.md'), ('M', ismeretlen)])
        ellenoriz(ek is None and ismeretlen in ok, 'ismeretlen fájl (%s): teljes kapu' % ismeretlen)
    ellenoriz(P.erintett_lepesek([('M', 'IRANY.md')]) == (set(), ''), 'az IRANY.md ismert dokumentum: nem kér teljes kaput')
    for st in ('D', 'R', 'T', 'C'):
        ellenoriz(P.erintett_lepesek([(st, 'naplok/x.md')])[0] is None, 'a(z) %s státuszú változás: teljes kapu' % st)
    ellenoriz(P.fajl_lepesei('naplok\\x.md') == frozenset(), 'a Windows-útvonal perjelre normalizálódik')

    # 10a1. F290 (a push előtti kapu gyorsítása): az `eszkozok/*.py` kód import-bizonyítású lépésleképezése.
    # A saját szkript/teszt (és a rá tranzitívan hivatkozó kód) az érintő; az E2–E39 diff-hatókörű szabályai a teljes
    # fajlefedést adják a többi oldalon, ezért a szűkítés a kapu eredményén nem rövidíti meg a biztosított irányt.
    ellenoriz(P.L_E18 in P.fajl_lepesei('eszkozok/feladatok.py'), 'a feladatok.py az E18-at (saját szkript) érinti')
    ellenoriz(P.L_OSZTALY in P.fajl_lepesei('eszkozok/sablon_osztalykapu.py'), 'az osztálykapu kódja az osztálykaput érinti')
    ellenoriz(P.L_TESZT_KINYER in P.fajl_lepesei('eszkozok/visszhang/tanu_kinyer.py'),
              'a tanu_kinyer.py a kinyerő-ellenőrzést érinti')
    # pozitív bizonyítás: a lépés saját szkriptjének (közvetlen vagy tranzitív) függősége érinti a lépést (a független
    # ellenőr 1. lelete: a modulnév-illesztés az `eszkozok/` előtag nélküli úton soha nem talált, így ezek kimaradtak)
    ellenoriz(P.L_E1 in P.fajl_lepesei('eszkozok/gate.py'), 'az ellenoriz.py `import gate` függősége az E1-et érinti')
    ellenoriz(P.L_OSZTALY in P.fajl_lepesei('eszkozok/lapgen/hibafajta.py'),
              'a sablon_osztalykapu.py `from lapgen import hibafajta` függősége az osztálykaput érinti')
    ellenoriz(P.L_OSZTALY in P.fajl_lepesei('eszkozok/lapgen/szoveg.py'),
              'a zárójeles `from lapgen.szoveg import (…)` függőség az osztálykaput érinti')
    elemei = [('eszkozok/lapgen/hibafajta.py', 'lapgen/hibafajta.py', 'hibafajta.py'), ('eszkozok/gepsor.py', 'gepsor.py', 'gepsor.py')]
    ellenoriz(P._kod_talal_modul('lapgen.hibafajta', elemei) == {'eszkozok/lapgen/hibafajta.py'}
              and P._kod_talal_modul('gepsor', elemei) == {'eszkozok/gepsor.py'}, 'a modulnév a teljes, eszkozok/-os úttal egyezik')
    ellenoriz(P._kod_hivatkozasok('from lapgen.szoveg import (Horgony, Igehely,  # x\n    Kezi)\n') >= {'lapgen.szoveg', 'lapgen.szoveg.Kezi'},
              'a zárójeles, többsoros import tokent ad')
    ellenoriz(P._kod_hivatkozasok('from a.b import c, \\\n    d\n') >= {'a.b', 'a.b.d'}, 'a `\\`-sel folytatott import tokent ad')
    for dyn in ('m = importlib.import_module(nev)\n', 'importlib.reload(P)\n', 'x = __import__(n)\n',
                'spec = importlib.util.spec_from_file_location("x", ut)\n', 'runpy.run_path(ut)\n'):
        ellenoriz(P._kod_hivatkozasok(dyn) is None, 'nem literál dinamikus betöltés: None (minden lépés): %r' % dyn)
    ellenoriz(P._kod_hivatkozasok("m = importlib.import_module('lapgen.szoveg')\n") == {'lapgen.szoveg'},
              'a literál import_module hivatkozás')
    ellenoriz(P.erintett_lepesek([('A', 'eszkozok/gepsor.py')])[0] == set(P.LEPES_AZON),
              'az új (A) kódfájl minden lépést érint (a felfedezése statikusan nem látszik)')
    ellenoriz(P.L_OSZTALY in P.fajl_lepesei('eszkozok/lapgen/megjelenites/md/__init__.py')
              and P.L_OSZTALY in P.fajl_lepesei('eszkozok/lapgen/megjelenites/__init__.py'),
              'a `from lapgen.megjelenites.md.iro import …` szülőcsomagjainak __init__.py-ja is függőség (lefut az importkor)')
    for t in ('adat/olvasoi_nevtabla.tsv', 'konkordancia/Konyv_normalizalo_tabla.tsv', 'adat/kovetelmenyek.tsv'):
        ellenoriz(P.erintett_lepesek([('M', t)])[0] == set(P.LEPES_AZON),
                  'az adat-/forrásréteg (%s) minden lépést érint (az osztálykapu és az E18 is olvas innen)' % t)
        ellenoriz(P.teljes_lepesek({}, 'f' * 40, 'e' * 40, None, lambda a, b, t=t: [('M', t)]) == set(P.LEPES_AZON),
                  'a teljes kapu adat-diffen (%s) nem szűkít' % t)
    ellenoriz(P.fajl_lepesei('eszkozok/lapgen/szamitas/x.py') == frozenset(P.LEPES_AZON), 'nem létező kódfájl: minden lépés')
    ellenoriz(P.fajl_lepesei('eszkozok\\ellenoriz.py') == P.fajl_lepesei('eszkozok/ellenoriz.py'), 'a Windows-útvonalú kódfájl is ugyanazt éri')
    # a gráfépítés hibájánál is a biztonságos irány (a _kod_adj None) — a leképezés soha nem szűkít üresre
    for f in ('eszkozok/gepsor.py', 'eszkozok/ellenoriz.py'):
        ellenoriz(bool(P.fajl_lepesei(f)) and set(P.fajl_lepesei(f)) <= mind, 'a %s leképezése nem üres, a teljes halmaz része' % f)

    # 10a. a minta-leképezés nem üres, és minden lépés-azonosító szerepel legalább egy mintában
    ellenoriz(set().union(*[l for _, _, l in P.RESZLEGES_LEKEPEZES]) == mind, 'minden lépés-azonosítót legalább egy minta érint')

    # 10b. az E35 (csomagexport-összevetés) brieffejlécre, naplóra és .md-re nem indul; adat-táblára és az exportgenerátorra igen
    sys.path.insert(0, os.path.join(P.ROOT, 'eszkozok', 'ellenorzes'))
    import szabalyok as SZ
    ellenoriz(SZ.e35_kivalto_fajlok(['F223_RESZLEGES_KAPU_BRIEF.md', 'naplok/F223_jelentes.md', 'CSAPDAK.md']) == [],
              'E35: a brief, a napló és a .md nem váltja ki')
    ellenoriz(SZ.e35_kivalto_fajlok(['adat/elofordulasok.tsv', 'eszkozok/nyilt_mag_export.py']) ==
              ['adat/elofordulasok.tsv', 'eszkozok/nyilt_mag_export.py'], 'E35: az adat-tábla és az exportgenerátor kiváltja (a leképezés mindkettőt a teljes körbe vonja)')

    # 10c. a futó lépések a zöld jegyzésből
    def vf(sorok):
        return lambda honnan, fej: sorok

    f_, ok = P.lepesek_futtatasa({}, 'f' * 40, vf([]))
    ellenoriz(f_ == mind and all('első futás' in v for v in ok.values()), 'zöld jegyzés nélkül (első futás): minden lépés fut')
    f_, _ = P.lepesek_futtatasa({l: 'a' * 40 for l in P.LEPES_AZON}, 'a' * 40, vf(None))
    ellenoriz(f_ == set(), 'a jegyzett fej a mostani: semmi sem fut (a diff nem is kell)')
    f_, _ = P.lepesek_futtatasa({l: 'a' * 40 for l in P.LEPES_AZON}, 'b' * 40, vf([('M', 'F1_X_BRIEF.md')]))
    ellenoriz(f_ == {P.L_E18}, 'jegyzett fej óta csak egy brief változott (pl. main-behozás): csak az E18 fut')
    f_, ok = P.lepesek_futtatasa({l: 'a' * 40 for l in P.LEPES_AZON}, 'b' * 40, vf([('M', 'F1_X_BRIEF.md'), ('M', 'ismeretlen.dat')]))
    ellenoriz(f_ == mind, 'jegyzett fej óta ismeretlen fájl: minden lépés fut')
    f_, ok = P.lepesek_futtatasa({l: 'a' * 40 for l in P.LEPES_AZON}, 'b' * 40, vf(None))
    ellenoriz(f_ == mind and all('nem olvasható' in v for v in ok.values()), 'a diff nem olvasható: minden lépés fut')
    vegyes = {l: 'a' * 40 for l in P.LEPES_AZON}
    del vegyes[P.L_E1]
    f_, _ = P.lepesek_futtatasa(vegyes, 'b' * 40, vf([('M', 'naplok/x.md')]))
    ellenoriz(f_ == {P.L_E1}, 'csak a jegyzés nélküli lépés fut, ha a változás egyiket sem érinti')
    # az ág alapja a viszonyítási pont, ha nincs zöld jegyzés
    f_, ok = P.lepesek_futtatasa({}, 'f' * 40, vf([('M', 'naplok/x.md')]), alap='e' * 40)
    ellenoriz(f_ == set(), 'zöld jegyzés nélkül, alap megadva, csak naplok/*.md változott: egyetlen lépés sem fut')
    f_, ok = P.lepesek_futtatasa({}, 'f' * 40, vf([('M', 'naplok/x.md'), ('M', 'ismeretlen.dat')]), alap='e' * 40)
    ellenoriz(f_ == mind, 'zöld jegyzés nélkül, alap megadva, ismeretlen fájl: minden lépés fut')
    f_, _ = P.lepesek_futtatasa({}, 'f' * 40, vf(None), alap='e' * 40)
    ellenoriz(f_ == mind, 'zöld jegyzés nélkül, alap megadva, olvashatatlan diff: minden lépés fut')
    f_, _ = P.lepesek_futtatasa({}, 'f' * 40, vf([('M', 'naplok/x.md')]), alap=None)
    ellenoriz(f_ == mind, 'zöld jegyzés nélkül, alap None: minden lépés fut (a régi viselkedés)')
    f_, _ = P.lepesek_futtatasa({}, 'f' * 40, vf(None), alap='f' * 40)
    ellenoriz(f_ == set(), 'zöld jegyzés nélkül, alap == fej: semmi sem fut')
    f_, _ = P.lepesek_futtatasa(vegyes, 'b' * 40, vf([('M', 'naplok/x.md')]), alap='e' * 40)
    ellenoriz(f_ == set(), 'vegyes: a jegyzett lépés a jegyzéstől, a többi az alaptól mér; egyik sem érintett')
    f_, _ = P.lepesek_futtatasa(vegyes, 'b' * 40, lambda h, f: [('M', 'naplok/x.md')] if h == 'e' * 40 else [('M', 'F1_X_BRIEF.md')], alap='e' * 40)
    ellenoriz(f_ == {P.L_E18}, 'vegyes: a jegyzés nélküli E1 az alaptól (nem érintett), a jegyzettek a jegyzéstől mérnek (E18)')

    # 10c2. F291 (t4): a TELJES kapu tartalom-alapú szűkítése (a szerkezeti főok elzárása) — ugyanaz a bizonyított
    # leképezés, mint a részleges módé: a lépés a jegyzett feje óta (jegyzés nélkül: az ág alapja óta) érintő fájl
    # változásán fut. A CI változatlanul teljes; ez csak a helyi kaput rövidíti. A zöld jegyzés csak tiszta fán, zöld
    # teljes futás után keletkezik, a bukott lépésé törlődik (zold_jegyez), ezért a kihagyás a zöld eredményt nem gyengíti.
    mind_t = frozenset(P.LEPES_AZON)
    # üres zöld jegyzés, az ág alapja óta csak dokumentum (a 16 „üres diff mégis teljes kapu” futás esete): egyik
    # kihagyható lépés sem fut; az ág alapja óta ismeretlen fájl: minden lépés fut (a biztonságos irány)
    ellenoriz(P.teljes_lepesek({}, 'f' * 40, 'e' * 40, None, vf([('M', 'naplok/x.md')])) == set(),
              'teljes: üres jegyzés, ág alapja óta dokumentum: egyik kihagyható lépés sem fut')
    ellenoriz(P.teljes_lepesek({}, 'f' * 40, 'e' * 40, None, vf([('M', 'naplok/x.md'), ('M', 'ismeretlen.dat')])) == mind_t,
              'teljes: üres jegyzés, ág alapja óta ismeretlen fájl: minden lépés fut')
    # zöld jegyzés óta csak dokumentum/brief változott: a teljes kapu sem futtatja újra a kihagyható lépéseket
    ellenoriz(P.teljes_lepesek({l: 'a' * 40 for l in P.LEPES_AZON}, 'b' * 40, 'e' * 40, None,
                               lambda a, b: [('M', 'naplok/x.md'), ('M', 'F291_X_BRIEF.md')]) == {P.L_E18},
              'teljes: a jegyzett fej óta csak napló és brief: csak az E18 fut')
    # a jegyzett fej óta egy adatfájl változott: minden lépés fut (az adat-/forrásréteg leképezése a biztonságos irány)
    fut_t, _ = P.lepesek_futtatasa({l: 'a' * 40 for l in P.LEPES_AZON}, 'b' * 40, vf([('M', 'adat/elofordulasok.tsv')]))
    ellenoriz(fut_t == mind, 'teljes: a jegyzett fej óta adatváltozás: minden lépés fut')
    # olvashatatlan diff a jegyzett fej óta: a teljes kapu is minden lépést futtat
    ellenoriz(P.teljes_lepesek({l: 'a' * 40 for l in P.LEPES_AZON}, 'b' * 40, 'e' * 40, None, vf(None)) == mind_t,
              'teljes: olvashatatlan diff a jegyzett fej óta: minden lépés fut')
    # egyedi --alap: zöld jegyzés nélkül minden lépés fut (a main hibája nem ezen az ágon derül ki, a CI az irányadó)
    ellenoriz(P.teljes_lepesek({}, 'f' * 40, 'e' * 40, 'E1', vf([('M', 'naplok/x.md')])) == mind_t,
              'teljes: egyedi --alap, zöld jegyzés nélkül: minden lépés fut')
    # vegyes jegyzés: a jegyzés nélküli lépés az ág alapjától, a jegyzettek a jegyzéstől mérnek (a CI-vel azonos irány)
    vegyes_t = {l: 'a' * 40 for l in P.LEPES_AZON}
    del vegyes_t[P.L_E1]
    ellenoriz(P.teljes_lepesek(vegyes_t, 'b' * 40, 'e' * 40, None,
                               lambda h, f: [('M', 'naplok/x.md')] if h == 'e' * 40 else [('M', 'F1_X_BRIEF.md')]) == {P.L_E18},
              'teljes: vegyes jegyzés, brief az ág alapja óta: csak az E18 fut')

    # 10d. a zöld jegyzés: kör-oda-vissza, hibás/más verziójú fájl érvénytelen
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        ut = os.path.join(td, P.ZOLD_FAJL)
        ellenoriz(P.zold_beolvas(ut) == {}, 'nincs jegyzésfájl: üres')
        P.zold_ment(ut, {P.L_E1: 'c' * 40})
        ellenoriz(P.zold_beolvas(ut) == {P.L_E1: 'c' * 40}, 'a jegyzés kör-oda-vissza egyezik')
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('{"verzio": %d, "lepesek": {"%s": "c"}}' % (P.ZOLD_VERZIO + 1, P.L_E1))
        ellenoriz(P.zold_beolvas(ut) == {}, 'más verziójú jegyzés: érvénytelen (teljes kapu)')
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('nem json')
        ellenoriz(P.zold_beolvas(ut) == {}, 'olvashatatlan jegyzés: érvénytelen (teljes kapu)')
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('{"verzio": %d, "lepesek": {"ismeretlen-lepes": "c"}}' % P.ZOLD_VERZIO)
        ellenoriz(P.zold_beolvas(ut) == {}, 'ismeretlen lépés-azonosító a jegyzésben: eldobva')

    # 10e. a leképezés lefedi a `--ci-egyezes` lépéslistát: a teljes kaput a --reszleges nem gyengíti
    ellenoriz(P.ci_egyezes() == [], 'a részleges mód nem változtatja a CI-egyezést')

    # 11. gyors próba (--gyors): a lépések, a tesztek és a lapgenerálás a változáshoz kötve
    ellenoriz(P.gyors_lepesek(['eszkozok/gepsor.py']) == set(), 'gyors: egy kódfájl nem indítja az E1/E38–E39/E18 lépést')
    ellenoriz(P.gyors_lepesek(['adat/elofordulasok.tsv']) == {P.L_E1, P.L_GYOKEROK, P.L_TESZT_KINYER},
              'gyors: az adat az adatkapukat indítja')
    ellenoriz(P.gyors_lepesek(['F241_GENERATOR_UJ_C_BRIEF.md', 'eszkozok/feladatok.py']) == {P.L_E18}, 'gyors: brief és feladatok.py: E18')
    ellenoriz(P.gyors_lepesek(['eszkozok/ellenoriz.py']) == {P.L_E1}, 'gyors: az ellenoriz.py az E1-et indítja')
    forrasok = {'t/a.py': 'import gepsor\n', 't/b.py': 'import gepsorok\n', 't/c.py': 'semmi\n'}
    ellenoriz(P.gyors_tesztek(['eszkozok/gepsor.py'], ['t/a.py', 't/b.py', 't/c.py'], forrasok.get) == ['t/a.py'],
              'gyors: csak a változott modulra név szerint hivatkozó teszt fut')
    ellenoriz(P.gyors_tesztek(['t/c.py'], ['t/a.py', 't/c.py'], forrasok.get) == ['t/c.py'], 'gyors: a változott tesztfájl fut')
    ellenoriz(P.gyors_tesztek(['adat/x.tsv'], ['t/a.py'], forrasok.get) == [], 'gyors: adatváltozásra kódteszt nem fut')
    ellenoriz('eszkozok/teszt_push_elott.py' in P.gyors_tesztek(['eszkozok/push_elott.py']), 'gyors: valódi lista, a push_elott tesztje')
    forrasok2 = {'t/d.py': "LISTA = ['eszkozok/gepsor.py']\n", 't/e.py': "x = os.path.join(R, 'gepsor.py')\n",
                 't/f.py': 'from eszkozok import gepsor\n', 't/g.py': 'import os, gepsor\n'}
    ellenoriz(P.gyors_tesztek(['eszkozok/gepsor.py'], sorted(forrasok2), forrasok2.get) == ['t/e.py', 't/f.py', 't/g.py'],
              'gyors: a könyvtárral idézett útvonal adat, nem betöltés; a fájlútról és a csomagból betöltés igen')
    ellenoriz('eszkozok/ellenorzes/tesztek/test_szabalyok.py' not in P.gyors_tesztek(['eszkozok/teszt_push_elott.py']),
              'gyors: a test_szabalyok fixture-listája nem indítja a lassú tesztet')
    ellenoriz(P.lap_erintes(['eszkozok/gepsor.py']) == (False, []), 'gyors: nem lapbemenet: nincs lapgenerálás')
    ellenoriz(P.lap_erintes(['eszkozok/lapgen/x.py']) == (True, None), 'gyors: a generátor kódja: minden lap')
    ellenoriz(P.lap_erintes(['adat/elofordulasok.tsv']) == (True, None), 'gyors: közös bemenet: minden lap')
    ellenoriz(P.lap_erintes(['motivumok/TEREMT-001.md']) == (True, ['TEREMT-001']), 'gyors: motivumok/<ID>.md: csak az a lap')
    ellenoriz(P.lap_erintes(['naplok/KIADAS_HAMART-001_lektor.md', 'motivumok/TEREMT-001.md']) == (True, ['HAMART-001', 'TEREMT-001']),
              'gyors: két <ID>-s bemenet: két lap')

    # F251 (ellenőr 1, 1. és 5.): a lapgen-tesztsor feltétele a generátor és tesztjei importált `eszkozok/` moduljait is látja (ideiglenes fa)
    with tempfile.TemporaryDirectory(prefix='lapgen_fugg_') as td:
        fa = {
            'eszkozok/lapgen/__init__.py': '',
            'eszkozok/lapgen/bemenet/gerinc.py': 'import os\nfrom szotari_glossza import x\nfrom lapgen import fo\n',
            'eszkozok/lapgen/tesztek/teszt_a.py': 'class A:\n    def setUp(self):\n        import lexikon_general\n',
            'eszkozok/lapgen/tesztek/futtat.py': 'import gepsor\n',
            'eszkozok/szotari_glossza.py': 'import kiejtes, re\n',
            'eszkozok/kiejtes.py': 'from csomag.al import y\n',
            'eszkozok/lexikon_general.py': '',
            'eszkozok/csomag/__init__.py': '', 'eszkozok/csomag/al.py': '',
            'eszkozok/gepsor.py': '', 'eszkozok/fuggetlen.py': 'import szotari_glossza\n',
            'adat/lapgen_bemenetek.tsv': 'kod\tutvonal\nB1\tadat/elofordulasok.tsv\n',
        }
        for ut, tart in fa.items():
            os.makedirs(os.path.join(td, os.path.dirname(ut)), exist_ok=True)
            with open(os.path.join(td, ut), 'w', encoding='utf-8') as f:
                f.write(tart)
        fugg = P.lapgen_fuggosegek(td)
        ellenoriz(fugg == {'eszkozok/szotari_glossza.py', 'eszkozok/kiejtes.py', 'eszkozok/lexikon_general.py',
                           'eszkozok/csomag/__init__.py', 'eszkozok/csomag/al.py'},
                  'F251: a generátor és tesztjei importált moduljai tranzitívan, csomaggal; a futtató és a nem importált modul nem (%s)'
                  % sorted(fugg))
        ellenoriz(P.lap_erintes(['eszkozok/kiejtes.py'], td) == (True, None), 'F251: tranzitív függőség: minden lap')
        ellenoriz(P.lapgen_teszt_kell(['eszkozok/lexikon_general.py'], td), 'F251: a teszt által importált modul: a tesztsor fut')
        ellenoriz(not P.lapgen_teszt_kell(['eszkozok/fuggetlen.py', 'eszkozok/gepsor.py'], td), 'F251: nem függőség: a tesztsor nem fut')
        ellenoriz(P.lap_erintes(['adat/lapgen_ismert_bukasok.tsv'], td) == (False, []) and P.lapgen_teszt_kell(
            ['adat/lapgen_ismert_bukasok.tsv'], td), 'F251: az ismert lista: a tesztsor fut, a lap nem generálódik')
        ellenoriz(P.lapgen_teszt_kell(['eszkozok\\lapgen_teszt_kapu.py'], td), 'F251: a kapu kódja (Windows-úttal is): a tesztsor fut')

        # F282/E1: a helyszám-kapu csak a lapot érintő diffnél fut, saját (munkafánkénti) lapkönyvtárral; a gyors próbában nem
        ellenoriz(P.helyszam_parancs(['naplok/F282_jelentes.md', 'CLAUDE.md'], None, 'HEAD', False, 'origin/main', td) is None,
                  'F282: nem lapot érintő diffnél a helyszám-kapu nem fut')
        hp = P.helyszam_parancs(['eszkozok/lexikon_general.py'], None, 'HEAD', False, 'origin/main', td)
        ellenoriz(hp is not None and '--general' in hp and '--kapu' in hp, 'F282: lapot érintő diffnél a helyszám-kapu fut, maga generál')
        ellenoriz(hp is not None and hp[hp.index('--lapok') + 1].replace('\\', '/').split('/')[-2:-1] == ['helyszam'] and
                  os.path.basename(td.rstrip('/\\')) in hp[hp.index('--lapok') + 1],
                  'F282: a helyszám-kapu a munkafa saját lapkönyvtárát adja át (nem a közös gyors_proba-t)')
        ellenoriz(P.helyszam_parancs(['eszkozok/lexikon_general.py'], None, 'HEAD', True, 'origin/main', td) is None,
                  'F282: a gyors próbában a helyszám-kapu kihagyva')

    # a lapgen-tesztsor helyben nem indul (két gép, 2026-12-05): megáll, felülíró kapcsolóval megy
    class _A:
        def __init__(self, **k):
            self.helyi_lapgen = k.get('helyi', False)
            self.gyors = k.get('gyors', False)
            self.lepes = k.get('lepes')
    gen = ['eszkozok/lapgen/szamitas/x.py']
    ellenoriz(P.lapgen_helyben_megall(gen, _A(), 'nt'), 'helyi Windows-gép, lapot érintő diff: megáll')
    ellenoriz(not P.lapgen_helyben_megall(gen, _A(), 'posix'), 'a VPS-en (posix) nem áll meg')
    ellenoriz(not P.lapgen_helyben_megall(gen, _A(helyi=True), 'nt'), '--helyi-lapgen: nem áll meg')
    ellenoriz(not P.lapgen_helyben_megall(gen, _A(gyors=True), 'nt'), 'a gyors próba nem futtatja a tesztsort: nem áll meg')
    ellenoriz(not P.lapgen_helyben_megall(['naplok/x.md'], _A(), 'nt'), 'dokumentum-diff: nem áll meg')
    ellenoriz(not P.lapgen_helyben_megall(gen, _A(lepes='E18'), 'nt'), 'más lépésre szűkített futás: nem áll meg')
    ellenoriz(P.lapgen_helyben_megall(gen, _A(lepes='F251'), 'nt'), 'az F251 lépésre szűkített futás: megáll')

    # F252: a csak dokumentumot érintő diff sor nélkül fut; lapot generáló vagy E28-at indító diff soha
    nem_lap = lambda f: (False, [])
    nem_e28 = lambda f: False
    ellenoriz(P.dokumentum_diff([('M', 'naplok/x.md'), ('A', '.claude/commands/a.md'), ('M', 'MUNKAMENET.md')], lap_fn=nem_lap,
                                e28_fn=nem_e28)[0], 'dok-diff: napló, parancsfájl, szabályfájl (E18): sor nélkül')
    ellenoriz(not P.dokumentum_diff([('M', 'naplok/F252_jelentes.md'), ('A', 'dontesek/uj/a.md')])[0],
              'dok-diff: a döntésfájl (dontesek/uj/*.md) a lap bemenete (B51): sorba áll')
    ellenoriz(not P.dokumentum_diff([('M', 'naplok/x.md'), ('M', 'eszkozok/gepsor.py')], lap_fn=nem_lap, e28_fn=nem_e28)[0],
              'dok-diff: kód is változott: sorba áll')
    ellenoriz(not P.dokumentum_diff([('M', 'DONTESEK.md')], lap_fn=nem_lap, e28_fn=nem_e28)[0], 'dok-diff: E1-et érintő fájl: sorba áll')
    ellenoriz(not P.dokumentum_diff([('M', 'ismeretlen.txt')], lap_fn=nem_lap, e28_fn=nem_e28)[0], 'dok-diff: ismeretlen út: sorba áll')
    ellenoriz(not P.dokumentum_diff([('D', 'naplok/x.md')], lap_fn=nem_lap, e28_fn=nem_e28)[0], 'dok-diff: törlés: sorba áll')
    ellenoriz(not P.dokumentum_diff([], lap_fn=nem_lap, e28_fn=nem_e28)[0], 'dok-diff: üres diff: sorba áll')
    ellenoriz(not P.dokumentum_diff(None)[0], 'dok-diff: olvashatatlan diff: sorba áll')
    ellenoriz(not P.dokumentum_diff([('M', 'naplok/x.md')], lap_fn=lambda f: (True, ['X']), e28_fn=nem_e28)[0],
              'dok-diff: a lap bemenete: sorba áll')
    ellenoriz(not P.dokumentum_diff([('M', 'naplok/x.md')], lap_fn=nem_lap, e28_fn=lambda f: True)[0], 'dok-diff: E28-at indítaná: sorba áll')
    ellenoriz(not P.dokumentum_diff([('M', 'naplok/KIADAS_HAMART-001_lektor.md')])[0], 'dok-diff: valódi lapbemenet (naplok/KIADAS_*): sorba áll')
    ellenoriz(P.dokumentum_diff([('M', 'naplok/F252_jelentes.md'), ('M', 'README.md')])[0], 'dok-diff: valódi jelentés és README: sor nélkül')
    for forras in ('motivumok/X-001.md', 'tematikus_lezart/a.md', 'genezis/a.md', 'ujszovetseg/a.md', 'melyelemzesek/a.md', 'motivumlog/X-001.md'):
        ellenoriz(not P.dokumentum_diff([('M', forras)], lap_fn=nem_lap, e28_fn=nem_e28)[0],
                  'dok-diff: a forrásréteg .md-je (%s) soha nem csak dokumentum (integrátori feltétel)' % forras.split('/')[0])
    ellenoriz(P._e28_indulna(['NYITOTT_FELADATOK.md']) and not P._e28_indulna(['naplok/F252_jelentes.md']),
              'dok-diff: a valódi E28-indító (NYITOTT_FELADATOK.md) felismerve')

    sorban_teszt()
    lap_sor_fej_teszt()
    zold_jegyez_teszt()
    dontesfajl_teszt()

    # DT-F248a (gyors pont): a main-beolvasztás a gyors pont után nem az ág változása (ideiglenes git-repó)
    gyors_alap_teszt()
    kapuritkitas_teszt()

    print()
    if HIBAK:
        print('BUKOTT: %d teszt: %s' % (len(HIBAK), '; '.join(HIBAK)))
        return 1
    print('Minden teszt zöld.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
