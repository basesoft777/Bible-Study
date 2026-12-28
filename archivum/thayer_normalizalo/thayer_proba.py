#!/usr/bin/env python
"""ARCHÍV (F241-KI23.4, 2026-12-24): a beírás előtti adatra mért száraz próba; csak a naplók (`naplok/BEOLVASZTAS/thayer/`,
`naplok/THAYER_DONTESEK/`) importálják.

Thayer száraz próba (F241-KI23.1): a lapgen olvasási útja (B78 javítósorok, majd normalizáló) a közös motorral,
soronkénti csereként, próbamódban. Fájlt nem ír.

  python archivum/thayer_normalizalo/thayer_proba.py [--gyoker MAPPA]

Mér: hány szakaszban tér el a lap szövege az olvasóétól (a nyers cellától), ebből hány nem jut a lapra; hányban egyezik a beolvasztott szöveg
bájtra a lapéval; a többi változatlan-e; a próbanapló visszajátszása ugyanazt adja-e; a visszavonások az eredetit
adják-e; és a valódi tanúkapun ma hány sor menne be.
"""
import argparse
import collections
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_SAJAT = os.path.dirname(os.path.abspath(__file__))
ITT = os.path.join(os.path.dirname(os.path.dirname(_SAJAT)), 'eszkozok', 'beolvaszto')
for _p in (ITT, _SAJAT):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import alaki_szabalyok as A  # noqa: E402
import beolvaszt as B  # noqa: E402

_SZ_RX = re.compile(r'sz\d+')
_ELAVULT_RX = re.compile(r'sz\d+(~\d+)?')     # az elavult tagsor kulcsa `sz<n>~<m>` (F203)


def _lapgen(gyoker):
    ut = os.path.join(gyoker, 'eszkozok')
    if ut not in sys.path:
        sys.path.insert(0, ut)
    from lapgen.bemenet import szotar_javitas
    import thayer_normalizalo
    return szotar_javitas, thayer_normalizalo


def _thayer_fa(gyoker, strongok):
    """{(strong, sz<n>): magyar lapszöveg} a lapgen valódi szócikkfájából."""
    from lapgen import bemenet
    from lapgen.bemenet import gerinc, ubs
    b = bemenet.Bemenet(gyoker)
    g, forditasok = gerinc.gerinc(b), ubs.b14_forditasok(b)
    ki = {}
    for strong in strongok:
        szocikk = g.thayer_fa(strong, forditasok)[0][0]
        for x in ([szocikk['fej']] if szocikk['fej'] else []) + szocikk['szakaszok']:
            ki[strong, x[4]] = x[2]
    return ki


def _b78(gyoker, szotar_javitas):
    """A B78 Thayer-sorai a lapgen `SzotarHuJavitas` alakjában."""
    sorok = collections.OrderedDict()
    bajtok = B.fajl_bajtok(os.path.join(gyoker, 'adat', 'szotar_hu_javitas.tsv'))
    for r in B.tsv_sorok(bajtok, szotar_javitas.OSZLOPOK, 'szotar_hu_javitas.tsv'):
        if r['szotar'] == 'Thayer':
            sorok.setdefault(('Thayer', r['strong'], r['kulcs']), []).append(
                (r['hibas_alak'], r['javitott_alak'], 'sor %d' % r['_sor']))
    return szotar_javitas.SzotarHuJavitas(sorok), sorok


def _csere(kulcs, t, p, regi, uj, ok):
    pozik = B.elofordulasok(t, regi)
    return {'tabla': B.FORDITASOK, 'kulcs': kulcs, 'mezo': 'forditas_hu',
            'elofordulas': '%d/%d' % (pozik.index(p) + 1, len(pozik)), 'regi': regi, 'uj': uj, 'ok': ok,
            'tanuk': '', 'indok': 'száraz próba', 'proveniencia': 'manual'}


def _cserek(kulcs, nyers, b78_sorok, tn):
    """A szakasz cserélői az akkori szövegben számolt `elofordulas`-sal: B78, normalizáló, héber sorrend."""
    ki, t = [], nyers
    for hibas, javitott, _azon in b78_sorok:
        p = t.find(hibas)
        ki.append(_csere(kulcs, t, p, hibas, javitott, 'B78'))
        t = t[:p] + javitott + t[p + len(hibas):]
    for fuggveny, ok in ((tn.szerkesztesek, 'normalizalo'), (tn.heber_sorrend_szerkesztesek, 'heber_sorrend')):
        elozo, delta = t, 0
        for s, e, uj in fuggveny(elozo):
            p = s + delta
            regi = t[p:e + delta]
            if regi == uj:
                continue
            ki.append(_csere(kulcs, t, p, regi, uj, ok))
            t = t[:p] + uj + t[p + len(regi):]
            delta += len(uj) - len(regi)
    return ki


