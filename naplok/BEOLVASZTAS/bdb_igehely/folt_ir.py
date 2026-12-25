"""folt_ir.py — a KI23.5 két foltja a közös beolvasztóra (F241; a közös fájlokat nem írja).

Az alap a `KI235_ALAP` gyökér: a mi águnk + a KI23.18 kódága (`claude/f241-ki23-18-bdb-kod`), sima merge-dzsel.

  python naplok/BEOLVASZTAS/bdb_igehely/folt_ir.py     (előtte: csere_ir.py)

  folt/mert_tanuk.patch           a `mert_tanuk.tsv` öt sora kitöltve (a számok: `csere_ir.meresek`) és öt `_HU` párja
  folt/beolvaszt_egyenkent.patch  a `beolvaszt.py` két szűk bővítése tesztekkel: (1) az 50 alatti vak mintát csak az
                                  `egyenkent_atnezett.tsv` zárt, kódban kötött SHA-1 lenyomatú listájának sora váltja ki;
                                  (2) a mért tanú `_HU` párja a BDB magyar cellájára, azonos méréssel, de csak elfogadott,
                                  élő angol párral (`magyar_par.py`; a gazda 2. döntése, 2026-12-24)"""
import difflib
import hashlib
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT, REPO, itt
sys.path.insert(0, ITT)
import csere_ir as C  # noqa: E402
import folt_par as P  # noqa: E402

B_UT, T_UT, M_UT = ('eszkozok/beolvaszto/beolvaszt.py', 'eszkozok/beolvaszto/teszt_beolvaszto.py',
                    'eszkozok/beolvaszto/mert_tanuk.tsv')
R_UT = 'eszkozok/beolvaszto/README.md'
LISTA_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'itelet')


def olvas(rel):
    with open(os.path.join(C.ALAP_GYOKER, rel), encoding='utf-8', newline='') as f:
        return f.read().replace('\r\n', '\n')


def diff(rel, regi, uj):
    ki = []
    for s in difflib.unified_diff(regi.split('\n')[:-1], uj.split('\n')[:-1], 'a/' + rel, 'b/' + rel, lineterm=''):
        ki.append(s)
    return 'diff --git a/%s b/%s\n' % (rel, rel) + '\n'.join(ki) + '\n'


def csere(s, regi, uj):
    assert s.count(regi) == 1, (s.count(regi), regi[:100])
    return s.replace(regi, uj)


def szsh_sorok():
    """A `SEFARIA_BDB_SZOREND` tanúra hivatkozó SZSH-helyek száma a kész csere-listában."""
    return len({(d['kulcs'].split('|')[0], d['kulcs'].split('|')[1], d['regi'], d['uj']) for d in itt('csere/ki23_5.tsv')
                if d['indok'].startswith('SZSH ') and 'SEFARIA_BDB_SZOREND@' in d['tanuk']})


def mert_tanuk():
    M = C.meresek()
    sorok = olvas(M_UT).split('\n')
    fej = next(s for s in sorok if s and not s.startswith('#')).split('\t')
    ki, hu = [], []
    for s in sorok:
        d = dict(zip(fej, s.split('\t')))
        if d.get('nev') not in M:
            ki.append(s)
            continue
        m = M[d['nev']]
        d.update(ut=C.LISTA + '/' + m['ut'], kulcs_oszlop='kulcs', idezet_oszlopok=m['idezet'], szkript=C.LISTA + '/' + m['szkript'],
                 meres_naplo=C.LISTA + '/MERES.md', helyes=str(m['teljes'][0]), osszes=str(m['teljes'][1]),
                 fajta_helyes=str(m['fajta'][0]), fajta_osszes=str(m['fajta'][1]), vak_helyes=str(m['vak'][0]),
                 vak_osszes=str(m['vak'][1]))
        d['megjegyzes'] = d['megjegyzes'].split('; a mérést')[0] + '; mérés: KI23.5, MERES.md'
        if d['nev'] in C.meres_megjegyzes():
            d['megjegyzes'] += '. ' + C.meres_megjegyzes(szsh_sorok())[d['nev']]
        ki.append('\t'.join(d[o] for o in fej))
        hu.append('\t'.join(dict(d, nev=d['nev'] + '_HU', tabla='adat/forditasok.tsv', mezo='forditas_hu',
                                 megjegyzes='a(z) %s magyar párja: ugyanaz a mérés, a magyar cella az angol hely párja' % d['nev'])[o]
                            for o in fej))
    assert len(hu) == len(M)
    while ki and ki[-1] == '':
        ki.pop()
    return '\n'.join(ki + hu) + '\n'


