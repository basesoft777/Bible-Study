#!/usr/bin/env python
"""A `valtozaslista.py` tesztjei: kis mesterséges esetek és az `--ellenoriz` a valódi adaton.

  python naplok/BEOLVASZTAS/thayer/teszt_valtozaslista.py [--gyors]     (`--gyors`: a valódi adat nélkül)
"""
import collections
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import valtozaslista as V  # noqa: E402

B, TP = V.B, V.TP


def ures_epito(strong_van=lambda *a: False):
    e = V.Epito.__new__(V.Epito)
    e.sj, e.tn = TP._lapgen(V.GYOKER)
    e.sorszam, e.hamis_lista, e.figy = 0, [], collections.Counter()
    e.filemon_merleg = collections.defaultdict(collections.Counter)
    e.vers_tanu = lambda vers, strong: ['TAGNT::%s::igazol::szo' % vers]
    e.strong_van = strong_van
    return e


def cella(szoveg, strong='G0001', sz='sz1'):
    return dict(eredeti=szoveg, most=szoveg, ops=[], strong=strong, sz=sz)


def vj(vers, filemon, sorszam):
    return dict(vers=str(vers), sorszam=str(sorszam), proveniencia='filemon_atkulcs' if filemon else 'bcv')


def test_hivatkozas_lanc():
    h = V.hivatkozasok('vö. Fil 1:9, 14; 2:3, és Mk 4:1; 5:2')
    assert [(x['konyv'], x['f'], x['v']) for x in h] == [('Fil', 1, 9), ('Fil', 1, 14), ('Fil', 2, 3), ('Mk', 4, 1),
                                                        ('Mk', 5, 2)], h
    assert len({x['lanc'] for x in h[:3]}) == 1 and h[3]['lanc'] != h[0]['lanc']
    # a „, 24 Rec.” folytatás marad, a „, 1 Esdr 10” nem
    assert [x['v'] for x in V.hivatkozasok('ApCsel 22:5,24 Rec.')] == [5, 24]
    assert [x['v'] for x in V.hivatkozasok('ApCsel 22:5, 1 Esdr 10:2')] == [5, 2]


def test_filemon_lanc():
    e = ures_epito()
    c = cella('lásd Fil 1:9, 14; és Fil 1:5.')
    sorok = [vj(9, True, 1), vj(14, True, 2), vj(5, True, 3)]
    e._filemon_cella(c, V.F_TABLA, 'k', 'forditas_hu', 'hu', 'G0001', 'sz1', sorok, 'Filem')
    assert c['most'] == 'lásd Filem 1:9, 14; és Filem 1:5.', c['most']
    assert e.filemon_merleg['hu']['csere_hivatkozas'] == 3
    # vegyes lánc: a 9 Filippi, a 14 Filemon -> nyitott, a szöveg nem változik
    e = ures_epito()
    c = cella('lásd Fil 1:9, 14.')
    e._filemon_cella(c, V.F_TABLA, 'k', 'forditas_hu', 'hu', 'G0001', 'sz1', [vj(9, False, 1), vj(14, True, 2)], 'Filem')
    assert c['most'] == 'lásd Fil 1:9, 14.' and e.filemon_merleg['hu']['nyitott'] == 1, (c['most'], e.filemon_merleg)
    # két azonos vers: az egyik Filippi, a sorrend dönt
    e = ures_epito()
    c = cella('Fil 1:5; majd Fil 1:5.')
    e._filemon_cella(c, V.F_TABLA, 'k', 'forditas_hu', 'hu', 'G0001', 'sz1', [vj(5, False, 1), vj(5, True, 2)], 'Filem')
    assert c['most'] == 'Fil 1:5; majd Filem 1:5.', c['most']
    # már jó
    e = ures_epito()
    c = cella('Filem 1:5 helyen Fil 1:7')
    e._filemon_cella(c, V.F_TABLA, 'k', 'forditas_hu', 'hu', 'G0001', 'sz1', [vj(5, True, 1)], 'Filem')
    assert e.filemon_merleg['hu']['mar_jo'] == 1 and c['most'] == 'Filem 1:5 helyen Fil 1:7'


