#!/usr/bin/env python
"""Az átemelt Thayer-javítások osztályai és tartalmi szabályai (F241-KI23.4).

A szerkesztő, 2026-12-23, erre: „Maradhat a Thayer kb. 850 élő javítása két független forrás nélkül is?”: „Igen, maradjanak”;
„maradjanak”; a hiányjelre: „Igen, jó így”; a négy Platón-helyre: „Igen, írjátok át”. Mérés: naplok/BEOLVASZTAS/thayer/JELENTES.md.

Az engedély a `thayer` lánc rögzített naplójára szól (`atemelt.PROFILOK`); itt csak az áll, mit írhat egy osztály sora. Minden
osztály magában szigorú: ami a szabályán túl változtat, bukik; „magában elég, a többi igazolással” ág nincs.

  arva_jel      a `regi` egyetlen „>”, az `uj` üres; a cellában nincs hozzá nyitó „<”
  zarojel       egyetlen helyen egyetlen zárójel („<>” is) törlése, beírása vagy cseréje; szám és szó nem olvad össze; a cella
                párosítatlan zárójeleinek száma csökken
  szorend       egy összefüggő héber szósor ugyanazokkal a szavakkal, pontozással együtt, más sorrendben; minden más a helyén;
                csak a `VAK_ELFOGADOTT` sora
  heber_betu    a `BETU_ZART` 15 sora
  egyeb         az `EGYEB_ZART` sora (benne a `beszuras_szokoz` kilenc sora); vagy mondatcsonk („… szóra” -> „… fordítására használja”), ill. héber szórend, és akkor
                a `VAK_ELFOGADOTT` sora
  ketseges_nev  a `NEVEK` zárt táblája, csak a `NEV_HELYEK` 42 helyén; Platón művénél és a modern szótárcímnél ott sem
  beszuras      a `BESZURASOK` 15 helye, a szöveg lenyomatával
  kiesesjel     csak „[…]” (és szóköze) a „, ;” alakú üres helyre; a sor megnézett tanúja megvan: a címszó Thayer-szócikke,
                vagy olyan vers, amely a cellában áll vagy tartalmazza a címszó Strong-számát. `ures_zarojel` okkal: „()” -> „([…])” egy
                jóeli hivatkozás után, ha a nyers `Thayer.lexicon` ugyanazon a helyén is üres a zárójel (`_ures_zarojel`)
  sofista       a `SOFISTA` négy helye, az LSJ „Pl. Sph.” idézetével

Pótló sora csak a `FORRAS_HASH_POTLAS` 14 fordításának van (`potlas_baj`).
"""
import collections
import hashlib
import html
import os
import re
import sqlite3
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)
import atemelt as ATEMELT  # noqa: E402

SZAKASZOK, FORDITASOK = 'adat/thayer_szakaszok.tsv', 'adat/forditasok.tsv'
# a csereterv `ok` mezője -> az egyetlen osztály, amelybe tartozhat
OK_OSZTALY = {'heber_sorrend': 'szorend', 'arva_jel': 'arva_jel', 'b78:zarojel': 'zarojel', 'b78:heber_betu': 'heber_betu',
              'b78:egyeb': 'egyeb', 'ketseges_nev': 'ketseges_nev', 'beszuras': 'beszuras', 'jel': 'kiesesjel',
              'sofista': 'sofista', 'beszuras_szokoz': 'egyeb',
              'ures_zarojel': 'kiesesjel'}
OSZTALYOK = tuple(sorted(set(OK_OSZTALY.values())))
# osztály -> a táblák, amelyeket írhat; ami itt nem áll, csak a magyar fordítást
_TABLAK = {'beszuras': (SZAKASZOK,), 'kiesesjel': (SZAKASZOK, FORDITASOK)}

NEVEK = {'Sophocles': 'Szophoklész', 'Homer': 'Homérosz'}
_NEV_RX = re.compile(r'(Sophocles|Homer)(?:-?(t[óő]l))?')
_MODERN_RX = re.compile(r'\W*(?:Greek )?(?:Lex|Gloss)')                   # E. A. Sophocles szótára
_SZOFISTA_RX = re.compile(r'Platón\W*$')

SOFISTA = {('G1624', 'sz4'): ('Platón, Sophocles, o. 222 a', 'Platón, A szofista, o. 222 a'),
           ('G1243', 'sz4'): ('Platón, Szophoklész, o. 267 b', 'Platón, A szofista, o. 267 b'),
           ('G0823', 'sz2'): ('Platón, Sophocles 229 d', 'Platón, A szofista 229 d'),
           ('G1365', 'sz2'): ('(Platón (Sophocles)', '(Platón (A szofista)')}

# a 15 héberbetű-csere; vak ítélet: mind jó
BETU_ZART = {
    ('G5043', 'sz4', 'הַגְּבִיאִים', 'הַנְּבִיאִים'),
    ('G3522', 'sz2', 'צוּן', 'צוּם'),
    ('G5567', 'sz4', 'נִנֵן', 'נִגֵן'),
    ('G1713', 'sz5', 'סֹחֵד', 'סֹחֵר'),
    ('G0918', 'sz2', 'טָלְמַי', 'תַּלְמַי'),
    ('G4614', 'sz2', 'חוהֵב', 'חורֵב'),
    ('G0603', 'sz2', 'הִתהולֵל', 'הִתְחוֹלֵל'),
    ('G3796', 'sz3', 'עֶבֶר', 'עֶרֶב'),
    ('G0920', 'sz2', 'יוהָנָן', 'יוחָנָן'),
    ('G2496', 'sz2', 'יְחורָם', 'יְהורָם'),
    ('G0133', 'sz2', 'הַתּודָד', 'הַתּודָה'),
    ('G1286', 'sz2', 'הִפְחִיר', 'הִפְחִיד'),
    ('G2283', 'sz2', 'טָמָר', 'תָמָר'),
    ('G3121', 'sz2', 'מַחֲלַלְאֵל', 'מַהֲלַלְאֵל'),
    ('G3326', 'sz11', 'גִּלְחַם', 'נִלְחַם')}
