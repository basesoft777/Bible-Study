"""A 2. javításadag segédeinek tesztje, táblák nélkül: python eszkozok/szotar_alap/masodik/teszt_masodik.py"""
import os
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
import cserelista as CS  # noqa: E402
import igehelyek as IG  # noqa: E402
import kerdes as K  # noqa: E402
import meres as MR  # noqa: E402
import ures_hu as UH  # noqa: E402
import vegig as VG  # noqa: E402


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


def test_jel_ablak():
    """a magyar pár legszűkebb része: írásjel nélkül, magyar könyvnévvel; lefordítható latin szót nem visz át"""
    assert CS.jel_ablak('דָּא זֶה,', 'זֶה, דָּא') == (('דָּא זֶה', 'זֶה, דָּא'), False, False)
    assert CS.jel_ablak('משת,', 'משח,')[0] == ('משת', 'משח')
    resz, ele, moge = CS.jel_ablak('הִתְקַדֵּשֹׁ2Chr', 'הִתְקַדֵּשׁ 2Chr')
    assert resz == ('הִתְקַדֵּשֹׁ', 'הִתְקַדֵּשׁ') and not ele and moge            # a tapadt könyvnév elé szóköz kell
    assert CS.jel_ablak('1Kin 3:4;', '2Kin 3:5;')[0] == ('1Kir 3:4', '2Kir 3:5')
    assert CS.jel_ablak('אב see דג', 'דג see אב') is None                          # az ablakban angol szó áll
    assert CS.jel_ablak('cattle2Chr', 'cattle 2Chr') is None                       # a szám a könyvnévből szakadna ki
    assert CS.jel_ablak('x אב, y', 'x אב y') is None                               # csak írásjel változik


def _par(angol, magyar, regi, uj, beirt=(), belso='', **r):
    """a magyar csere (régi, új, előfordulás), vagy a kimaradás oka: egy szakasz, egy `teljes` magyar cella"""
    k = 'H0001', '2'
    A = types.SimpleNamespace(beirt=beirt, belso={k: belso}, cel={k: angol}, sorrend={'H0001': ['2']}, utvonal={k: 'Qal'}, regi_szoveg=lambda k: (angol, None, None),
                              rov=types.SimpleNamespace(veszit=lambda *a, **b: False, ir=lambda *a, **b: None),
                              ford={'H0001': [dict(entry_id='H1', jelentes_szam='teljes', forditas_hu=magyar)]})
    L = CS.Lista(A, dict(szorend='100.0', igehely='-'))
    L.egy(dict(dict(id='L1', leletek='L1', fajta='szorend', strong=k[0], sorszam=k[1], kezdet=str(angol.index(regi)), regi=regi, uj=uj, kezi='-',
                    helyek='1Móz 1:1', sefaria_idezet=''), **r), 'szakasz', 'indok', proba=False)
    return L, [(x['regi'], x['uj'], x['elofordulas']) for x in L.magyar] or [x[2] for x in L.kihagyott]


def test_magyar_par():
    """a teljes rész az első; ha az írásjele miatt nincs a magyarban, az ablak; a bizonytalan hely kimarad"""
    assert _par('a דג אב, x', 'egy דג אב, y', 'דג אב,', 'אב דג,')[1] == [('דג אב,', 'אב דג,', '1/1')]
    assert _par('a דג אב, x', 'egy (דג אב) y', 'דג אב,', 'אב דג,')[1] == [('דג אב', 'אב דג', '1/1')]
    assert _par('a דגx2Chr', 'egy דגx2Krón', 'דגx2Chr', 'דבx 2Chr')[1] == ['hu_regi_alak_nincs']
    assert _par('a דג2Chr 3:4', 'egy דג2Krón 3:4', 'דג2Chr', 'דב 2Chr')[1] == [('דג2Krón', 'דב 2Krón', '1/1')]
    assert _par('a דג אב, x', 'egy (דג אב) y דג אב.', 'דג אב,', 'אב דג,')[1] == ['hu_hely_vagy_darabszam_elter']
    beirt = {AL.B._csere_azonossag(dict(tabla=AL.lista.BDB, kulcs='strong=H0001|sorszam=2', mezo='szoveg', regi='׳ה', uj='ה׳'))}
    L, par = _par('a ׳ה x', 'egy ׳ה y', '׳ה', 'ה׳', beirt)                          # azonos szövegű csere már él: hosszabb környezet
    assert (L.angol[0]['regi'], L.angol[0]['uj']) == ('׳ה x', 'ה׳ x') and par == [('׳ה', 'ה׳', '1/1')]
    assert AL.B.par_hash('׳ה x', 'ה׳ x') in L.magyar[0]['indok'] and L.angol[0]['elofordulas'] == '1/1'
    assert _par('a 29:4; b x', 'egy 29:4; b y', '29:4;', '29:4')[1] == [('29:4;', '29:4', '1/1')]      # csak írásjel változik
    assert _par('a torok> x', 'egy torok> y', 'torok>', 'torok')[1] == [('torok>', 'torok', '1/1')]
    assert _par('a throat> x', 'egy torok> y', 'throat>', 'throat')[1] == ['hu_regi_alak_nincs']
    L = _par('אב x 1Say y', 'z', '1Say', '1. Say', belso='5|1Say|Qal/1/-')[0]         # a belső fej jele nem írható át
    assert not L.angol and L.kihagyott == [('L1', 'angol', 'belso_fej_jelet_irna_at')]
    L = _par('אב x 1Say y', 'z', 'אב', 'אבג', belso='5|1Say|Qal/1/-')[0]               # előtte: a fej helye eltolódik
    assert len(L.angol) == 1 and L.mai_fej['H0001', '2'] == '6|1Say|Qal/1/-'
    assert CS.bovit('a b', 2, 'b', 'c') == (0, 'a b', 'a c')
    assert _par('a 15:20; x', 'egy 15:20; y', 'a 15:20;', 'a Exod 15:20;')[1] == [('15:20', '2Móz 15:20', '1/1')]     # beszúrt könyvnév
    L, par = _par('a 1Kin 3:4; x', 'egy 1Kir 3:4; y', '1Kin', '2Kin', fajta='igehely', tanuk='SEFARIA_BDB::x.json::igazol::2 K 3:4 ;; TAHOT::2Kir 3:4::igazol::דג')
    assert par == [('1Kir', '2Kir', '1/1')] and not L.eredmeny                      # a két tanús sor nem modell-ítélet
    assert L.magyar[0]['tanuk'] == L.angol[0]['tanuk'] and 'par=strong=H0001|sorszam=2#1/1#' in L.magyar[0]['indok']