def test_hamis_nev_es_ayin():
    e = ures_epito()
    c = cella('(prof. Sophocles a szó esetét) és Sophocles Aj. 149.', 'G4521', 'sz6')
    e.normalizal(c, 'k', 'G4521', 'sz6')
    assert c['most'] == '(prof. Sophocles a szó esetét) és Szophoklész Aj. 149.', c['most']
    assert [o['osztaly'] for o in c['ops']] == ['ketseges_nev']
    assert len(e.hamis_lista) == 1 and e.hamis_lista[0]['fajta'] == 'ismert'
    e = ures_epito()
    szoveg = "átírása: 'ayin ע szigmává ς' és 'szó'."
    c = cella(szoveg, 'G1007', 'sz2')
    e.normalizal(c, 'k', 'G1007', 'sz2')
    assert c['most'] == "átírása: 'ayin ע szigmává ς' és „szó”.", c['most']
    assert e.figy['ayin jel'] == 2 and len(e.hamis_lista) == 1


def test_reszhalmaz_es_potlas():
    # a pótlás alakja és a függés: a második csere az elsőre épül, ezért az első nélkül kimarad
    e = ures_epito()
    c = cella('1Jo 3:10, ; vége')
    e.csere(c, V.F_TABLA, 'k', 'forditas_hu', 8, ', ;', ', Mk 4:25;', 'potlas', 'x')
    e.csere(c, V.F_TABLA, 'k', 'forditas_hu', 10, 'Mk', 'Márk', 'b78:egyeb', 'x')
    assert c['most'] == '1Jo 3:10, Márk 4:25; vége'
    uj, beirt, fugg = V.alkalmaz_reszhalmaz(c['eredeti'], c['ops'], lambda o: o['osztaly'] == 'potlas')
    assert uj == '1Jo 3:10, Mk 4:25; vége' and not fugg
    uj, beirt, fugg = V.alkalmaz_reszhalmaz(c['eredeti'], c['ops'], lambda o: o['osztaly'] != 'potlas')
    assert uj == c['eredeti'] and fugg == {c['ops'][1]['sorszam']}


def test_listan_kivuli():
    tablak = B.Tablak(V.GYOKER)
    f, elo, _ = TP._szakaszok(tablak)
    i = next(i for i in elo if f.cella(i, 'forditas_hu').count(' ') > 3)
    kulcs, szoveg = TP._kulcs(f, i), f.cella(i, 'forditas_hu')
    elso = szoveg.split(' ')[0]
    sor = dict(azon='t', tabla=V.F_TABLA, kulcs=kulcs, mezo='forditas_hu', regi=elso, uj=elso + 'X',
               elofordulas='1/%d' % len(B.elofordulasok(szoveg, elso)))
    jo = B.Tablak(V.GYOKER)
    jo.tabla(V.F_TABLA).ir(i, 'forditas_hu', elso + 'X' + szoveg[len(elso):])
    jo.tabla(V.SZ_TABLA)
    assert V.listan_kivul([sor], jo) == []
    j = next(j for j in elo if j != i)
    jo.tabla(V.F_TABLA).ir(j, 'forditas_hu', f.cella(j, 'forditas_hu') + ' rejtett')
    hibak = V.listan_kivul([sor], jo)
    assert any('listán kívül' in h for h in hibak), hibak


def test_valodi_lista():
    sorok = V.tsv_olvas(os.path.join(ITT, 'valtozaslista.tsv'))
    potlas = [r for r in sorok if r['osztaly'] == 'potlas' and r['nyelv'] == 'hu']
    assert len(potlas) == 60
    assert sum(1 for r in sorok if r['osztaly'] == 'jel' and r['nyelv'] == 'hu') == 89
    assert sum(1 for r in sorok if r['ok'] == V.VESSZO_OK) == 2
    for r in potlas:
        assert ', ' in r['uj'] and '[' not in r['uj'] and r['uj'].count(';') == 1, r
    hamis = {('G4521', 'sz6'), ('G3756', 'sz2'), ('G1007', 'sz2'), ('G1048', 'sz2')}
    for r in sorok:
        if r['osztaly'] == 'ketseges_nev':
            st = dict(x.split('=') for x in r['kulcs'].split('|'))
            assert (st['strong'], st['jelentes_szam']) not in hamis, r