# a 42 kétséges név helye (strong, jelentés); máshol E. A. Sophocles, a modern szerző is állhat
NEV_HELYEK = frozenset(tuple(x.split(':')) for x in '''
    G0797:sz2 G0899:sz4 G0939:sz3 G0957:sz2 G1202:sz2 G1468:sz4 G1493:sz2 G1523:sz2 G1533:sz3 G1553:sz3
    G1563:sz4 G1587:sz5 G1670:sz5 G1786:sz2 G1791:sz2 G1825:sz2 G1914:sz2 G2019:sz2 G2154:sz2 G2234:sz2
    G2274:sz4 G2718:sz2 G3030:sz3 G3030:sz4 G3038:sz2 G3325:sz2 G3326:sz5 G3349:sz8 G3724:sz4 G3778:sz16
    G3824:sz2 G3838:sz2 G3890:sz2 G4160:sz19 G4264:sz3 G4314:sz21 G4470:sz2 G4525:sz4 G4535:sz2 G4722:sz3
    G4774:sz2 G4792:sz4
    '''.split())
# egyedi mondatjavítások, egyenként vak ítélettel (naplok/BEOLVASZTAS/thayer/vak/); bővíteni csak új ítélettel
EGYEB_ZART = {
    # a ma élő F0.70 javítósor átvétele (kapitányi döntés, 2026-12-25)
    ('G2882', 'sz2', ', ;', ';'),
    ('G2899', 'sz2', ', ;', ';'),
    ('G2671', 'sz2', 'Verfiuchung,Verwünschung', 'Verfluchung, Verwünschung'),
    ('G2671', 'sz2', 'a Septuaginta főként כְּלָלָה megfelelője', 'a Septuaginta főként a קְלָלָה megfelelője'),
    ('G5356', 'sz2', 'Aeschylus és Hérodotosz óta', 'Aiszkhülosz és Hérodotosz óta'),
    ('G0012', 'sz2', 'a klasszikus görögben melléknév, (ος, (a ὁ βύσσος = βυθός szóból), feneketlen',
     'a klasszikus görögben melléknév (a ὁ βύσσος = βυθός szóból), feneketlen'),
    ('G0012', 'sz2', 'Aeschylus, a Septuaginta (931) 950', 'Aiszkhülosz, Heten Théba ellen (931) 950'),
    ('G0012', 'sz2', 'Római Kelemen, 1 Cor. 20, 5 [ET] ἀβύσσων', 'Római Kelemen első levele 20,5: ἀβύσσων'),
    ('G0012', 'sz2', 'uo. 59, 3 [ET] ὁ ἐπιβλέπων', 'uo. 59,3: ὁ ἐπιβλέπων'),
    ('G0012', 'sz2', '(Act. Thom.32ὁ τήν', '(Tamás cselekedetei 32: ὁ τήν'),
    ('G0012', 'sz2', 'B. D. American edition under the word )', 'B. D. amerikai kiadás, a címszónál)'),
    ('G0012', 'sz2', "Innen: 'a mélység' tengere:", 'Innen a tengerről mint „mélységről”:'),
    ('G1944', 'sz2', '(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;', '(Bölcs 3:12 (3:13); 14:8;'),
    ('G0647', 'sz4', 'a helyen, We egy ilyennek a másolata.', 'a helyen, közlik egy ilyennek a másolatát.'),
    ('G3857', 'sz2', 'Delitzsch, We lag das Paradies?', 'Delitzsch, Wo lag das Paradies?'),
    # szóköz a szám mellett
    ('G4561', 'sz4', 'Sept.622γέροντα', 'Sept. 622 γέροντα'),
    ('G4893', 'sz4', 'Thucydides8ἅπασιν', 'Thucydides 8 ἅπασιν'),
    ('G0804', 'sz3', 'Tdf.7ἀσφαλην', 'Tdf.7 ἀσφαλην'),
    ('G1896', 'sz2', 'Tdf.7ἐφειδον', 'Tdf.7 ἐφειδον'),
    # `beszuras_szokoz`: a beszúrt szöveg elől a magyarban is hiányzó szóköz (kapitányi döntés, 2026-12-24)
    ('G1100', 'sz4', 'τῷ νοιλαλεῖν', 'τῷ νοι λαλεῖν'),
    ('G2675', 'sz5', 'αὐτῷ νοικτλ.', 'αὐτῷ νοι κτλ.'),
    ('G3536', 'sz2', '(ΝινευιΝινιος', '(Νινευι Νινιος'),
    ('G3563', 'sz4', 'eset νοινου,', 'eset νοι νου,'),
    ('G4404', 'sz2', '(WH πρωιπρώ', '(WH πρωι πρώ'),
    ('G4404', 'sz2', '(πρωισκοτίας', '(πρωι σκοτίας'),
    ('G4404', 'sz2', "λίαν πρωιβ'.", "λίαν πρωι β'."),
    ('G4404', 'sz2', 'ἀπό πρωιἕως', 'ἀπό πρωι ἕως'),
    ('G4407', 'sz2', '(πρωιὁ', '(πρωι ὁ'),
    # közvetlen héber szórendcsere a mai cellából (kapitányi döntés, 2026-12-25; DT1204 végleges alakja): a vak ítélő a köztes,
    # előtorzított alakot látta
    ('G1188', 'sz2', 'יָשַׁב פְּ לִימִין', 'יָשַׁב לִימִין פְּ'),
    ('G4750', 'sz3', 'אֶל־פֶּה פֶּה דִּבֶּר', 'פֶּה אֶל־פֶּה דִּבֶּר')}