def test_igehely():
    """hivatkozások öröklött könyvvel és versfelsorolással; a négy ítélet; a javasolt oldalon mindnek állnia kell"""
    assert IG.hivatkozasok('Gen 4:24, 33; 6:8-9 x') == [('1Móz', 4, 24), ('1Móz', 4, 33), ('1Móz', 6, 8), ('1Móz', 6, 9)]
    assert IG.kulonbseg('Gen 4:24; 6:8', 'Gen 4:24; 6:18') == ([('1Móz', 6, 8)], [('1Móz', 6, 18)])
    assert IG.kulonbseg('1Kin 8:28; 9:1', '2Kin 8:28; 9:1')[1] == [('2Kir', 8, 28), ('2Kir', 9, 1)]     # az öröklő helyek is
    assert [IG.dont(*x) for x in (([False], [True]), ([True], [False]), ([True], [True]), ([False], [False]), ([False], [True, False]),
                                  ([True], []))] == ['javasolt_igazolt', 'mai_igazolt', 'mindketto', 'egyik_sem', 'egyik_sem', 'nem_merheto']


def test_ures_hu():
    """az üres cella szövege az előző sorból kerül át, az összefűzött szöveg nem változik; a kétes határ nyitva marad"""
    def fut(en, hu):
        sorok = [dict(strong='H0001', sorszam=str(i + 1), jel='', szoveg=x) for i, x in enumerate(en)]
        cellak = [dict(szoveg_hu='', hu_kezdet='', hu_hossz=''), dict(szoveg_hu=hu, hu_kezdet='0', hu_hossz=str(len(hu)))] + [
            dict(szoveg_hu='', hu_kezdet='', hu_hossz='') for _x in en[2:]]
        ki = UH.tolt(sorok, hu, cellak)
        assert ''.join(''.join(r['szoveg_hu'].split()) for r in cellak) == ''.join(hu.split())
        return [ki[i][0] for i in sorted(ki)], [r['szoveg_hu'] for r in cellak]
    assert fut(['אב', 'father אב', 'דג see דב'], 'apa אב (דג l. דב)') == (['betoltheto'], ['', 'apa אב', '(דג l. דב)'])
    assert fut(['אב', 'father אב', '3); again דג'], 'apa אב 3); ismét דג') == (['betoltheto'], ['', 'apa אב', '3); ismét דג'])
    assert fut(['אב', 'father אב one', 'two דג'], 'apa אב egy kettő דג')[0] == ['nyitott']


def test_vegig_meres():
    """a tanúsorok a MERES.md számaiból; a küszöb alatti fajta kimarad; hibás összeg megállít"""
    fej, sor = '`helyes/osszes` (a megfelelő): %s. A', 'rontas:\tOPUS_ITELET_%s\t%s\t%d'
    jo, ossz = VG.meres_szamok('\n'.join([fej % '107/108', sor % ('KOTOJEL', '53/54', 0), sor % ('SZOREND', '54/54', 1), sor % ('EGYEB', '54/54', 2)]))
    assert jo == {'kotojel': (53, 54), 'szorend': (54, 54)} and ossz == (107, 108)
    S = VG.tanusorok(jo, ossz)
    assert [r['nev'] for r in S] == ['OPUS_ITELET_KOTOJEL', 'OPUS_ITELET_KOTOJEL_HU', 'OPUS_ITELET_SZOREND', 'OPUS_ITELET_SZOREND_HU']
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(d + '/eszkozok/beolvaszto')
        open(d + '/' + AL.B.MERT_UT, 'w', encoding='utf-8', newline='').write(
            '\n'.join('\t'.join(x) for x in [AL.B.MERT_OSZLOPOK] + [[r[o] for o in AL.B.MERT_OSZLOPOK] for r in S]) + '\n')
        T = AL.B.mert_tanuk(d, {})                                                   # a beolvasztó jegyzék-olvasója elfogadja
        assert len(T) == 4 and AL.B.mert_arany(T['OPUS_ITELET_KOTOJEL']) == '98.1'
    try:
        VG.meres_szamok('\n'.join([fej % '108/108', sor % ('KOTOJEL', '53/54', 0)]))
        raise AssertionError('az eltérő összeg átment')
    except VG.Megall:
        pass


if __name__ == '__main__':
    for nev, f in sorted(globals().items()):
        if nev.startswith('test_'):
            f()
            print('OK   ', nev)
