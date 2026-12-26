"""teszt_kieses_proba.py — a „[…]” cserék régi-próba mérésének tesztje (kieses_proba_meres.py; F241 KI23.7).

  python teszt_kieses_proba.py [--gyoker <a lista állapota>]
A commitolt csere/kieses_jel.tsv, kieses_egytanu.tsv és kieses_proba_meres.tsv összevetése, és bukó próbák eldobható
állapoton, saját próba-archívummal. `--gyoker` és PARDES_TANU_BDB mellett a mérés újrafuttatva is megadja ugyanazt."""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path[:0] = [ITT, os.path.join(REPO, 'eszkozok', 'beolvaszto')]
import beolvaszt as B  # noqa: E402
import kieses_proba_meres as PM  # noqa: E402

CS = os.path.join(ITT, 'csere')


def teszt_lista_es_meres():
    elo, lista = PM.lista_beolvas(os.path.join(CS, 'kieses_jel.tsv'))
    m = re.search(r'alap-commit: ([0-9a-f]{40}); lánc: ki23_7k$', elo[0])
    assert m and elo[1].startswith('# proveniencia: scope='), elo
    with open(os.path.join(CS, 'kieses_jel.tsv'), 'rb') as f:
        olvasott = B.tsv_sorok(f.read(), B.CSERE_OSZLOPOK, 'kieses_jel.tsv', zaro=B.CSERE_ZARO)
    assert len(olvasott) == len(lista) > 0
    _e, mert = PM.lista_beolvas(os.path.join(CS, 'kieses_proba_meres.tsv'))
    assert tuple(mert[0]) == PM.FEJ
    kulcsok = [x['sorkulcs'] for x in mert]
    assert len(set(kulcsok)) == len(kulcsok), 'ismétlődő sorkulcs'
    d = dict(zip(kulcsok, mert))
    for r in lista:
        x = re.fullmatch(r'hibas::[^:]+::nem_keresheto: merve: %s#([0-9a-f]{16})' % re.escape(PM.UT), r['regi_proba'])
        assert x and x[1] == PM.sorkulcs(r), r['regi_proba']
        s = d[x[1]]
        assert all(s[o] == r[o] for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj')), s
        assert s['eredmeny'] == 'hibas' and len(s['mit_mert'].split()) >= 3, s
        assert re.match(r'scope=.*forras=.*ts=', s['proveniencia']), s
        assert 'cella_sha1=' + r['cella_hash'] in s['proveniencia'], s
    listas = {PM.sorkulcs(r) for r in lista}
    assert all(x['eredmeny'] in ('jo', 'nem_merheto') for x in mert if x['sorkulcs'] not in listas)
    _e, egy = PM.lista_beolvas(os.path.join(CS, 'kieses_egytanu.tsv'))
    assert [(r['tabla'], r['kulcs'], r['elofordulas'], r['cella_hash'], r['tanuk'].split('::')[1]) for r in lista] == \
        [tuple(x.values()) for x in egy], 'a kapu zárt listája eltér a cserelistától'
    print('lista: %d sor, mérési tábla: %d sor' % (len(lista), len(mert)))


def teszt_ujrafuttatas(gyoker):
    elo, lista = PM.lista_beolvas(os.path.join(CS, 'kieses_jel.tsv'))
    ts = re.search(r'\bts=(\d{4}-\d\d-\d\d)', '\n'.join(elo))[1]
    with tempfile.TemporaryDirectory() as g:
        a, b = os.path.join(g, 'a'), os.path.join(g, 'b')
        for ut in (a, b):
            PM.ir(ut, PM.mer_lista(lista, gyoker, ts))
        with open(a, 'rb') as f, open(b, 'rb') as h, open(os.path.join(CS, 'kieses_proba_meres.tsv'), 'rb') as c:
            egy, ketto, kesz = f.read(), h.read(), c.read().split(b'\n')
        assert egy == ketto, 'kétszer futtatva eltér'
        assert set(egy.split(b'\n')) <= set(kesz), 'a commitolt mérési tábla sorai nem ezek'
    print('újrafuttatva bájtra azonos: %d sor' % len(lista))


def teszt_buko_probak():
    arab, szir = '\u0635\u064e\u063a\u064e\u0627', '\u072b\u0712\u0710'
    with tempfile.TemporaryDirectory() as g:
        os.mkdir(os.path.join(g, 'sef'))
        def_ = 'alpha beta %s , gamma delta; egy ketto %s három negy' % (szir, arab)
        with open(os.path.join(g, 'sef', 'a.json'), 'w', encoding='utf-8') as f:
            json.dump([{'parent_lexicon': 'BDB Augmented Strong', 'strong_number': '1'},
                       {'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'content': {'senses': [
                           {'definition': def_}]}}], f, ensure_ascii=False)
        os.environ['PARDES_TANU_BDB'] = os.path.join(g, 'sef')
        PM._index.cache_clear()
        PM.sefaria.cache_clear()

        def sor(cella, regi, uj, kulcs='strong=H0001|sorszam=1', hash_=None):
            return {'tabla': PM.EN, 'kulcs': kulcs, 'mezo': 'szoveg', 'elofordulas': '1/1', 'regi': regi, 'uj': uj,
                    'cella_hash': hash_ or hashlib.sha1(cella.encode('utf-8')).hexdigest()}

        def mer(cella, regi, uj, **kw):
            r = sor(cella, regi, uj, **kw)
            m = PM.mer_sor(r, cella, {(PM.EN, r['kulcs']): cella}, {PM.EN: 'x'}, '2026-12-24')
            return m['eredmeny'], m['mit_mert']

        e, mit = mer('alpha beta , gamma delta', ' , ', ' […], ')
        assert e == 'hibas' and szir in mit, mit
        e, mit = mer('alpha beta %s , gamma delta' % szir, ' %s , ' % szir, ' %s […], ' % szir)     # a szó megvan
        assert e == 'jo', mit
        e, mit = mer('alpha beta […], gamma delta', ' […], ', ' […] […], ')                         # a jel már fedi
        assert e == 'jo', mit
        e, mit = mer('omega szigma , kappa', ' , ', ' […], ')                                       # rossz idézethely
        assert e == 'nem_merheto' and 'nem azonosítható' in mit, mit
        e, mit = mer('alpha beta , gamma delta', ' , ', ' […], ', hash_='0' * 40)
        assert e == 'nem_merheto' and 'elavult' in mit, mit
        e, mit = mer('alpha beta , gamma delta', ' , ', ' […] […], ')                               # több jel, mint szó
        assert e == 'nem_merheto', mit
    print('bukó próbák: rendben')