# a hat szakasz (strong, sorszam) -> a magyar szóköz-cserék száma: a `forras_hash`-ük csak ezek után pótolható
MAGYAR_SZOKOZ = collections.Counter((x[0], x[1][2:]) for x in EGYEB_ZART if x[0] in ('G1100', 'G2675', 'G3536', 'G3563', 'G4404', 'G4407'))

# A `szorend` sorai, és az `egyeb` héber szórend- és „… szóra” sorai: csak amit a vak ítélet elfogadott (az új alak a jobb),
# és nem maradt nyitott. Forrás az ítélettábla, nem a csereterv: naplok/BEOLVASZTAS/thayer/vak/{kulcs,kulcs_teljes,valasz_1..5}.tsv;
# a sor szövegét az `azon` alapján a valtozaslista.tsv adja. A `test_zc11` újraszámolja. Egy tétel: `vak_lenyomat`.
VAK_ELFOGADOTT = frozenset('''
    02e8c511e2110b8c 04332ed5355bc39b 0518af08bf92bb4f 06db259ede21c281 07f5f41f50a5534f 0848fdde9db10fe7
    08f11405603aca8e 0928a5278099cb40 09bce1575a57fd6a 09e3feb5eddf98ee 0abc563342a37363 0b0787d2ba0725a2
    0c00f2454403c78d 0c9e4b6a53bbc4e8 0e710e977b7fe302 0fc3f930475df8bf 1135218a07b8f5a4 115a030a03291d30
    115b9747e37b3715 115f80ad4bb85a65 117f47452ac571dd 133e0ab9e524f451 135b8dd373363662 13fcebb3bd902e03
    14ac328fb1be2eb6 181013af28a6af62 18dbccfb4f71a99b 198847ead7f02404 19935001b01ec771 19bc5f7fe778d4dd
    1a447f14bc4169ed 1b488671f250026b 1d05c688b0fb4f14 1e4f5927ca7f9417 1f32774de4503b1c 1fbd3b6b9a8af50d
    208fcc7e2a647ee9 223c4338784cea6c 23a1a2156496c2d1 2401a6b41a13f836 24bf9a57ce2865b1 2779274ca9b63749
    279318c251bfbd66 283048659fa932a2 28375c5208b26267 28cd8fabbbbeb6e1 2a713043e18e1bcf 2acc949224c77032
    2c2d69a3dc6c4021 2c90ebfec9b6227e 2cf656bdb11a7fca 2e0fa8ee015f749b 2e2d9b56c469c9d4 2f6625660ff17623
    2f74c4e0ceb341e6 31da60a933ff046e 32754157a46fdffc 372ea1142451b3c9 380e2799fd6f3407 38378bb9d8887ac7
    38fa0df368ec9056 398e878c26a731b8 39ef40c0a34f48e9 3a12f2a8856cca82 3a4f8902ce0f6ff1 3b068cada07bb7f4
    3c28ea4a7bc84630 3cb9f0f79f6f33be 3ce9c39e8bb9b857 3e659c15382ec344 3e69d0c735dc40a2 3f18f0e04e451712
    3f371ea9357971e8 3fcd2cae9430639b 40458a50190f0e92 40c517c4d0551fab 40f9297d1ec1a3db 41048f707407cf06
    41166f5669f0dca2 42b6b401979e10ea 43c6f351a434e089 4466b1232dc8efee 44813329b6339f1a 454434af849dbf29
    45b12363bff303b6 46a9e33964bd8341 46e368facd5f7f5e 46fc7bdb939cca8f 476ca600b2931ba7 476f781442a8fc60
    4a6e910f2969027f 4ac6db8013544841 4ae079adbcc8cd17 4b11630c9b538bcf 4bc41411863080cc 4d2f3aad5889a921
    4d74d466afb6df6f 4da04887f6ce432b 4e2487ca24054eaa 4ea139b0c5dd7521 4efb6079fb199e3b 4f3894742f2ebfde
    4f3944db7dfaa81a 50697174034d1d99 50f61629596b4dde 52d7aa0ea867e7a3 5389831d684dc455 54973bbf8bd64241
    54fbb4eeccfac39b 55223a0a894945ea 55729940861501d7 57263533c3194656 5805e7ef4fbcdd3f 582f476a4fae22b4
    587cda9f16fe8a67 59da0306d141399f 5c3e4ab430a1ba5b 5e735aa60e53d1eb 5f687c877d9d2f81 60f0183f93132fc1
    61c5ced60e521f3e 61dc00e75ae2a4f2 63600867af7418e6 64043fb5b944fb1c 641faf81911b3326 644ff3c645da9351
    64add1cf9aca0369 6660f3d89bd28015 6665e3dd57581fb0 670942d3e4bc7747 69088aaf0652d7f2 692f8003fb6eec23
    6d1e89259107b22b 6dd6dca1a0cb662b 6de2800fc8250c2e 6f757fb863c9206d 7063b319ee4a22e6 70bd7bf26b6ef23b
    7126f4f2d3f80064 71a04ac0933a8348 71e2cca35c4018a0 72a871b885ea9129 72f9d0607c48ed4d 732b6b392384ab3c
    737407288dff09b8 73b97c7950f9de69 7503779a0e003776 769b607a0ef2068d 785327dea779ad11 7926db2bca169206
    795ef1e6d4eaedb0 7aa2ef3b00d77a8c 7aa96b14070c4f92 7ad6fb6d0d2c1dcc 7b31b61e9d33095b 7b4786a1a2e72b0d
    7c50bb6f8dd7e1f6 7cda90ebf487717c 7e2d075c35697b26 7f6ed2668c075dd6 7fcd87d835e56bd2 807d6fb33ed03bbe
    818ff028a5c0bb55 820f33a3a4d672f0 83ad10944ae169ba 84f3351fb52229ce 8526d900d7c2b991 852b7d46f6138698
    858558039b7f9439 85c3077ee99c18d3 8697e28f8f17e17f 86e00aac8cd579cd 86f817e9c09e3bf6 8752e8667cf7a595
    87d333079f015e7a 88c8a2570e24db0e 8b7ec7f962a7825e 8c2f66c29b812549 8cb1290c0ee2d0e7 8d5a71d25f6c75ee
    8ddb7bd3449b0b1a 8de7db49acb1b879 8dfc5d83d83f3152 91fa9b0f0862591a 9305b1a4f45971dd 944681dde93f6f05
    94a48ccbbda8e58e 95230b938d122774 95aa7c190e2df2d5 95b02d6606cac14b 95be4b2822a5e025 965f9a199379b0c3
    977cdfdceb4bb179 98a4318f2adfff74 9a1b0c22421779f8 9a69895b6b302a7d 9c35a0915e3c5384 9c59505207ea102f
    9ceb34d0d8c6dd8e 9e31b1664794d10e 9e854136ce6ada5f 9eb57566fe3cb8ce 9ecee30ffd9bd7a8 a16c92463a6a4953
    a19660ec9613313e a4a8baea506a7ed6 a509f9fd671e8d2a a52083b0c82e4830 a7fd268ea99ce85a a81b978a848454e7
    a8adba0ef6dc1221 a947e594df835d25 a9a0f82129d320c4 a9ce22df2a1fcc4e a9f51576767b4025 aa787bdeb740964f
    ac0287a274f6296d ac56d03a14ccda52 af683e436c1ed87b afec936826a6e745 b006d4b54ae7320a b13ce3077cf2730f
    b1b4128762568ea9 b2005980ee6a49a0 b221fa49ffdb0fca b251ea633ec6d2de b312c44f7141e3e0 b39e0623c7d16865
    b3e4dfb00df67516 b4687bc58d514cf8 b586c054feeef863 b591dc39955bb9d8 b5de411caaf31306 b5ea8abbb0a5ea69
    b655da35d48f777e b7b553ffa3bcf863 b9b33d7536c203b8 ba47c10d0ba57139 ba57e31ef247c19d bac50432260fd85b
    bace43267f15966a bb4ca227f4db25dc bb7e144690f05e8e bb966b2d4ed3390f bbe84bc3ace706e3 bdf4eec47af528a7
    be63f6a1654fcf56 be66d16db8092a44 befce71a3f99d6b3 bf8919ec0fe940a8 c00665177c2097bc c12a08201de0edf5
    c1a0dad2b3d7c5dc c3c6d6a00b2cb70f c4db9c9c8fdee841 c599bc98f7ac4440 c78531aafcc2de9a c82859f4a1d5a1ae
    c88987ef7ccd9cf5 cb4303096743b92c cd4d42a478380171 ce36fd09762e87d1 cedd0495b0d7af4d cf1bef8471c58b23
    cfb2f9d5782c32d4 d01b9b5f004a448e d17a614ca0389f22 d4141087e1a6bab6 d45b2a4a4d9340d2 d4c634d93bd174e4
    d5ef41cebb370435 d6233f37e72f215c d62446a385625e4c d6911f7f98cacdf3 d7929b9e2328b876 d7bb8088b6e8853b
    d88d1209a7608ddd d9ac41fe487ec633 d9b57e511676ef70 da0c23ceb1fb1af0 db6309de5fe68442 dc0b7711a7b74d36
    dc1095edfe98561c dc5f658de3583700 dcbad3a1324b2cf4 dccedbb935cec5ab dd07ffa4b443fb8a ddc57808b544b8fc
    e257e3fe624182e3 e37792048cd89655 e3e1e8be8f24b272 e52a6800baec3665 e742a2596004b28d e78ac56f7eaa5976
    e7e84d8b9467c23d e7f5abf6b1877175 e7fff8776c9548d1 ea768917671c00ee eb0978ef33190e83 eb8a516451140f7d
    ed58f4f338f66e00 ee2145305210007d ee548c55e537c064 ef2f6f067f941a4e ef8fc43d7e6b41c4 f03ddd8f0657568d
    f0ba4f7f7fab42a9 f185571aba68a4c1 f233614203fd0285 f30d8cb44e071185 f350bb31c5931420 f4578b7a790b8dcc
    f559738b3ac075f2 f562eb9dd5c21b6a f5c1b84423e27204 f8786fc3a1669146 f8ba93aa706a185b fafb020b196d94a2
    fb39e7add5f1f299 fb63f49313bc578d fb98768d2a9f4eac fc7601187f4a1441 fd69fa8840db487a fd6e9c297f2fc1d1
    fe9c0e9bebfada66 ff9e8f0bbac68fc4
    '''.split())


