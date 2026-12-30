"""A 2. javításadag segédeinek tesztje, táblák nélkül: python eszkozok/szotar_alap/masodik/teszt_masodik.py"""
import os
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
import kerdes as K  # noqa: E402
import meres as MR  # noqa: E402


def test_athelyezes():
    """az 1. adag utáni szövegre: az érintetlen hely eltolódik, a beírt 'kesz', a másképp átírt None"""
    cserek = [dict(azon='a', pozicio='4', regi='bbb', uj='BBBBB')]
    mai = 'aaa BBBBB ccc ddd'
    regi, eredet = AL.visszaallit(mai, cserek)
    hol = {o: i for i, o in enumerate(eredet) if o >= 0}
    assert regi == 'aaa bbb ccc ddd'
    at = lambda m: AL.athelyez(regi, mai, eredet, hol, m)
    assert at((8, 11, 'CCC')) == (10, 13, 'CCC') and mai[10:13] == 'ccc'
    assert at((4, 7, 'BBBBB')) == 'kesz'
    assert at((4, 7, 'xyz')) is None


def test_pontos_hely():
    c = 'x ׳ח הַמִּשְׁפָּטָ y'
    s, e = AL.pontos_hely(c, '׳ח הַמִּשְׁפָּט', 3)              # elcsúszott hely; a szélső mellékjel is a betűhöz tartozik
    assert c[s:e] == '׳ח הַמִּשְׁפָּטָ'
    assert AL.pontos_hely(c, 'nincs', 0) is None


def test_osszevonas():
    c = 'aa bb cc dd'
    cs, vesztes = AL.osszevon(c, {'L1': [(0, 2, 'AA')], 'L2': [(3, 5, 'BB')]})
    assert [x[3] for x in cs] == [['L1'], ['L2']] and not vesztes
    ket = 'טֵחֵק שֹׁחַד'
    cs, vesztes = AL.osszevon(ket, {'L1': [(0, len(ket), 'שֹׁחַד מֵחֵק')], 'L2': [(0, 1, 'מ')]})
    assert len(cs) == 1 and cs[0][2:] == ('שֹׁחַד מֵחֵק', ['L1', 'L2']) and not vesztes       # a kisebb benne áll
    cs, vesztes = AL.osszevon('aa bb', {'L1': [(0, 5, 'bb aa')], 'L2': [(0, 2, 'xx')]})
    assert cs[0][2] == 'bb xx'                                                        # a kisebb a nagyobban érvényesül
    cs, vesztes = AL.osszevon('aa bb', {'L1': [(0, 5, 'cc dd ee')], 'L2': [(0, 2, 'xx')]})
    assert cs[0][3] == ['L1'] and vesztes == {'L2': 'L1'}


def test_szurok():
    assert AL.szakaszhatar('', 'with force a', 11, 12, 'of a preposition', 'preposition close by')
    assert AL.szakaszhatar('', 'between 1 &', 10, 11, '& 2', '2 is not absolute')
    assert not AL.szakaszhatar('', 'x nounDan', 2, 9, 'noun Dan', 'noun Dan')          # szétválasztás, nem hozzáadás
    assert not AL.szakaszhatar('', 'with force a', 11, 12, 'of a preposition', 'close by')
    assert AL.atirasjel('bur¥mu', 'burûmu') and not AL.atirasjel('bur¥mu', 'burūmu')
    assert AL.atirasjel('la±âtu,', 'laʾâtu,') and not AL.atirasjel('Far±atâ', 'Farʿatâ')
    assert not AL.atirasjel('word — next', 'word, next')                              # valódi gondolatjel
    vers = ['וְאַחֲרִיתְךָ יִשְׂגֶּה מְאֹד']
    assert AL.forditott('מְאֹר יִשְׂגֶּה', 'מְאֹד יִשְׂגֶּה', vers)
    assert not AL.forditott('מְאֹר יִשְׂגֶּה', 'יִשְׂגֶּה מְאֹד', vers)
    assert not AL.forditott('מְאֹד יִשְׂגֶּה', 'מְאֹד, יִשְׂגֶּה', vers)                    # felsorolás


def test_megjegyzes():
    assert AL.megjegyzes('׳עֲלֵיכֶם', 'עֲלֵיכֶם (a ׳ jel a י után: י׳)')
    assert not AL.megjegyzes('anose);', 'a nose);') and not AL.megjegyzes('Farʿatâ', 'Farʿatá')