def test_kezi_felulbiralat():
    e = ures_epito()
    c = cella('lásd Fil 1:9.')
    e._filemon_cella(c, V.F_TABLA, 'k', 'forditas_hu', 'hu', 'G0001', 'sz1', [vj(9, True, 1)], 'Filem')
    e.cellak = {('t', 'k', 'm'): c}
    e.hu = {}
    eredeti = V.tsv_olvas
    jo = dict(nyelv='hu', strong='G0001', szakasz='sz1', osztaly='filemon', regi='Fil 1:9', allapot='nyitott', ok='x')
    try:
        V.tsv_olvas = lambda ut: [jo]
        e.kezi_felulbiralat()
        assert (c['ops'][0]['allapot'], c['ops'][0]['ok']) == ('nyitott', 'x'), c['ops'][0]
        V.tsv_olvas = lambda ut: [dict(jo, regi='Fil 9:9')]
        try:
            e.kezi_felulbiralat()
        except ValueError:
            pass
        else:
            raise AssertionError('a nem illő sor nem hiba')
    finally:
        V.tsv_olvas = eredeti


def test_glossza_fajta():
    assert V.szavak('a „nap” szó') == V.szavak("a 'nap' szó") == 'a nap szó'
    assert V.glossza_fajta('a „nap”', "a 'nap'") == 'csak jel'
    assert V.glossza_fajta('az öröm fia', '') == 'új'
    assert V.glossza_fajta('', 'kamra') == 'eltűnt'
    assert V.glossza_fajta('kamra, különösen', 'kamra, különösen belső kamra') == 'rövidült'
    assert V.glossza_fajta('más', 'kamra') == 'más'


def test_potlas_es_glossza_allapot():
    sorok = V.tsv_olvas(os.path.join(ITT, 'valtozaslista.tsv'))
    for nyelv in ('hu', 'en'):
        p = [r for r in sorok if r['osztaly'] == 'potlas' and r['nyelv'] == nyelv]
        c = collections.Counter(r['allapot'] for r in p)
        assert len(p) == 60 and set(c) <= {'irhato', 'nyitott'}, (nyelv, c)
        # az igazolt sor csak a tanúkapun (vagy a magyar párján) bukhat el
        assert all('vak ítélet' not in r['ok'] for r in p), nyelv
        hat = [r for r in sorok if r['nyelv'] == nyelv and r['ok'].startswith('nem dönthető el: ')]
        assert len(hat) == 6, (nyelv, len(hat))
        assert all((r['osztaly'], r['allapot']) == ('jel', 'atemelt') and r['uj'].count(', […];') == 1
                   and r['ok'].endswith(V.JEL_OK) for r in hat), hat
    idez = [r for r in sorok if r['ok'] == V.GLOSSZA_OK]
    # a rövid jelentés kiválasztója a „…” és a '…' jelet egyformán kezeli: idézőjelcsere nem marad nyitva
    assert not idez, [r['azon'] for r in idez]
    assert {r['allapot'] for r in sorok if r['osztaly'] == 'alaki:idezojel'} == {'irhato'}
    assert not any(r['ok'] == 'glosszaváltozás' for r in sorok)
    ossz = {r['meroszam']: r for r in V.tsv_olvas(os.path.join(ITT, 'osszesito.tsv'))}
    for st in V.HAMIS_VERSSZAM_NYITOTT:
        sor = [r for k, r in ossz.items() if k.startswith('versszám %s:' % st)]
        assert len(sor) == 1 and sor[0]['mert'] == 'nyitott' and sor[0]['ok'], (st, sor)
    for nev in ('I', 'II'):
        assert 'glossza szóváltozás a mai laptól (%s)' % nev in ossz
    irhato = {(r['tabla'], r['kulcs'], r['regi']) for r in V.tsv_olvas(os.path.join(ITT, 'irhato_csereterv.tsv'))}
    for r in sorok:
        if r['ok'] == V.GLOSSZA_OK or r['osztaly'] == 'potlas' and r['allapot'] != 'irhato':
            assert (r['tabla'], r['kulcs'], r['regi']) not in irhato, r
    # a „[…]” sorok átemeltként állnak a tervben
    assert all(r['tanuk'].startswith('ATEMELT::kiesesjel') for r in V.tsv_olvas(os.path.join(ITT, 'irhato_csereterv.tsv'))
               if r['ok'] in ('jel', 'ures_zarojel'))
    sof = [h for h in V.tsv_olvas(os.path.join(ITT, 'normalizalo_hamis.tsv')) if 'Pl. Sph' in h['fajta']]
    assert len(sof) == 4 and all('A szofista' in h['helyes'] for h in sof), sof


def _lista(nev='valtozaslista.tsv'):
    return V.tsv_olvas(os.path.join(ITT, nev))