def _szakaszok(tablak):
    """(tábla, nem elavult, elavult) sorindexek: Thayer, forditas_hu, sz<n>."""
    f = tablak.tabla(B.FORDITASOK)
    elo, elavult = [], []
    for i in f.adat_sorok():
        if f.cella(i, 'szotar') != 'Thayer' or f.cella(i, 'mezo') != 'forditas_hu':
            continue
        if f.cella(i, 'allapot') == 'elavult':
            if _ELAVULT_RX.fullmatch(f.cella(i, 'jelentes_szam')):
                elavult.append(i)
        elif _SZ_RX.fullmatch(f.cella(i, 'jelentes_szam')):
            elo.append(i)
    return f, elo, elavult


def _kulcs(f, i):
    return '|'.join('%s=%s' % (o, f.cella(i, o)) for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))


def meres(gyoker=B.GYOKER):
    szotar_javitas, tn = _lapgen(gyoker)
    jav, b78 = _b78(gyoker, szotar_javitas)
    eredeti = B.Tablak(gyoker)
    f, elo, elavult = _szakaszok(eredeti)

    def lapszoveg(strong, kulcs_, nyers):
        hu = jav.javit('Thayer', strong, kulcs_, nyers) if nyers else None
        return str(tn.normalizal(hu)) if hu else (hu or '')

    m = collections.Counter()
    cserek, lap = [], {}
    for i in elo:
        strong, sz, nyers = f.cella(i, 'strong'), f.cella(i, 'jelentes_szam'), f.cella(i, 'forditas_hu')
        lapon = lapszoveg(strong, sz, nyers)
        m['szakasz'] += 1
        if lapon != nyers:
            m['elter'] += 1
            lap[i] = lapon
            cserek.extend(_cserek(_kulcs(f, i), nyers, b78.get(('Thayer', strong, sz), []), tn))
    for i in elavult:
        strong, sz, nyers = f.cella(i, 'strong'), f.cella(i, 'jelentes_szam'), f.cella(i, 'forditas_hu')
        m['elavult'] += 1
        try:
            lapon = lapszoveg(strong, sz, nyers)
        except Exception as e:                       # a B78 sor az elavult szövegre nem illik
            if type(e).__name__ != 'BemenetHiba':
                raise
            m['elavult_b78_nem_illik'] += 1
            lapon = str(tn.normalizal(nyers))
        if lapon != nyers:
            m['elavult_elter'] += 1

    # ami a lapra jut: a valódi `Gerinc.thayer_fa` (a `cim` szakaszt kihagyja, a `fej` szakaszok közül az elsőt tartja)
    sz = eredeti.tabla('adat/thayer_szakaszok.tsv')
    utvonal = {(sz.cella(i, 'strong'), 'sz' + sz.cella(i, 'sorszam')): sz.cella(i, 'utvonal') for i in sz.adat_sorok()}
    lapra = _thayer_fa(gyoker, sorted({st for st, _k in utvonal}))
    for i in elo:
        k = (f.cella(i, 'strong'), f.cella(i, 'jelentes_szam'))
        if i in lap:
            if k in lapra:
                m['elter_lapon'] += 1
            else:
                m['elter_cim' if utvonal[k] == 'cim' else 'elter_tovabbi_fej'] += 1
        if k in lapra:
            m['lapra'] += 1
            nyers = f.cella(i, 'forditas_hu')
            m['lapra_egyezik'] += int(str(lapra[k] or '') == lap.get(i, nyers))

    proba = B.alkalmaz(B.Tablak(gyoker), cserek, lanc='proba', proba=True)
    m['csere'] = len(cserek)
    uj = proba.allapot.tablak.tabla(B.FORDITASOK)
    m['egyezik'] = sum(1 for i, t in lap.items() if uj.cella(i, 'forditas_hu') == t)
    masok = [i for i in elo if i not in lap]
    m['tobbi'] = len(masok)
    m['tobbi_valtozatlan'] = sum(1 for i in masok if uj.cella(i, 'forditas_hu') == f.cella(i, 'forditas_hu'))

    vissza = B.visszajatssz(B.Allapot(B.Tablak(gyoker)), proba.sorok)
    m['visszajatszas_egyezik'] = int(vissza.tablak.tabla(B.FORDITASOK).bajtok() == uj.bajtok())

    allapot = proba.allapot
    n = len(proba.sorok)
    for s in reversed(proba.sorok):
        if s['fajta'] != 'csere':
            continue
        n += len(B.visszavonas_sorok(allapot, s, n + 1, 'próba'))
        m['visszavont_sor'] += 1
    m['visszavont_szakasz'] = len(lap)
    m['visszavonas_eredeti'] = int(uj.bajtok() == B.fajl_bajtok(eredeti.ut(B.FORDITASOK)))

    jegyzek = B.Jegyzek.betolt(gyoker)
    okok = collections.Counter()
    for r in cserek:
        jo, ok = B.tanu_itelet(r, jegyzek, gyoker)
        m['kapu_atment'] += int(jo)
        if not jo:
            okok[B.okkod(ok)] += 1
    return m, okok