def test_indok():
    assert K.tiszta('a | b :: c ;; d\t e') == 'a b c d e'
    baj = AL.B.kezi_itelet_baj('kezi: claude-opus-5-6 | 2026-12-30 | %s' % K.tiszta('A szótár nem ezt a szót idézi.'))
    assert baj is None, baj



def _versek(helyek, kezi='-', uj='דָּבָר'):
    v = {'1Móz 1:%d' % i: 'מֶלֶךְ' for i in range(1, 7)}
    v['1Móz 1:6'] = 'דָּבָר טוֹב'
    A = types.SimpleNamespace(mt={}, letezik=set(v), tahot=types.SimpleNamespace(vers=v.get, v={}), versszo={})
    A.vers_szavak = lambda h: AL.Alap.vers_szavak(A, h)
    c = 'רבר ' + '; '.join('Gen 1:%d' % i for i in range(1, 7))
    return [h for h, _x in K.versek(A, dict(regi='רבר', kezi=kezi, helyek=helyek), c, 0, 3, uj)]


def test_versek():
    """három vers, a legközelebbiek; a régi és az új alak verse mindig köztük van"""
    assert _versek('', uj='שָׁלוֹם') == ['1Móz 1:1', '1Móz 1:2', '1Móz 1:3']
    assert _versek('') == ['1Móz 1:1', '1Móz 1:2', '1Móz 1:6']
    assert _versek('', kezi='1Móz 1:5') == ['1Móz 1:1', '1Móz 1:5', '1Móz 1:6']
    assert K.kozepre('aa bb cc dd ee', 8) in ('bb cc', 'cc', 'bb cc dd') and K.kozepre('aa', 8) == 'aa'


def test_osszesit():
    """az összesített napló a beolvasztó mért tanúján átmegy; a bukó és a kis minta nem"""
    with tempfile.TemporaryDirectory() as d:
        kulcs, ell = [], {1: [], 2: []}
        for f, n, rossz in (('kotojel', 54, 2), ('szorend', 54, 4), ('kodtoredek', 30, 0)):
            for i in range(n):
                t, lap = '%s%d' % (f, i), i % 2 + 1
                kulcs.append(dict.fromkeys(MR.KULCS, 'x') | dict(tid=t, lap=lap, fajta=f, uj_betu='B'))
                ell[lap].append(dict(tid=t, itelet=['egyik_sem', 'A'][i % 2] if i < rossz else 'B', jobb='B' if i < rossz and not i % 2 else '-', indok='x'))
        MR.I.tsv(d + '/meres_kulcs.tsv', MR.KULCS, kulcs, '')
        for lap, S in ell.items():
            MR.I.tsv(d + '/meres_ellenor_%d.tsv' % lap, MR.ELLENOR, S, '')
        F, jo, ossz = MR.osszesit(d)
        assert F['kotojel'] == [52, 54, 1] and F['szorend'] == [50, 54, 2] and jo == ['kotojel'] and ossz == (52, 54)
        J = types.SimpleNamespace(gyoker=d, egyenkent=lambda t, s: False, lsj_kivetel=lambda t, s: False)
        for f, vart in (('kotojel', None), ('szorend', 'mert_vak'), ('kodtoredek', 'mert_vak')):
            h, o, _r = F[f]
            tanu = dict(nev=MR.CS.tanu_nev(f), tabla=AL.lista.BDB, mezo='szoveg', hibafajta=f, magaban='igen', jel='-', ut='MERES.md',
                        szkript='MERES.md', meres_naplo='MERES.md', kuszob=str(AL.B.MERT_FAJTA_KUSZOB[f]), helyes=ossz[0], osszes=ossz[1],
                        fajta_helyes=h, fajta_osszes=o, vak_helyes=h, vak_osszes=o)
            sor = dict(tabla=AL.lista.BDB, mezo='szoveg', ok=f, kulcs='strong=H1|sorszam=1', indok='x')
            baj = AL.B.Jegyzek.mert_baj(J, tanu, sor['kulcs'], AL.B.mert_arany(tanu), sor)
            assert baj is vart is None or baj.startswith(vart), (f, baj)
        MR.I.tsv(d + '/meres_ellenor_2.tsv', MR.ELLENOR, ell[2][1:], '')
        try:
            MR.osszesit(d)
            raise AssertionError('a hiányos ítélettábla átment')
        except SystemExit:
            pass


if __name__ == '__main__':
    for nev, f in sorted(globals().items()):
        if nev.startswith('test_'):
            f()
            print('OK   ', nev)