def lenyomat():
    L = itt('egyenkent_atnezett.tsv')
    sorok = sorted('\t'.join(d[o] for o in LISTA_OSZLOPOK) for d in L)
    assert len(set(sorok)) == len(sorok)
    return len(sorok), hashlib.sha1('\n'.join(sorok).encode('utf-8')).hexdigest()


def beolvaszt():
    n, sha = lenyomat()
    s = olvas(B_UT)
    s = csere(s, "NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'\n", '''# Az 50 alatti vak mintát a szerkesztő két helyen egyenkénti átnézéssel váltotta ki (F241-D86: 44 igehely, F241-D96: 13
# igehely; F241-D95: 14 betűcsere). Zárt lista: a darabszáma és a sorok lenyomata kötött, eltérő lista megállítja a futást.
# Csak a minta MÉRETÉT váltja ki (a 98%% és a többi feltétel marad), csak a felsorolt mért tanúknál, csak az `igazolt`
# ítéletű, betűre azonos (tábla, kulcs, mező, régi, új) sorra.
EGYENKENT_UT = 'naplok/BEOLVASZTAS/bdb_igehely/egyenkent_atnezett.tsv'
EGYENKENT_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'itelet', 'dontes')
EGYENKENT_DB, EGYENKENT_SHA1 = %d, '%s'
EGYENKENT_TANUK = tuple(n + u for n in ('BDB_VERS_IGEHELY', 'BDB_VERS_BETU', 'SEFARIA_BDB_BETU') for u in ('', '_HU'))
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
''' % (n, sha))
    # a `_HU` pár: a BDB magyar cellája, ugyanazzal a méréssel
    s = csere(s, """        if r['magaban'] == 'igen' and not r['tabla'].startswith(MERT_MAGABAN_TABLA) and not lsj:
""", """        hu = (r['tabla'], r['mezo']) == (FORDITASOK, 'forditas_hu') and r['nev'].endswith('_HU')
        if r['magaban'] == 'igen' and not r['tabla'].startswith(MERT_MAGABAN_TABLA) and not lsj and not hu:
""")
    s = csere(s, """        r.update(fajta='gepi', tipus='-' if r['ut'] == '-' else 'tsv', kozos_csalad='-', mert=True)
        ki[r['nev']] = r
    return ki
""", """        r.update(fajta='gepi', tipus='-' if r['ut'] == '-' else 'tsv', kozos_csalad='-', mert=True)
        ki[r['nev']] = r
    for nev, r in ki.items():       # magában elég magyar sor csak a BDB-szakasztábla azonos mérésű sorának párja lehet
        if r['tabla'] == FORDITASOK and not nev.endswith('_HU'):
            raise Hiba('%s (%s): a magyar cella mért tanúja csak `_HU` nevű magyar pár lehet' % (os.path.basename(MERT_UT), nev))
        if (r['tabla'], r['magaban']) != (FORDITASOK, 'igen'):
            continue
        alap = ki.get(nev[:-len('_HU')])
        eltero = [o for o in MERT_OSZLOPOK if o not in ('nev', 'tabla', 'mezo', 'megjegyzes') and alap and alap[o] != r[o]]
        if not alap or (alap['tabla'], alap['mezo']) != ('adat/bdb_szakaszok.tsv', 'szoveg') or eltero:
            raise Hiba('%s (%s): a magyar mért sor a BDB-szakasztábla azonos nevű (`_HU` nélküli), azonos mérésű sorának párja '
                       'lehet; eltér: %s' % (os.path.basename(MERT_UT), nev, ', '.join(eltero) or 'nincs alapsor'))
    return ki
""")
    s = csere(s, """        self._regi = self._parok = self._lsj = self._lsj_vak = None
""", """        self._regi = self._parok = self._lsj = self._lsj_vak = self._egyenkent = None
""")
    s = csere(s, """    def mert_baj(self, t, hely, arany, sor):
""", """    def egyenkent(self, t, sor):
        \"\"\"Igaz, ha a sor az egyenként átnézett zárt listán áll `igazolt` ítélettel, és a tanú ott kiválthatja a mintát.\"\"\"
        if t['nev'] not in EGYENKENT_TANUK:
            return False
        if self._egyenkent is None:
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *EGYENKENT_UT.split('/')))
            if bajtok is None:
                return False
            sorok = tsv_sorok(bajtok, EGYENKENT_OSZLOPOK, os.path.basename(EGYENKENT_UT))
            kanon = sorted('\\t'.join(r[o] for o in EGYENKENT_OSZLOPOK[:6]) for r in sorok)
            if (len(kanon), hashlib.sha1('\\n'.join(kanon).encode('utf-8')).hexdigest()) != (EGYENKENT_DB, EGYENKENT_SHA1):
                raise Hiba('az egyenként átnézett sorok listája eltér a jóváhagyottól: %s' % EGYENKENT_UT)
            self._egyenkent = {tuple(r[o] for o in EGYENKENT_OSZLOPOK[:5]) for r in sorok if r['itelet'] == 'igazolt'}
        return tuple(sor.get(o) for o in EGYENKENT_OSZLOPOK[:5]) in self._egyenkent

    def mert_baj(self, t, hely, arany, sor):
""")
    s = csere(s, """        if t['magaban'] == 'igen' and set(hely.split('|')) != set(sor['kulcs'].split('|')):
""", """        if t['tabla'] == FORDITASOK and kulcs_bont(sor['kulcs']).get('szotar') != 'BDB':
            return 'mert_hatokor: %s csak a BDB magyar celláján tanú' % nev
        if t['magaban'] == 'igen' and set(hely.split('|')) != set(sor['kulcs'].split('|')):
""")
    s = csere(s, """        if itelet != 'jo' and (int(t['vak_osszes']) < MERT_VAK_MIN or alacsony(vak)):
""", """        kicsi = int(t['vak_osszes']) < MERT_VAK_MIN and not self.egyenkent(t, sor)
        if itelet != 'jo' and (kicsi or alacsony(vak)):
""")
    return P.kapu(s)