def _alaki_e(t, p, regi, uj):
    """A csere alaki szabálya a `t` szövegen; None: tartalmi."""
    for nev in A.SZABALYOK:
        if A.szabaly_szerint(nev, t, p, regi, uj):
            return nev
    return None


REGI_SZABALYOK = ('nevalak', 'idezojel', 'zarojel_szokoz')      # a lapgen szabályaiból átvett három


def alaki_meres(gyoker=B.GYOKER, szabalyok=REGI_SZABALYOK):
    """A csereszám megoszlása alaki szabályokra és tartalmi okokra; és ami a valódi kapun, a tartalmi sorok NÉLKÜL, a mai
    adatra ma bemenne; ez utóbbi csak a megadott `szabalyok`-ra. -> (sorok Counter, kapu Counter). Nem ír."""
    szotar_javitas, tn = _lapgen(gyoker)
    _jav, b78 = _b78(gyoker, szotar_javitas)
    tablak = B.Tablak(gyoker)
    f, elo, _elavult = _szakaszok(tablak)
    from szotari_glossza import thayer_glossza as glossza
    sorok, kapu, csak_alaki = collections.Counter(), collections.Counter(), []
    sz = tablak.tabla('adat/thayer_szakaszok.tsv')
    jelek = {(sz.cella(i, 'strong'), 'sz' + sz.cella(i, 'sorszam')): sz.cella(i, 'jel') for i in sz.adat_sorok()}
    for i in elo:
        kulcs, nyers = _kulcs(f, i), f.cella(i, 'forditas_hu')
        b78_sorok = b78.get(('Thayer', f.cella(i, 'strong'), f.cella(i, 'jelentes_szam')), [])
        # (a) a lapgen mai cseréi, egyenként
        t = nyers
        for hibas, javitott, _azon in b78_sorok:
            p = t.find(hibas)
            nev = _alaki_e(t, p, hibas, javitott)
            sorok['B78 → alaki: %s' % nev if nev else 'tartalmi: B78 kézi javítósor'] += 1
            t = t[:p] + javitott + t[p + len(hibas):]
        jel1 = tn.szetesett_jel(t)
        jel2 = tn.nevalak(jel1)
        nevek = sum(1 for x in tn._NEV_RX.finditer(jel1))
        alaki_nev = len(A.szerkesztesek('nevalak', jel1))
        idezo = sum(1 for a, b in zip(jel2, tn.idezojel(jel2)) if a != b)
        alaki_idezo = sum(1 for s, e, uj in A.szerkesztesek('idezojel', jel2) for a, b in zip(jel2[s:e], uj) if a != b)
        sorok['alaki: zarojel_szokoz'] += 2 * len(A.szerkesztesek('zarojel_szokoz', t))
        sorok['alaki: nevalak'] += alaki_nev
        sorok['alaki: idezojel'] += alaki_idezo
        sorok['tartalmi: kétséges névalak (Sophocles, Homer, „to <név>”)'] += nevek - alaki_nev
        sorok['tartalmi: idézőjelpár héber betűvel'] += idezo - alaki_idezo
        sorok['tartalmi: árva „>” törlése'] += t.count('>') - tn.szetesett_jel(t).count('>')
        utana = tn.idezojel(tn.nevalak(tn.szetesett_jel(t)))
        sorok['tartalmi: héber szórend'] += len(tn.heber_sorrend_szerkesztesek(utana))
        # (b) csak az alaki szabályok, a mai adaton
        t = nyers
        for nev in szabalyok:
            while True:
                szerk = A.szerkesztesek(nev, t)
                if not szerk:
                    break
                s, e, uj = szerk[0]
                r = _csere(kulcs, t, s, t[s:e], uj, nev)
                r['tanuk'] = A.JEL + nev
                csak_alaki.append(r)
                t = t[:s] + uj + t[e:]
        kapu['szakasz'] += int(t != nyers)
        jel = jelek.get((f.cella(i, 'strong'), f.cella(i, 'jelentes_szam')), '')
        kapu['glossza_valtozna'] += int(t != nyers and glossza(jel, '', nyers) != glossza(jel, '', t))
        for hibas, javitott, _azon in b78_sorok:            # sorban, ahogy a lapgen alkalmazza
            if t.count(hibas) == 1:
                t = t.replace(hibas, javitott)
            else:
                kapu['b78_nem_illik_utana'] += 1
    jegyzek = B.Jegyzek.betolt(gyoker)
    allapot = B.Allapot(B.Tablak(gyoker))
    uj_sorok, elut = B.cserek_alkalmazasa(allapot, csak_alaki, 'proba', 1, jegyzek, kapu=True)
    for r in csak_alaki:
        kapu['javasolt'] += 1
        kapu['szabaly:' + r['ok']] += 1
    kapu['bement'], kapu['elutasitva'] = len(uj_sorok), len(elut)
    vissza = B.visszajatssz(B.Allapot(B.Tablak(gyoker)), uj_sorok)
    kapu['visszajatszas_egyezik'] = int(vissza.tablak.tabla(B.FORDITASOK).bajtok()
                                        == allapot.tablak.tabla(B.FORDITASOK).bajtok())
    n = len(uj_sorok)
    for s in reversed(uj_sorok):
        n += len(B.visszavonas_sorok(allapot, s, n + 1, 'próba'))
    kapu['visszavonas_eredeti'] = int(allapot.tablak.tabla(B.FORDITASOK).bajtok()
                                      == B.fajl_bajtok(tablak.ut(B.FORDITASOK)))
    return sorok, kapu