def vak_lenyomat(strong, jelentes_szam, regi, uj):
    """A sorhoz kötött lenyomat: a Strong-szám, a jelentés száma és a csere szövege."""
    return hashlib.sha1('\t'.join((strong, jelentes_szam or '', regi, uj)).encode('utf-8')).hexdigest()[:16]


def _vakon_elfogadott(k, regi, uj):
    return vak_lenyomat(k['strong'], k.get('jelentes_szam'), regi, uj) in VAK_ELFOGADOTT


# (strong, sorszam) -> SHA-1(`regi` TAB `uj`); a szöveg az adat/thayer_forras_javitas.tsv jóváhagyott pótlása, elöl egy szóközzel
BESZURASOK = {
    ('G0260', '4'): '99849da2ea6ce3c9a6f55a88cbed36a28cbcef6b', ('G0575', '13'): '0aa30adae0c082b2ebd1449181e19ffff877185c',
    ('G0846', '23'): '1ca0a46f18c05bdb526eddbae35e45fcdfc86ff9', ('G1100', '4'): 'bdd076bde9f45fa5b4f98a25be40ce858a95b71d',
    ('G1909', '49'): '37946269f999ce9263869d8dffffa2d4f6d92d36', ('G2675', '5'): 'eb2d3a6b1179a026d90c1e8b2ca6f33e242842c0',
    ('G3536', '2'): '70e3a68ee5e14556d2b475c332bdaba0e0eb19aa', ('G3563', '4'): '55e9a1ef8888c23dd484e4c6bae2f006fd36355c',
    ('G4151', '6'): 'bc8da4dbf33f478f66c26973677a1c0270783e38', ('G4404', '2'): 'c6e83a87b1dc6748a5c3e92bd356253ae3224edd',
    ('G4405', '4'): '3ecd9ad6f68941cc5122ccda0f140b39b0f064ff', ('G4406', '4'): 'f5e504085944cf8ebbc960192fc180d7ef7894ef',
    ('G4407', '2'): '0be96abfa8097529ed8041c7f3d06c99f7badcf0', ('G5132', '5'): 'c58d706915fb676554108c4b574a323d08952f40',
    ('G5567', '4'): '6f8cd93f3691b4451e5392e0470e0fb10994ae13'}