def teszt_nev_szerinti_par():
    """A NEV_SZERINTI_PAR egyetlen sora: a mérés valódi, és csak a megnevezett kulcsra hat."""
    szir = '\u072b\u0712\u0710'
    assert len(PM.NEV_SZERINTI_PAR) == 1
    ((tabla, hk), (ek, _d)), = PM.NEV_SZERINTI_PAR.items()
    with tempfile.TemporaryDirectory() as g:
        with open(os.path.join(g, 'a.json'), 'w', encoding='utf-8') as f:
            json.dump([{'parent_lexicon': 'BDB Augmented Strong', 'strong_number': '6808'},
                       {'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'content': {'senses': [
                           {'definition': 'alpha beta %s , gamma delta' % szir}]}}], f, ensure_ascii=False)
        os.environ['PARDES_TANU_BDB'] = g
        PM._index.cache_clear()
        PM.sefaria.cache_clear()

        def mer(magyar='egy ketto , harom negy', angol='alpha beta , gamma delta', regi=' , ', elof='1/1', kulcs=hk):
            r = {'tabla': tabla, 'kulcs': kulcs, 'mezo': 'forditas_hu', 'elofordulas': elof, 'regi': regi,
                 'uj': regi.replace(regi.strip(), ' […]' + regi.strip()),
                 'cella_hash': hashlib.sha1(magyar.encode('utf-8')).hexdigest()}
            m = PM.mer_sor(r, magyar, {(tabla, kulcs): magyar, (PM.EN, ek): angol}, {tabla: 'x'}, '2026-12-25')
            return m['eredmeny'], m['mit_mert']

        e, mit = mer()
        assert e == 'hibas' and 'név szerinti döntés' in mit and 'a gépi mérés:' in mit, mit
        for nev, kw, ok in (
                ('megváltozott regi', {'magyar': 'egy ketto ; harom negy', 'regi': ' ; '}, 'az angolban 0-szer'),
                ('megváltozott angol cella', {'angol': 'alpha beta ; gamma delta'}, 'az angolban 0-szer'),
                ('két magyar előfordulás', {'magyar': 'egy ketto , harom negy , ot', 'elof': '1/2'},
                 'a magyar cellában 2-szer'),
                ('két angol előfordulás', {'angol': 'alpha beta , gamma delta , x'}, 'az angolban 2-szer'),
                ('idegen szó a magyar helyen', {'magyar': 'egy ketto %s , harom negy' % szir}, 'idegen írású szó'),
                ('az angol hely nem hibas', {'angol': 'alpha beta %s , gamma delta' % szir}, 'nem `hibas`')):
            e, mit = mer(**kw)
            assert e == 'nem_merheto' and ok in mit, (nev, e, mit)
        e, mit = mer(kulcs=hk.replace('sz2', 'sz3'))
        assert e == 'nem_merheto' and 'név szerinti' not in mit, mit
    print('név szerinti pár: rendben')


def fo():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gyoker')
    a = p.parse_args()
    archivum = os.environ.get('PARDES_TANU_BDB')
    teszt_lista_es_meres()
    if a.gyoker and archivum:
        teszt_ujrafuttatas(a.gyoker)
    else:
        print('KIHAGYVA: újrafuttatás (--gyoker és PARDES_TANU_BDB kell)')
    teszt_buko_probak()
    teszt_nev_szerinti_par()


if __name__ == '__main__':
    fo()