UJ_TESZTEK = '''def test_y3d_egyenkent_atnezett():
    """Az 50 alatti vak mintát csak a zárt, lenyomatolt lista `igazolt` sora váltja ki, csak a felsorolt tanúknál."""
    nev = 'BDB_VERS_IGEHELY'
    alap = dict(MAGABAN, nev=nev, csalad='heber_szoveg', kuszob='-', vak_helyes='42', vak_osszes='42')
    sor = (BSZ_, BSZ_K, 'szoveg', 'father', 'FATHER', 'igazolt')
    eredeti = B.EGYENKENT_DB, B.EGYENKENT_SHA1
    with ideiglenes_repo() as g:
        def mert(sor_):
            _mert_repo(g, sor_, naplo='mérés: 990/1000; 595/600; 42/42; 40/42')
        mert(alap)
        tanu = '%s@99.1::%s::igazol::section' % (nev, BSZ_K)

        def lista(sorok, kot=True):
            _ir(g, B.EGYENKENT_UT, [_sor(*B.EGYENKENT_OSZLOPOK)] + [_sor(*(s + ('D',))) for s in sorok])
            if kot:
                kanon = sorted(_sor(*s) for s in sorok)
                B.EGYENKENT_DB = len(kanon)
                B.EGYENKENT_SHA1 = hashlib.sha1(chr(10).join(kanon).encode('utf-8')).hexdigest()
        try:
            assert _okkod(g, tanu) == 'mert_vak'                            # lista nélkül
            lista([sor])
            assert _itelet(g, tanu) == (True, 'rendben'), _itelet(g, tanu)
            for t in (dict(uj='FATHERS'), dict(regi='fathe'), dict(mezo='jel')):     # listán kívüli sor
                assert _okkod(g, tanu, **t) in ('mert_vak', 'mert_hatokor'), t
            assert _okkod(g, tanu, uj='FATHERS') == 'mert_vak'
            lista([sor, (BSZ_, BSZ_K, 'szoveg', 'father', 'FATHERS', 'igazolt')], kot=False)     # módosított lista
            _hiba_varhato(lambda: _itelet(g, tanu), 'eltér a jóváhagyottól')
            lista([sor[:5] + ('nyitva',)])
            assert _okkod(g, tanu) == 'mert_vak'                            # „nyitva” ítéletű sor
            lista([sor])
            mert(dict(alap, nev='M1', csalad='m1'))                # a lista más tanút nem ment fel
            assert _okkod(g, tanu.replace(nev, 'M1')) == 'mert_vak'
            mert(dict(alap, vak_helyes='40'))                      # a 98%-ot nem váltja ki
            assert _okkod(g, tanu) == 'mert_vak'
        finally:
            B.EGYENKENT_DB, B.EGYENKENT_SHA1 = eredeti


def test_y3e_magyar_mert_par():
    """A `_HU` sor a BDB magyar cellájára: csak azonos mérésű alapsor párjaként, csak BDB-kulcson."""
    alap = dict(MAGABAN, nev='M1')
    par = dict(MAGABAN, nev='M1_HU', tabla=F_, mezo='forditas_hu')
    with ideiglenes_repo() as g:
        def itelet(k):
            _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak'), _sor(k, 'section')])
            r = cs('a', 'b', k=k, tanuk='M1_HU@99.1::%s::igazol::section' % k)
            return B.tanu_itelet(r, B.Jegyzek.betolt(g), g)
        _mert_repo(g, alap, par)
        assert itelet(kulcs('H0001', 'sz1', 'BDB')) == (True, 'rendben'), itelet(kulcs('H0001', 'sz1', 'BDB'))
        assert B.okkod(itelet(kulcs('G0001', 'sz1'))[1]) == 'mert_hatokor'      # Thayer-cella
        for sorok in ([par], [alap, dict(par, fajta_helyes='594')]):
            _mert_repo(g, *sorok)
            _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'magyar mért sor')
        _mert_repo(g, alap, dict(par, nev='M1_EN'))
        _hiba_varhato(lambda: B.Jegyzek.betolt(g), 'magában elég mért tanú csak a BDB')


def test_y4_valodi_mert_jegyzek():'''