# A `forras_hash_potlas` zárt listája: (strong, sorszam) -> (régi, új hash). A 15 beszúrásból 14 szóközt kapott a szöveg elé, a
# fordítás viszont a szóköz nélküli (tapadt) szövegre készült; tartalma igaz az új szövegre (független ellenőr, 2026-12-24, mind a
# 14). Bővíteni csak elolvasott fordítással: a többi elavult hash valódi elavulás lehet.
FORRAS_HASH_POTLAS = {
    ('G0260', '4'): ('d3af419000432b1ecc4e279a3b9585d875fceca7', 'd7f5ccd4e1fc83b5c63ea3403a0d082c1d7f58dd'),
    ('G0575', '13'): ('e5d6110c4a5b12d2162a532f01e31c5bc6a47e85', 'd81941372268679b15b1997fc5fb3a224c057b23'),
    ('G0846', '23'): ('e98fa4fdd6ff7b38a800c2bdba6af2e3df0dd69a', '256cdaae06a3c1559df3648148c6e26ac56acfe0'),
    ('G1100', '4'): ('16d1c08eb3cc9a1b899c829882a11d059412b274', '68b973310347ad7d80d7c1ce07ff2dfa305a0fe1'),
    ('G1909', '49'): ('454c2247c5589305f7119eb1e7d369155b80e529', '2480fc5adc27a9922621aaa0e3e8cda153b94aca'),
    ('G2675', '5'): ('e137d2b6d5f5574eb389c5eb0f6e889d5e048f09', '3760c1d07beb144481eb4fe3eeb441578ecffe82'),
    ('G3536', '2'): ('839d82ec5494cef2cec3a015a6b65fb29c83a9b0', 'b87a2fad12d87d9b007218cd8d716277c7c77867'),
    ('G3563', '4'): ('2d71df151146fe5682c14d9920dc67da592a88e2', 'b8091b945b3862a48d818978b1dd5145742e0854'),
    ('G4151', '6'): ('d521d454593a1fabd3d923c99cf6381c99c5560b', '974873a55f74b49a2d0ff19ccd2d07c4ec11caa6'),
    ('G4404', '2'): ('e448c82bfc04c8a0228d2c0176a87afdf5fb29fe', '60c302ece72ebb4f11403c2a8488778a252ff99d'),
    ('G4405', '4'): ('c22abff0ba4793d3d6fcfe0a2f963f3fb519db69', '6068642b82c79f258f7c78d76338e615d15e506b'),
    ('G4406', '4'): ('8dfe102d8953079d85854606e3043fc3898c8753', 'cf786fa387eb11c8de6a2db2a88469a4de24e299'),
    ('G4407', '2'): ('4626383522bf63c5b113a9167bb6e8de7c8e6e22', 'bbc22636e794accf2d8dea1277afc47e194db2ba'),
    ('G5567', '4'): ('4e1c6bd2c6e67fc3b0c8dd141109c44c8bdae240', 'af90251400d83324d90d78225a15c3c224e760f9'),
}


