"""A 2. javításadag segédeinek tesztje, táblák nélkül: python eszkozok/szotar_alap/masodik/teszt_masodik.py"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
import kerdes as K  # noqa: E402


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


def test_indok():
    assert K.tiszta('a | b :: c ;; d\t e') == 'a b c d e'
    baj = AL.B.kezi_itelet_baj('kezi: claude-opus-5-6 | 2026-12-30 | %s' % K.tiszta('A szótár nem ezt a szót idézi.'))
    assert baj is None, baj


if __name__ == '__main__':
    for nev, f in sorted(globals().items()):
        if nev.startswith('test_'):
            f()
            print('OK   ', nev)