def test_atemelt_darabszamok():
    sorok = _lista()
    c = collections.Counter((r['tanuk'].split(' ;; ')[0], r['nyelv']) for r in sorok if r['allapot'] == 'atemelt')
    vart = {('szorend', 'hu'): 309, ('arva_jel', 'hu'): 342, ('zarojel', 'hu'): 101, ('heber_betu', 'hu'): 15,
            ('egyeb', 'hu'): 47, ('ketseges_nev', 'hu'): 42, ('beszuras', 'en'): 15, ('kiesesjel', 'hu'): 101,
            ('kiesesjel', 'en'): 99, ('sofista', 'hu'): 4}
    assert c == {('ATEMELT::' + k, n): v for (k, n), v in vart.items()}, c
    for r in sorok:
        if r['allapot'] == 'atemelt':
            assert r['ok'] == V.MARADJANAK_OK or r['ok'].endswith(V.JEL_OK) or r['ok'] in (V.SOFISTA_OK, V.SZOKOZ_OK, V.URES_OK, V.VESSZO_OK, V.KOZVETLEN_OK), r
    # az 1 + 5 kizárt sor (a G1188 és a G4750 helyett közvetlen csere áll)
    ny = _lista('nyitott_nev_szerint.tsv')
    vak = [r for r in ny if r['ok'].startswith('vak ítélet')]
    assert sorted(r['strong'] for r in vak if r['osztaly'] == 'b78:egyeb') == ['G1105'], vak
    assert len([r for r in vak if r['osztaly'] == 'heber_sorrend']) == 5 and len(vak) == 6, vak
    assert not [r for r in ny if r['ok'].startswith('fugg')]
    g = [r for r in sorok if r['allapot'] == 'helyettesitett' and r['ok'] != V.KOZVETLEN_OK]
    assert [(r['osztaly'], r['regi']) for r in g] == [('ketseges_nev', 'Sophocles')] and 'strong=G1365|' in g[0]['kulcs']
    # a két közvetlen csere a lista végén, a köztes és a ráépülő sor helyettesítve, az angol szórend név szerint nyitva
    assert sorted((r['osztaly'], r['allapot']) for r in sorok if r['ok'] == V.KOZVETLEN_OK) == sorted(
        [('b78:egyeb', 'helyettesitett'), ('heber_sorrend', 'helyettesitett'), ('b78:egyeb', 'atemelt')] * 2)
    assert [(r['kulcs'].split('strong=')[1].split('|')[0], r['regi'], r['uj']) for r in sorok[-2:]] == [
        (x[0], x[2], x[3]) for x in sorted(V.KOZVETLEN_CSERE)]
    assert sorted((r['strong'], r['nyelv']) for r in ny if r['osztaly'] == 'angol_szorend') == [('G1188', 'en'), ('G4750', 'en')]
    assert len([r for r in ny if r['osztaly'] == 'jel' and r['nyelv'] == 'en' and not r['regi']]) == 3
    lexikon = [r for r in ny if r['osztaly'] == 'lexikon_hiany']
    assert len(lexikon) == 19 and len({(r['strong'], r['szakasz']) for r in lexikon}) == 14
    assert sorted((r['strong'], r['szakasz'], r['ok'].split(':')[0]) for r in lexikon if r['ok'].startswith(('FÉLREVEZETŐ', 'CSONKA'))) == [
        ('G0846', 'sz23', 'FÉLREVEZETŐ'), ('G3536', 'sz2', 'FÉLREVEZETŐ'), ('G3563', 'sz4', 'FÉLREVEZETŐ'), ('G4404', 'sz2', 'CSONKA')]
    assert [(r['strong'], r['szakasz'], r['regi'], r['nyelv']) for r in ny if r['osztaly'] == 'angol_eliras'] == [
        ('G2671', 'sz2', 'Verfiuchung', 'en')]
    assert len(ny) - 22 == sum(r['allapot'] not in V.IRT + ('helyettesitett',) for r in sorok)
    terv = _lista('irhato_csereterv.tsv')
    assert len(terv) == sum(r['allapot'] in V.IRT and bool(r['regi']) for r in sorok)
    assert all(len(r['cella_hash']) == 40 for r in terv)