# a beszúrás belsejében is tapadó írások: (strong, sorszam) -> ((tapadt, szóközös), …)
TAPADT_ALAK = {('G4404', '2'): (('πρωισκοτίας', 'πρωι σκοτίας'), ("πρωιβ'", "πρωι β'"), ('πρωιMat', 'πρωι Mat'), ('πρωιMar', 'πρωι Mar'), ('πρωιἕως', 'πρωι ἕως'))}


def tapadt_szoveg(alap, beszurasok, tapadas=()):
    """A fordítás forrása: a szakasz kiinduló szövege és csak a beszúrás, szóköz nélkül. None, ha nem áll elő. `beszurasok`: a szakasz
    élő `beszuras` cseréi [(regi, uj)]; `tapadas`: a szakasz `TAPADT_ALAK` párjai."""
    if len(beszurasok) != 1:
        return None
    regi, uj = beszurasok[0]
    if alap.count(regi) != 1 or not uj.startswith(regi + ' '):
        return None
    alak = uj[len(regi) + 1:]
    for tapadt, jo in tapadas:
        if alak.count(jo) != 1:
            return None
        alak = alak.replace(jo, tapadt)
    return alap.replace(regi, regi + alak)


def potlas_baj(strong, sorszam, regi, uj, mai_hash, tapadt_hash, magyar_szokoz):
    """A Thayer-fordítás `forras_hash_potlas` sorának hibája, vagy None. `mai_hash`: a szakasz mai SHA-1-e; `tapadt_hash`: a
    `tapadt_szoveg` szerinti; `magyar_szokoz`: a magyar pár élő szóköz-cseréinek száma."""
    par = FORRAS_HASH_POTLAS.get((strong, sorszam))
    if par is None:
        return 'nem a zárt lista 14 fordításának egyike'
    if (regi, uj) != par:
        return 'a régi vagy az új hash nem a zárt listáé'
    if mai_hash != uj:
        return 'az új hash nem a szakasz mai SHA-1-e'
    if tapadt_hash != regi:
        return 'a régi hash a szóköz visszacserélésével nem áll elő'
    if magyar_szokoz != MAGYAR_SZOKOZ.get((strong, sorszam), 0):
        return 'a magyar szövegben a beszúrás szóköze még hiányzik'
    return None


JEL = '[…]'
_HEBER = re.compile('[\u05d0-\u05ea]')
_CSAK_HEBER = re.compile('[\u0591-\u05c7\u05d0-\u05ea]+')
_SZORA = re.compile('(?:a )?Septuaginta (?:(?:nagyon gyakran|gyakran|többször|főleg) )?(?:a )?{0}(?:(?:, | és ){0})* szóra;?'.format(
    _CSAK_HEBER.pattern))
# egyetlen zárójel-törlés, amely két szórészt helyesen ír egybe
ZAROJEL_ZART = {('G2775', 'sz4', 'ανα(κεφαλαιόω', 'ανακεφαλαιόω')}
_ZAROJEL = re.compile(r'[()\[\]<>]')


def _atrendezes(regi, uj):
    """Igaz, ha a két alak csak egy összefüggő, tisztán héber szósor (pontozással együtt vett) sorrendjében tér el."""
    a, b = ([x for x in re.split('[ \u05be]', s) if x] for s in (regi, uj))
    mas = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    return len(a) == len(b) and bool(mas) and sorted(a) == sorted(b) and regi.count('\u05be') == uj.count('\u05be') \
        and all(_CSAK_HEBER.fullmatch(x) for x in a[mas[0]:mas[-1] + 1])


def _arva_jel(k, regi, uj, tanuk):
    return None if (regi, uj) == ('>', '') else 'csak egyetlen „>” jelet törölhet'


def _szavak(s):
    return re.findall(r'[^\W\d_]+|\d+', s)


def _egy_zarojel(a, b):
    """Igaz, ha `b` az `a`-ból pontosan egy helyen, egyetlen zárójel törlésével, beírásával vagy cseréjével áll elő
    („<”, „>” csak törölhető)."""
    e = len(os.path.commonprefix((a, b)))
    v = min(len(os.path.commonprefix((a[::-1], b[::-1]))), min(len(a), len(b)) - e)
    ki, be = a[e:len(a) - v], b[e:len(b) - v]
    return (len(ki), len(be)) in ((1, 0), (0, 1), (1, 1)) and (not ki or ki in '()[]<>') and (not be or be in '()[]')


def _zarojel(k, regi, uj, tanuk):
    if re.sub(r'\s', '', _ZAROJEL.sub('', regi)) != re.sub(r'\s', '', _ZAROJEL.sub('', uj)):
        return 'a zárójelen kívül mást is változtat'
    if not _egy_zarojel(re.sub(r'\s', '', regi), re.sub(r'\s', '', uj)):
        return 'nem pontosan egy helyen töröl, ír be vagy cserél egy zárójelet'
    if any(f(_ZAROJEL.sub(' ', regi)) != f(_ZAROJEL.sub(' ', uj)) if f is _szavak else f(regi) != f(uj)
           for f in (_szavak, ATEMELT.szamok, ATEMELT.versreszek)) and (k['strong'], k.get('jelentes_szam'), regi, uj) not in ZAROJEL_ZART:
        return 'számot vagy szót olvaszt össze vagy vág ketté'
    return None