def readme():
    return P.readme(olvas(R_UT))


def teszt():
    s = olvas(T_UT)
    s = csere(s, 'def test_y4_valodi_mert_jegyzek():', P.TESZTEK + '\n\n' + UJ_TESZTEK)
    # a `test_y4` szövegét egy másik lista foltja már átírhatta: ami nem a régi alak, az változatlan marad (a teszt nem
    # lazul; ha a `_HU` sorokat nem engedi, a tesztfutás bukik), és ez név szerint kiírva
    for regi, uj in (('''    """Az öt valódi sor: mérés nélkül elutasít, magában elég csak a BDB szakasztábláján; Thayer-sor nincs."""''',
                      '''    """A valódi sorok: magában elég csak a BDB szakasztábláján és annak `_HU` párján; Thayer-sor nincs."""'''),
                     ('''        assert t['magaban'] == 'nem' or (t['tabla'], t['mezo']) == (BSZ_, 'szoveg'), nev''',
                      '''        assert t['magaban'] == 'nem' or (t['tabla'], t['mezo']) == (BSZ_, 'szoveg') \\
            or nev.endswith('_HU') and (t['tabla'], t['mezo']) == (F_, 'forditas_hu'), nev''')):
        if s.count(regi) == 1:
            s = s.replace(regi, uj)
        else:
            print('  FIGYELEM: a `test_y4` sora már nem a régi alak, változatlan marad: %s' % regi.strip()[:60])
    return s


def futtat():
    os.makedirs(os.path.join(ITT, 'folt'), exist_ok=True)
    for nev, L in (('mert_tanuk.patch', [(M_UT, mert_tanuk())]),
                   ('beolvaszt_egyenkent.patch', [(B_UT, beolvaszt()), (T_UT, teszt()), (R_UT, readme())])):
        with open(os.path.join(ITT, 'folt', nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write(''.join(diff(rel, olvas(rel), uj) for rel, uj in L))
        print('  -> folt/%s' % nev)
    print('  egyenként átnézett lista: %d sor, sha1 %s' % lenyomat())


if __name__ == '__main__':
    print('foltok')
    futtat()