def test_sofista():
    sorok = _lista()
    s = [r for r in sorok if r['osztaly'] == 'sofista']
    vart = {(x[0], x[2], x[3]) for x in V.SOFISTA_CSERE}
    assert {(r['kulcs'].split('strong=')[1].split('|')[0], r['regi'], r['uj']) for r in s} == vart and len(s) == 4, s
    assert all(r['allapot'] == 'atemelt' and r['tanuk'].startswith('ATEMELT::sofista ;; LSJ::') for r in s), s
    # ötödik nincs: „A szofista” csak ez a négy csere hoz be; a számozás a sor végén, a korábbiak után
    assert sum(r['uj'].count('A szofista') - r['regi'].count('A szofista') > 0 for r in sorok) == 4
    assert [r['azon'] for r in sorok[-39:-35]] == [r['azon'] for r in s]
    assert [int(r['azon'][4:]) for r in s] == list(range(len(sorok) - 38, len(sorok) - 34))


def test_beszuras_szokoz():
    sorok = [r for r in _lista() if r['osztaly'] == 'beszuras']
    assert len(sorok) == 15
    koz = [r for r in sorok if r['uj'][len(r['regi']):].startswith(' ')]
    assert len(koz) == 15, [r['kulcs'] for r in sorok if r not in koz]      # a G5132 alakja eleve szóközzel kezdődik
    for r in sorok:
        a, b = r['uj'][len(r['regi']) - 1], r['uj'][len(r['regi']):][:1]
        assert not (a.isalnum() and b.isalnum()), r
        assert not V.re.search('[\u0370-\u03ff\u1f00-\u1fff][A-Za-z]', r['uj'].replace(r['regi'], '', 1)), r     # görög + latin tapadás
    h = [r for r in _lista('elavulo_hash.tsv') if 'szóköz nélküli' in r['hatas']]
    assert len(h) == 13 and all(r['uj_szakasz_sha1'] != r['mai_hash'] for r in h), len(h)


def test_jel_magyarazat():
    sorok = _lista('jel_magyarazat.tsv')
    assert len(sorok) == 70 and sum(int(r['jelek_szama']) for r in sorok) == 112, len(sorok)
    assert all(r['mondat'] == V.JEL_MONDAT and r['szakaszok'] for r in sorok)
    assert len({r['strong'] for r in sorok}) == len(sorok)