def _szorend(k, regi, uj, tanuk):
    if not _atrendezes(regi, uj):
        return 'nem csak a héber szavak sorrendje változik'
    return None if _vakon_elfogadott(k, regi, uj) else 'a sor nincs a vak ítélettel elfogadottak közt'


def _heber_betu(k, regi, uj, tanuk):
    return None if (k['strong'], k.get('jelentes_szam'), regi, uj) in BETU_ZART else 'nem a 15 jóváhagyott betűcsere egyike'


def _egyeb(k, regi, uj, tanuk):
    if (k['strong'], k.get('jelentes_szam'), regi, uj) in EGYEB_ZART:
        return None
    if _SZORA.fullmatch(regi) and uj == regi.replace('szóra', 'fordítására használja') or _atrendezes(regi, uj):
        return None if _vakon_elfogadott(k, regi, uj) else 'a sor nincs a vak ítélettel elfogadottak közt'
    return 'nem ismert mintájú, és nem áll a zárt listán'


def _ketseges_nev(k, regi, uj, tanuk):
    if (k['strong'], k.get('jelentes_szam')) not in NEV_HELYEK:
        return 'nem a jóváhagyott helyek egyike'
    m = _NEV_RX.fullmatch(regi)
    vart = m and NEVEK[m[1]] + (('től' if m[1] == 'Sophocles' else 'tól') if m[2] else '')
    if not m or uj not in (vart, NEVEK[m[1]] + (m[2] or '')) or m[2] and uj != vart:
        return 'nem a zárt névtábla cseréje'
    return None


def _beszuras(k, regi, uj, tanuk):
    if not uj.startswith(regi + ' ') or BESZURASOK.get((k['strong'], k.get('sorszam'))) != \
            hashlib.sha1((regi + '\t' + uj).encode('utf-8')).hexdigest():
        return 'nem a 15 jóváhagyott beszúrás egyike'
    return None


NYERS_LEXIKON = 'konkordancia/lexikonok_nyers/Thayer.lexicon'
# a „()” -> „([…])” csere könyvei: a cella könyvneve -> a nyers lexikoné. Kapitányi döntés, 2026-12-25: csak a Jóel 2:28–32 helyei;
# a többi üres zárójel név szerint nyitva (naplok/BEOLVASZTAS/thayer/ures_zarojel_nyitott.tsv).
URES_KONYV = {'Joe': 'Joe', 'Jóel': 'Joe'}
_URES_RX = re.compile(r'(Joe|Jóel) (2:(?:28|29|3[0-2]))((?:-[^\W\d_]+| nyomán)? )\(\)')
_NYERS = {}


def nyers_szocikk(gyoker, strong):
    """A nyers `Thayer.lexicon` szócikke a formázó címkék nélkül; ami más „<” jel mögött áll, bent marad. None, ha nem olvasható."""
    ut = os.path.join(gyoker, *NYERS_LEXIKON.split('/'))
    if ut not in _NYERS:
        _NYERS[ut] = {}
        if os.path.isfile(ut):
            kapcsolat = sqlite3.connect('file:%s?mode=ro' % ut.replace(os.sep, '/').replace('?', '%3f').replace('#', '%23'), uri=True)
            try:
                _NYERS[ut] = {'G%04d' % int(t[1:]): re.sub(r'</?[a-z][^<>]*>', '', d)
                              for t, d in kapcsolat.execute('SELECT Topic, Definition FROM Lexicon') if re.fullmatch(r'G\d+', t)}
            except sqlite3.DatabaseError:
                pass
            finally:
                kapcsolat.close()
    return _NYERS[ut].get(strong)


def lexikon_szoveg(gyoker, strong):
    """A nyers szócikk olvasható szövege (DT-F241dmi): csak a valódi címke, a kép- és a célhivatkozás esik ki; a címkét nem nyitó „<”
    mögötti szöveg és a címszó-hivatkozás neve (`<TOPIC:Rain>`) megmarad. Hiányzó szócikk: ''."""
    s = re.sub(r'<(?:REFERENCE|DATE|FOOTNOTE|BITMAP)[^<>]*>', '', nyers_szocikk(gyoker, strong) or '')
    s = re.sub(r'<TOPIC:([^<>]+)>', r'\1', s).replace('<ERROR/BIBLE:', '').replace('<', '')
    return html.unescape(s)


def _ures_zarojel(k, regi, uj, tanuk, nyers):
    """A teljesen üres „()” „([…])”-re írásának hibája, vagy None. `nyers`: a szócikk nyers szövege."""
    m = _URES_RX.fullmatch(regi)
    if not m or uj != regi[:-2] + '(' + JEL + ')':
        return 'csak a „Jóel 2:28–32 ()” üres zárójelébe írhat „[…]” jelet, a zárójel és minden más megmarad'
    hely = '%s %s' % (URES_KONYV[m[1]], m[2])
    if nyers is None:
        return 'a nyers lexikon szócikke nem olvasható'
    zarojelek = re.findall(re.escape(hely) + r'(?!\d)\s*\(([^()]*)\)', nyers)
    if not zarojelek or any(zarojelek):
        return 'a nyers lexikonban a hely (%s) zárójele nem üres, vagy nincs meg' % hely
    if not any(nev == 'THAYER' and tanu == k['strong'] and hely + ' ()' in idezet for nev, tanu, idezet in tanuk):
        return 'nincs megnézett tanúja: a szócikk Thayer-szövege a „%s ()” hellyel' % hely
    return None