def main(argv=None):
    ap = argparse.ArgumentParser(description='Thayer száraz próba (nem ír).')
    ap.add_argument('--gyoker', default=B.GYOKER)
    a = ap.parse_args(argv)
    try:
        m, okok = meres(os.path.abspath(a.gyoker))
        sorok, kapu = alaki_meres(os.path.abspath(a.gyoker))
        _s, et = alaki_meres(os.path.abspath(a.gyoker), ('et_torles',))
    except B.Hiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2
    print('szakasz (nem elavult): %d' % m['szakasz'])
    print('a lap eltér az olvasótól: %d' % m['elter'])
    print('  ebből a lapra nem jut: cím (`cim`) %d, további fej (`fej`) %d; a lapon ténylegesen eltér: %d'
          % (m['elter_cim'], m['elter_tovabbi_fej'], m['elter_lapon']))
    print('  a `thayer_fa` szövege egyezik a próbáéval: %d / %d lapra jutó szakasz' % (m['lapra_egyezik'], m['lapra']))
    print('a beolvasztott szöveg bájtra a lapé: %d / %d' % (m['egyezik'], m['elter']))
    print('a többi szakasz változatlan: %d / %d' % (m['tobbi_valtozatlan'], m['tobbi']))
    print('csereszám: %d' % m['csere'])
    print('a próbanapló visszajátszása egyezik: %s' % ('igen' if m['visszajatszas_egyezik'] else 'NEM'))
    print('visszavonva: %d sor, %d szakasz; az eredeti áll vissza: %s'
          % (m['visszavont_sor'], m['visszavont_szakasz'], 'igen' if m['visszavonas_eredeti'] else 'NEM'))
    print('elavult sorok (nincs a mérésben): %d, ebből eltérne: %d (B78 nem illik: %d)'
          % (m['elavult'], m['elavult_elter'], m['elavult_b78_nem_illik']))
    print('a valódi tanúkapun ma bemenne: %d / %d; elutasítás: %s'
          % (m['kapu_atment'], m['csere'], ', '.join('%s=%d' % x for x in sorted(okok.items())) or '-'))
    print('\na mai %d csere megoszlása:' % m['csere'])
    for nev, db in sorted(sorok.items()):
        print('  %s: %d' % (nev, db))
    print('  összesen: %d' % sum(sorok.values()))
    print('csak az alaki szabályok, a valódi kapun, a mai adaton: %d csere, bement %d, elutasítva %d, %d szakasz (%s)'
          % (kapu['javasolt'], kapu['bement'], kapu['elutasitva'], kapu['szakasz'],
             ', '.join('%s %d' % (x, kapu['szabaly:' + x]) for x in REGI_SZABALYOK)))
    print('  visszajátszás egyezik: %s; mind visszavonva az eredeti: %s; utána nem illeszkedő B78-sor: %d; '
          'megváltozó olvasói glossza: %d'
          % ('igen' if kapu['visszajatszas_egyezik'] else 'NEM', 'igen' if kapu['visszavonas_eredeti'] else 'NEM',
             kapu['b78_nem_illik_utana'], kapu['glossza_valtozna']))
    print('csak az et_torles szabály, ugyanígy: %d csere, bement %d, elutasítva %d, %d szakasz; utána nem illeszkedő '
          'B78-sor: %d; megváltozó olvasói glossza: %d'
          % (et['javasolt'], et['bement'], et['elutasitva'], et['szakasz'], et['b78_nem_illik_utana'],
             et['glossza_valtozna']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