def test_javitokor():
    """A független kör hét eltérése (2026-12-24)."""
    sorok = _lista()
    terv = _lista('irhato_csereterv.tsv')

    def cellaban(strong, sz):
        return [r for r in sorok if 'strong=%s|' % strong in r['kulcs'] and ('jelentes_szam=%s|' % sz in r['kulcs'] or
                                                                            r['kulcs'].endswith('sorszam=' + sz[2:]))]
    g = [r for r in cellaban('G1944', 'sz2') if 'Bölcs' in r['regi']]
    assert [(r['uj'], r['allapot']) for r in g] == [('(Bölcs 3:12 (3:13); 14:8;', 'atemelt')], g
    # G2899, G2882: a magyar „, ;” a ma élő javítósorból átvéve; a kiesett elem mindkét nyelven az angol soron nyitott
    for strong, regi in (('G2899', ', ;'), ('G2882', '')):
        g = cellaban(strong, 'sz2')
        en = [r for r in g if r['osztaly'] == 'jel' and r['nyelv'] == 'en']
        assert [(r['regi'], r['allapot']) for r in en] == [(regi, 'nyitott')] and 'mindkét nyelvben hiányzik' in en[0]['ok'], g
        hu = [r for r in g if r['ok'] == V.VESSZO_OK]
        assert [(r['regi'], r['uj'], r['allapot'], r['nyelv']) for r in hu] == [(', ;', ';', 'atemelt', 'hu')], g
        assert not any(r['osztaly'] == 'jel' and r['nyelv'] == 'hu' for r in g), g
        assert strong not in {r['strong'] for r in _lista('jel_magyarazat.tsv')}
    latin = [r for r in sorok if r['ok'] == V.LATIN_OK]
    assert sorted((r['kulcs'].split('strong=')[1].split('|')[0], r['regi'], r['allapot']) for r in latin) == [
        ('G0445', 'Demosthenes', 'nyitott'), ('G2309', 'Diodorus', 'nyitott'), ('G2532', 'Lucian', 'nyitott'),
        ('G4893', 'Thucydides', 'nyitott')], latin
    assert not V._LATIN_MUCIM.search('Schol. ad ') and not V._LATIN_MUCIM.search('schol. ') and V._LATIN_MUCIM.search('Fritzsche, Quaest. ')
    szokoz = sorok[-35:-26]
    assert {(r['regi'], r['uj']) for r in szokoz} == {x[2:] for x in V.SZOKOZ_CSERE}, szokoz
    assert all(r['regi'].count(' ') + 1 == r['uj'].count(' ') and r['regi'].replace(' ', '') == r['uj'].replace(' ', '') for r in szokoz)
    probas = [r for r in terv if r['ok'] in ('filemon', 'versszam', 'potlas')]
    meres = collections.defaultdict(list)
    for m in _lista('regi_proba_meres.tsv'):
        meres[m['sorkulcs']].append(m)
        assert m['eredmeny'] in ('hibas', 'jo', 'nem_merheto') and m['mit_mert'] and m['proveniencia'].startswith('scope='), m
    assert len(probas) == 402
    for r in probas:
        x = r['regi_proba'].split('::')
        ut, sorkulcs = x[2].split('nem_keresheto: merve: ')[1].split('#')
        assert x[0] == 'hibas' and ut == V.MERES_UT and len(meres[sorkulcs]) == 1, r
        m = meres[sorkulcs][0]
        assert m['eredmeny'] == 'hibas' and all(m[o] == r[o] for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj')), (m, r)
    assert not [r for r in terv if 'nem_keresheto' in r['regi_proba'] and 'merve: ' not in r['regi_proba']]
    sz = [r['tanuk'].split('::igazol::')[1] for r in terv if r['ok'] == 'heber_sorrend' and 'TAHOT::' in r['tanuk']]
    assert len(sz) >= 188 and all(x.count(' ') >= 2 for x in sz), (len(sz), [x for x in sz if x.count(' ') < 2])
    zarojel = [r for r in terv if r['ok'] == 'b78:zarojel']
    assert len(zarojel) == 101 and all(r['tanuk'] == 'ATEMELT::zarojel' for r in zarojel)
    betu = {r['kulcs'].split('strong=')[1].split('|')[0]: r['tanuk'] for r in terv if r['ok'] == 'b78:heber_betu'}
    assert all('nem_dont' not in x and '::igazol::' in x for x in betu.values()) and len(betu) == 18, betu
    assert '3Móz 7:13::igazol' in betu['G0133'] and '1Móz 24:11::igazol' in betu['G3796'], betu


def test_ures_zarojel():
    sorok = _lista()[-26:-2]
    assert {r['osztaly'] for r in sorok} == {'ures_zarojel'} and collections.Counter(r['nyelv'] for r in sorok) == {'hu': 12, 'en': 12}
    for r in sorok:
        assert r['allapot'] == 'atemelt' and r['regi'].endswith(' ()') and r['uj'] == r['regi'][:-1] + '[…])' and '3:' not in r['uj'], r
    nyitott = _lista('ures_zarojel_nyitott.tsv')
    assert len(nyitott) == 346, len(nyitott)
    # a „kiesett egy igehely” mondat listája csak a `jel` osztályból készül
    assert not {r['strong'] for r in _lista('jel_magyarazat.tsv')} & {'G0129', 'G1941', 'G2250'}


def main(argv):
    hiba = 0
    nevek = [n for n in list(globals()) if n.startswith('test_')]
    for n in nevek:
        if n in ('test_valodi_lista', 'test_potlas_es_glossza_allapot', 'test_atemelt_darabszamok', 'test_sofista',
                 'test_beszuras_szokoz', 'test_jel_magyarazat', 'test_javitokor', 'test_ures_zarojel') and '--gyors' in argv:
            continue
        try:
            globals()[n]()
            print('OK   %s' % n)
        except AssertionError as x:
            hiba += 1
            print('BUKÁS %s: %r' % (n, x))
    if os.path.exists(os.path.join(ITT, 'naplo.tsv')):
        print('a lista már be van írva (naplo.tsv): az újraépítés bemenete, a beírás előtti tábla nincs meg; a beírt állapotot a '
              '`beolvaszt.py utomeres` méri. Az újraépítés próbája kimarad.')
    elif '--gyors' not in argv:
        for nev in ('valtozaslista.py', 'vak_minta.py', 'vak_teljes.py', 'vak_kiertekel.py'):
            r = subprocess.run([sys.executable, os.path.join(ITT, nev), '--ellenoriz'], capture_output=True,
                               text=True, encoding='utf-8')
            print(r.stdout.strip())
            print('%s --ellenoriz kilépési kód: %d' % (nev, r.returncode))
            hiba += r.returncode != 0
            if r.returncode:
                print(r.stderr)
    print('hibás teszt: %d' % hiba)
    return 1 if hiba else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