def _kiesesjel(k, regi, uj, tanuk, cella, vers_strongok):
    if uj.count(JEL) <= regi.count(JEL) or re.sub(r'\s', '', uj.replace(JEL, '')) != re.sub(r'\s', '', regi.replace(JEL, '')) \
            or not ATEMELT.csak_jelet_ir(regi, uj):
        return 'nem csak „[…]” jelet ír be'
    if any(not re.search(r'[,;]\s*$', uj[:m.start()]) or not re.match(r'\s*;', uj[m.end():]) for m in re.finditer(re.escape(JEL), uj)):
        return 'a jel nem két írásjel közti üres helyen áll'
    if not any(nev == 'THAYER' and hely == k['strong'] or nev == 'MACULA_GOROG'
               and (re.search(r'(?<![^\W_])%s(?!\d)' % re.escape(hely), cella) or k['strong'] in vers_strongok(hely))
               for nev, hely, _idezet in tanuk):
        return 'nincs megnézett tanúja (a szócikk Thayer-szövege, vagy a cellában álló, ill. a címszót tartalmazó vers)'
    return None


def _sofista(k, regi, uj, tanuk):
    if SOFISTA.get((k['strong'], k.get('jelentes_szam'))) != (regi, uj):
        return 'nem a négy jóváhagyott Platón-hely egyike'
    if not any(nev == 'LSJ' and hely == k['strong'] and idezet.startswith('Pl. Sph. ') for nev, hely, idezet in tanuk):
        return 'nincs LSJ-idézet („Pl. Sph.”)'
    return None


_SZABALYOK = {'arva_jel': _arva_jel, 'zarojel': _zarojel, 'szorend': _szorend, 'heber_betu': _heber_betu, 'egyeb': _egyeb,
              'ketseges_nev': _ketseges_nev, 'beszuras': _beszuras, 'kiesesjel': _kiesesjel, 'sofista': _sofista}


def tartalom_baj(osztaly, tabla, kulcs, ok, regi, uj, tanuk, cella='', vers_strongok=lambda hely: (), nyers=lambda strong: None):
    """Az osztály tartalmi szabályának hibája vagy None. `kulcs`: a kulcs mezői; `tanuk`: [(név, hely, idézet)], a sor
    megtalált tételei. A `kiesesjel` vers-tanújához: `cella` a cella mai szövege, `vers_strongok(hely)` a vers
    Strong-számai. Az `ures_zarojel` okhoz: `nyers(strong)` a nyers lexikon szócikke."""
    if osztaly not in _SZABALYOK:
        return 'ismeretlen osztály: %s' % osztaly[:40]
    if OK_OSZTALY.get(ok) != osztaly:
        return 'a sor `ok` mezője (%s) nem `%s` osztályú' % (ok, osztaly)
    if tabla not in _TABLAK.get(osztaly, (FORDITASOK,)):
        return 'a `%s` osztály nem írhatja ezt a táblát: %s' % (osztaly, tabla)
    if not re.fullmatch(r'G\d{4}', kulcs.get('strong', '')):
        return 'a kulcsban nincs Strong-szám'
    tobbi = (cella, vers_strongok) if osztaly == 'kiesesjel' else ()
    baj = _ures_zarojel(kulcs, regi, uj, tanuk, nyers(kulcs['strong'])) if ok == 'ures_zarojel' else \
        _SZABALYOK[osztaly](kulcs, regi, uj, tanuk, *tobbi)
    return baj and '`%s`: %s' % (osztaly, baj)


def paratlan(s):
    """A párosítatlan zárójelek száma, a három fajta külön számolva."""
    ki = 0
    for nyit, zar in ('()', '[]', '<>'):
        nyitva = 0
        for c in s:
            if c == nyit:
                nyitva += 1
            elif c == zar and nyitva:
                nyitva -= 1
            elif c == zar:
                ki += 1
        ki += nyitva
    return ki


_KOVETKEZO = re.compile(r'(?:kk?(?:\.|(?=\)))|ff?(?![^\W\d_]))')                      # „10:25>k.”: a „következő vers” jele


def folytatas_jele(osztaly, szoveg, p):
    """Igaz, ha az árva „>” egy szám és a hozzá tartozó „k.”, „kk.”, „f”, „ff” közt áll: a törlése a jelet a számhoz adja vissza."""
    return osztaly == 'arva_jel' and szoveg[p - 1:p].isdigit() and bool(_KOVETKEZO.match(szoveg, p + 1))


def hely_baj(osztaly, szoveg, p, regi, uj):
    """A csere hibája a cella szövegében (`szoveg`: a csere előtt, `p`: a hely), vagy None."""
    elotte, utana = szoveg[:p], szoveg[p + len(regi):]
    if osztaly == 'arva_jel' and elotte.count('<') > elotte.count('>'):
        return 'a „>” nem árva: nyitó „<” áll előtte'
    if osztaly == 'zarojel' and paratlan(elotte + uj + utana) >= paratlan(szoveg):
        return 'a párosítatlan zárójelek száma nem csökken'
    if osztaly == 'ketseges_nev' and (_SZOFISTA_RX.search(elotte) or _MODERN_RX.match(utana) or re.search(r'E\. ?A\. ?$', elotte)):
        return 'a név itt Platón műve vagy modern szerző'
    return None
