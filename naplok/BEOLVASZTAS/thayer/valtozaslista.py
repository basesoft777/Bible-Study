#!/usr/bin/env python
"""241 KI23.4 előkészítés: a Thayer-javítás teljes, visszajátszható változáslistája, MÁSOLATON (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/valtozaslista.py [--ellenoriz] [--atmasol JEGYZETMAPPA]

`--atmasol`: egyszer, a jegyzetmappa `javaslat.tsv` és `mellek_hamis_elso_vers.tsv` fájljából `be_jelzo.tsv` és
`be_versszam.tsv` (a `csv_reszlet` és `csv_id` oszlop NÉLKÜL); ezután a szkript csak ezekből, a `be_kezi.tsv`-ből
(kézi felülbírálat) és a `vak/jelzo66_*.tsv`-ből olvas.
`--ellenoriz`: nem ír, a tárolt listákkal bájtra összevet (eltérés: 1).

A 66 javasolt pótlásból a vak ítéletben `nem_eldontheto` 6 nem pótlás, hanem „[…]” jel (`dontesre`); az `igazolt` 60
sora `irhato`, ha a tanúkapu átengedi. A glosszát változtató idézőjelcsere `nyitott` (kapitányi döntés, 2026-12-23).

`atemelt` (a szerkesztő, 2026-12-23): a két tanú nélkül maradó, ma élő javítás (a vak ítélet szerint, ld. `atemelt_dontes`)
és a „[…]” jel. Az (I) halmaz = `irhato` + `atemelt`. A kaput az `atemelt` sorok nem járják (a motoron próbamódban).

A cserék sorrendje egy magyar cellán: (1) a B78 sorai a tábla rendjében (a 151 elveszett elemnél pótlás vagy jelölés),
(2) a normalizáló négy lépése, de a tíz ismert és az újonnan talált hamis helyen csere nélkül, (3) a hivatkozás-javítás
(versszám, Filemon). Az angol táblán: 15 beszúrás, a 13 versszám, a Filemon és a 66+85 hely párja.
"""
import collections
import hashlib
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path[:0] = [ITT, os.path.join(GYOKER, 'naplok', 'THAYER_DONTESEK'), os.path.join(GYOKER, 'eszkozok'),
                os.path.join(GYOKER, 'eszkozok', 'beolvaszto'),
                os.path.join(GYOKER, 'archivum', 'thayer_normalizalo')]

import alaki_szabalyok as A  # noqa: E402
import beolvaszt as B  # noqa: E402
import thayer_proba as TP  # noqa: E402

TS = '2026-12-25'            # a sorok ideje
FEJ_TS = '2026-12-25'        # a fejlec ideje (uj alap)
SZKRIPT = 'naplok/BEOLVASZTAS/thayer/valtozaslista.py'
SZ_TABLA = 'adat/thayer_szakaszok.tsv'
F_TABLA = B.FORDITASOK
DARAB_OSZLOPOK = ('azon', 'par', 'nyelv', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'osztaly', 'alosztaly',
                  'eredet', 'tanuk', 'allapot', 'ok', 'cella_hash')

# (strong, szakasz, név, a környezet jele, a helyes részlet magyarázata, fajta)
HAMIS = (
    ('G4521', 'sz6', 'Sophocles', 'prof. Sophocles', 'ismert'),
    ('G3756', 'sz2', 'Sophocles', 'Hist. of Greek', 'ismert'),
    ('G2443', 'sz10', 'Sophocles', 'mint fent', 'ismert'),
    ('G2443', 'sz15', 'Sophocles', 'mint fent', 'ismert'),
    ('G2316', 'sz3', 'Homer', 'Homer. Theol.', 'ismert'),
    ('G2588', 'sz6', 'Homer', 'Homer. Theol.', 'ismert'),
    ('G2309', 'sz8', 'Xenophon', 'Lex. to Xenophon', 'ismert'),
    ('G1967', 'sz2', 'Aristotle', 'Index to Aristotle', 'ismert'),
    ('G5288', 'sz4', 'Demosthenes', 'Index graecit.', 'uj_talalat'),
    ('G1624', 'sz4', 'Sophocles', '222 a', 'uj_talalat (LSJ: Pl. Sph. 222a)'),
    ('G0823', 'sz2', 'Sophocles', '229 d', 'uj_talalat (LSJ: Pl. Sph. 229d)'),
)
AYIN = (('G1007', 'sz2'), ('G1048', 'sz2'))
# Platón, A szofista helyei (LSJ „Pl. Sph.”, ugyanazzal a lapszámmal): (strong, szakasz, a mai lap hibás részlete,
# a helyes részlet, LSJ-lapszám); csere nem készül
SOFISTA = (
    ('G1243', 'sz4', 'Platón, Szophoklész', 'Platón, A szofista', '267b'),
    ('G1365', 'sz2', 'Platón (Szophoklész),', 'Platón (A szofista),', '235a'),
    ('G1624', 'sz4', 'Platón, Szophoklész', 'Platón, A szofista', '222a'),
    ('G0823', 'sz2', 'Platón, Szophoklész ', 'Platón, A szofista, ', '229d'),
)

# a magyar (Károli) könyvrövidítés -> a Thayer angol forrásának alakja
EN_KONYV = {'Mt': 'Mat', 'Mk': 'Mar', 'Luk': 'Luk', 'Ján': 'Joh', 'ApCsel': 'Act', 'Róm': 'Rom', '1Kor': '1Co',
            '2Kor': '2Co', 'Gal': 'Gal', 'Ef': 'Eph', 'Fil': 'Phi', 'Kol': 'Col', '1Thessz': '1Th', '2Thessz': '2Th',
            '1Tim': '1Ti', '2Tim': '2Ti', 'Tit': 'Tit', 'Filem': 'Phm', 'Zsid': 'Heb', 'Jak': 'Jas', '1Pét': '1Pe',
            '2Pét': '2Pe', '1Ján': '1Jo', '2Ján': '2Jo', '3Ján': '3Jo', 'Júd': 'Jude', 'Jel': 'Rev'}


GLOSSZA_OK = 'kapitányi döntés 6.: név szerint kimarad, a glosszát változtatná'
ATEMELT_JEL = 'ATEMELT::'
MARADJANAK_OK = 'szerkesztői döntés 2026-12-23: Igen, maradjanak'
JEL_OK = 'szerkesztői döntés 2026-12-23: Igen, jó így'
JEL_MONDAT = 'A […] helyen a forrásszövegből kiesett egy igehely.'
IRT = ('irhato', 'atemelt')                     # az (I) halmaz
# (nyelv, osztály) -> átemelt osztálynév
ATEMELT_CSOPORT = {('hu', 'heber_sorrend'): 'szorend', ('hu', 'arva_jel'): 'arva_jel', ('hu', 'b78:zarojel'): 'zarojel',
                   ('hu', 'b78:heber_betu'): 'heber_betu', ('hu', 'b78:egyeb'): 'egyeb',
                   ('hu', 'ketseges_nev'): 'ketseges_nev', ('en', 'beszuras'): 'beszuras', ('hu', 'jel'): 'kiesesjel',
                   ('en', 'jel'): 'kiesesjel'}
RESZLEGESEN_ITELT = ('arva_jel', 'zarojel')     # nem minden soruk volt a vak mintában: a minta 98%-a a feltétel
SOFISTA_OK = 'szerkesztői döntés 2026-12-23: Igen, írjátok át'
# (strong, szakasz, a cella mai szövege, az új, LSJ-lapszám)
SOFISTA_CSERE = (
    ('G0823', 'sz2', 'Platón, Sophocles 229 d', 'Platón, A szofista 229 d', '229d'),
    ('G1243', 'sz4', 'Platón, Szophoklész, o. 267 b', 'Platón, A szofista, o. 267 b', '267b'),
    ('G1365', 'sz2', '(Platón (Sophocles)', '(Platón (A szofista)', '235a'),
    ('G1624', 'sz4', 'Platón, Sophocles, o. 222 a', 'Platón, A szofista, o. 222 a', '222a'),
)
# Latin műcímben álló név (nem a szerző maga): a név angol/latin alakja marad, a csere `nyitott`. A „Schol. ad X” (scholion az
# ókori szerzőhöz) nem műcím. Mérés: a 678 névalakcsere mind, a megelőző szavakkal (F241-KI23.4 javítókör, 2026-12-24).
_LATIN_MUCIM = re.compile(r'(?:\b(?:Quaest|jud|comp|[Ii]ndex(?: \w+)?|Lex|Digr|Observ\w*|Animadv\w*|Opusc)\.?|\bin N\. T\. ex) $')
LATIN_OK = 'kapitányi döntés 2026-12-24: latin műcím része, a név a cím nyelvén marad'
# A mai lapot javító F0.70 sor, amelynek helyére a lista „[…]” jelet nem írhat (nem igehely esett ki): a javítás átvétele
VESSZO_ATVETT = (('G2882', 'sz2', ', ;', ';'), ('G2899', 'sz2', ', ;', ';'))
VESSZO_OK = 'kapitányi döntés 2026-12-25: a ma élő F0.70 javítósor átvétele, csak a fölös vessző megy el'
# (strong, szakasz, a B78 hibás alakja) -> a helyes új alak, ahol a B78 javított alakja rossz
B78_FELULIRAS = {
    # a 3:13 másik számozás, nem tartomány (vak ítélet: thj-00960; LXX_OS/wisdom.tsv: az ἐπικατάρατος csak a 3:12-ben áll)
    ('G1944', 'sz2', '(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;'): '(Bölcs 3:12 (3:13); 14:8;'}
B78_VAK_ALAK = {('G1944', 'sz2', '(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;'): '(Bölcs 3:12–13; 14:8;'}      # a vak minta alakja
# (strong, az új héber szó) -> a szócikkben idézett vers két tanúja; a gépi keresés itt más szót (alakrokont) talált
HEBER_TANU = {
    ('G0133', '\u05d4\u05ea\u05d5\u05d3\u05d4'): 'TAHOT::3Móz 7:13::igazol::\u05ea\u05bc\u05d5\u05b9\u05d3\u05b8\u05d4 ;; MACULA_HEBER::3Móz 7:13::igazol::G0133',
    ('G5043', '\u05d4\u05e0\u05d1\u05d9\u05d0\u05d9\u05dd'): 'TAHOT::2Kir 2:3::igazol::\u05d4\u05b7 \u05e0\u05bc\u05b0\u05d1\u05b4\u05d9\u05d0\u05b4\u05a5\u05d9\u05dd',
    ('G3796', '\u05e2\u05e8\u05d1'): 'TAHOT::1Móz 24:11::igazol::H6153 ;; MACULA_HEBER::1Móz 24:11::igazol::H6153'}
URES_OK = 'kapitányi döntés 2026-12-25: a nyers forrásban is üres zárójel, látható jellel; a kiesett szövegre nincs tanú'
SZOKOZ_OK = 'kapitányi döntés 2026-12-24: a beszúrt szöveg elől a magyarban is hiányzik a szóköz'
# (strong, szakasz, a cella mai szövege, az új): a 15 beszúrás magyar párjai, ahol a fordítás a tapadt angolból készült
SZOKOZ_CSERE = (
    ('G1100', 'sz4', 'τῷ νοιλαλεῖν', 'τῷ νοι λαλεῖν'), ('G2675', 'sz5', 'αὐτῷ νοικτλ.', 'αὐτῷ νοι κτλ.'),
    ('G3536', 'sz2', '(ΝινευιΝινιος', '(Νινευι Νινιος'), ('G3563', 'sz4', 'eset νοινου,', 'eset νοι νου,'),
    ('G4404', 'sz2', '(WH πρωιπρώ', '(WH πρωι πρώ'), ('G4404', 'sz2', '(πρωισκοτίας', '(πρωι σκοτίας'),
    ('G4404', 'sz2', "λίαν πρωιβ'.", "λίαν πρωι β'."), ('G4404', 'sz2', 'ἀπό πρωιἕως', 'ἀπό πρωι ἕως'), ('G4407', 'sz2', '(πρωιὁ', '(πρωι ὁ'))
# a beszúrt szöveg belsejében tapadó írások (a forrástábla alakja -> szóközzel); a TAPADT_ALAK (atemelt_thayer.py) párja
BESZURAS_KOZ = {'G4404': (('πρωισκοτίας', 'πρωι σκοτίας'), ("πρωιβ'", "πρωι β'"), ('πρωιMat', 'πρωι Mat'), ('πρωιMar', 'πρωι Mar'), ('πρωιἕως', 'πρωι ἕως'))}
MERES_UT = 'naplok/BEOLVASZTAS/thayer/regi_proba_meres.tsv'
# a 14 beszúrásnál a nyers lexikon „<” jele mögötti sima szöveget a konverzió és a beszúrás is eldobta: 19 hely, név szerint nyitva
LEXIKON_HIANY_OK = 'a nyers lexikonban a „<” jel mögött még ez áll: „%s”; hiányzik az angolból és a magyarból is; új fordítás a kiadás utánra'
# Angol oldali elírás, amelyet a lista csak a magyarban javít (az angol szöveget a csereterv nem írja); név szerint nyitva
ANGOL_ELIRAS = dict(strong='G2671', szakasz='sz2', osztaly='angol_eliras', regi='Verfiuchung', uj='Verfluchung', nyelv='en',
                    allapot='nyitott', azon='ang-01',
                    ok='az angol szakaszban a német „Verfiuchung” elírás bent marad (a magyar javítva); angol csere a kiadás utánra')
# (strong, a megelőző szöveg vége, hányadik) -> miért félrevezető vagy csonka a hely enélkül
LEXIKON_HIANY_JELZES = {
    'G3536': 'FÉLREVEZETŐ: mintha Hérodotosz a „Νινευι Νινιος” szókapcsolatot írná',
    'G0846': 'FÉLREVEZETŐ: a zárójel és a határ eltűnt, a kifejezés az 1Kor 12:4-hez látszik tartozni',
    'G3563': 'FÉLREVEZETŐ: a νου, νώ korábbi alak, de a νοι mellett egyenrangúnak látszik'}
SORREND_VEGE = {'sofista': 1, 'beszuras_szokoz': 2, 'ures_zarojel': 3}     # a lista végén állnak: a korábbi `azon`-ok nem csúsznak
HAMIS_VERSSZAM_NYITOTT = ('G2007', 'G2409')     # kapitányi döntés 8.: név szerint nyitva marad
KOZVETLEN_OK = ('kapitányi döntés 2026-12-25 (DT1204 végleges alakja): a vak ítélő a normalizálónak előtorzított köztes alakot '
                'kapta, nem a véglegeset; közvetlen csere a mai cellából')
# (strong, szakasz, a cella mai szövege, a végleges alak, a TAHOT-vers, amelynek szórendje igazolja)
KOZVETLEN_CSERE = (
    ('G1188', 'sz2', 'יָשַׁב פְּ לִימִין', 'יָשַׁב לִימִין פְּ', '1Kir 2:19'),
    ('G4750', 'sz3', 'אֶל־פֶּה פֶּה דִּבֶּר', 'פֶּה אֶל־פֶּה דִּבֶּר', '4Móz 12:8'))
# az angol szakasz hasonló szórendje: csak név szerinti nyitott sor, csere nem készül
ANGOL_SZOREND = tuple(
    dict(strong=st, szakasz=sz, osztaly='angol_szorend', regi=regi, uj=uj, nyelv='en', allapot='nyitott', azon='ang-%02d' % n,
         ok='az angol szakasz héber szórendje ugyanaz a torz alak, mint a magyaré volt; csere nem készül (kapitányi döntés, 2026-12-25)')
    for n, (st, sz, regi, uj, _h) in enumerate(KOZVETLEN_CSERE, 2))


def alap_commit():
    """A lista alapja: az utolsó commit, amely a bemeneti táblák bármelyikét írta (a lista saját commitja nem számít)."""
    r = subprocess.run(['git', '-C', GYOKER, 'log', '-1', '--format=%H', '--', 'adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv',
                        'adat/thayer_*.tsv', 'konkordancia/*.tsv'],
                       capture_output=True, check=True)
    return r.stdout.decode('ascii').strip()


def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def tsv_olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x.rstrip('\r') for x in f.read().split('\n')]
    sorok = [x for x in sorok if x and not x.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, x.split('\t') + [''] * len(fej))) for x in sorok[1:]]


def tsv_bajt(scope, forras, oszlopok, sorok, szkript=SZKRIPT):
    fej = ['# GENERÁLT: %s — kézzel nem szerkesztendő' % szkript,
           '# scope=%s | alap=%s | forras=%s | ts=%s' % (scope, alap_commit(), forras, FEJ_TS),
           '\t'.join(oszlopok)]
    for r in sorok:
        v = [str(r.get(o, '')) for o in oszlopok]
        assert not any('\t' in x or '\n' in x or '\r' in x for x in v), r
        fej.append('\t'.join(v))
    return ''.join(x + '\n' for x in fej).encode('utf-8')


def atmasol(mappa):
    for forras, cel, kihagy in (('javaslat.tsv', 'be_jelzo.tsv', ('csv_reszlet', 'csv_id')),
                                ('mellek_hamis_elso_vers.tsv', 'be_versszam.tsv', ('csv_reszlet', 'csv_id'))):
        sorok = tsv_olvas(os.path.join(mappa, forras))
        with open(os.path.join(mappa, forras), encoding='utf-8') as f:
            fej = [x for x in f.read().split('\n') if x and not x.startswith('#')][0].rstrip('\r').split('\t')
        oszlopok = [o for o in fej if o not in kihagy]
        with open(os.path.join(ITT, cel), 'wb') as f:
            f.write(tsv_bajt('241 KI23.4 bemenet, egyszeri átmásolás', 'thayer_jelzo/%s (csv_reszlet, csv_id nélkül)' % forras,
                             oszlopok, sorok))
        print('%s: %d sor' % (cel, len(sorok)))


# ---------------------------------------------------------------------------
# hivatkozás-felismerő
# ---------------------------------------------------------------------------
def _konyvek():
    ki = {}
    for r in tsv_olvas(os.path.join(GYOKER, 'konkordancia', 'Konyv_normalizalo_tabla.tsv')):
        h = r['Magyar rövidítés']
        ki[h] = h
        for a in [r['STEPBible-rövidítés']] + r.get('Forrás-alakok', '').split(','):
            if a.strip():
                ki.setdefault(a.strip().replace(' ', ''), h)
    for h, e in EN_KONYV.items():
        ki.setdefault(e, h)
    for a, h in (('Ésa', 'Ézs'), ('Márk', 'Mk'), ('Mát', 'Mt'), ('Lk', 'Luk'), ('Jn', 'Ján')):
        ki.setdefault(a, h)
    return ki


KONYVEK = _konyvek()
_KONYV_RX = re.compile(r'(?<![\w.])((?:[1-4]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüű]{1,10})\.?\s?$')
_CV = re.compile(r'(?<![\d:])(\d{1,3}):(\d{1,3})(?![\d])')
_FOLYT_V = re.compile(r'\s*(?:[-–]\s*\d{1,3})?(?:ff|f|kk)?\s*,\s*(\d{1,3})(?![\d:])(?!\s*[A-Za-z][A-Za-z.]*\s*\d)')
_FOLYT_F = re.compile(r'\s*(?:[-–]\s*\d{1,3})?(?:ff|f|kk)?\s*;\s*(\d{1,3}):(\d{1,3})(?![\d:])')


def hivatkozasok(t):
    """[{konyv, f, v, kkezd, kveg, vveg, lanc}]: a könyvnévvel vagy az örökölt könyvvel álló fejezet:vers hivatkozások,
    a folytatásokkal együtt. `kkezd`/`kveg`: a lánc könyvnevének helye (None, ha örökölt)."""
    ki, poz, konyv, lanc = [], 0, '', 0
    while True:
        m = _CV.search(t, poz)
        if not m:
            return ki
        kk = kv = None
        k = _KONYV_RX.search(t[max(0, m.start() - 14):m.start()])
        if k:
            nev = k.group(1).replace(' ', '')
            if nev in KONYVEK:
                konyv = KONYVEK[nev]
                kk = max(0, m.start() - 14) + k.start(1)
                kv = kk + len(k.group(1))
        lanc += 1
        f = int(m.group(1))
        ki.append(dict(konyv=konyv, f=f, v=int(m.group(2)), kkezd=kk, kveg=kv, vkezd=m.start(2), vveg=m.end(2), lanc=lanc))
        q = m.end()
        while True:
            x = _FOLYT_V.match(t, q)
            if x:
                ki.append(dict(konyv=konyv, f=f, v=int(x.group(1)), kkezd=None, kveg=None, vkezd=x.start(1),
                               vveg=x.end(1), lanc=lanc))
            else:
                x = _FOLYT_F.match(t, q)
                if not x:
                    break
                f = int(x.group(1))
                ki.append(dict(konyv=konyv, f=f, v=int(x.group(2)), kkezd=None, kveg=None, vkezd=x.start(2),
                               vveg=x.end(2), lanc=lanc))
            q = x.end()
        poz = max(q, m.end())


def hiv_multi(t):
    return collections.Counter('%s %d:%d' % (h['konyv'] or '?', h['f'], h['v']) for h in hivatkozasok(t))


# ---------------------------------------------------------------------------
# karakteres cella-állapot (a sorok részhalmazának alkalmazásához)
# ---------------------------------------------------------------------------
class Cella:
    def __init__(self, szoveg):
        self.ch = list(szoveg)
        self.id = [('e', i) for i in range(len(szoveg))]

    def szoveg(self):
        return ''.join(self.ch)

    def csere(self, p, hossz, uj, azon):
        self.ch[p:p + hossz] = list(uj)
        self.id[p:p + hossz] = [(azon, i) for i in range(len(uj))]


def alkalmaz_reszhalmaz(eredeti, lista, kell):
    """`lista`: a cella összes cseréje sorban (mindegyik: p, regi, uj, sorszam). `kell(op)`: beírandó-e. -> (szöveg,
    {sorszam: (p, regi, uj)} a beírtakra, {sorszam} a függés miatt kimaradtakra)."""
    teljes, resz = Cella(eredeti), Cella(eredeti)
    beirt, fugg = {}, set()
    for op in lista:
        if not op['regi'] or op.get('allapot') == 'helyettesitett':
            continue
        p, hossz = op['p'], len(op['regi'])
        ids = teljes.id[p:p + hossz]
        if kell(op):
            s = resz.szoveg()
            q = resz.id.index(ids[0]) if ids[0] in resz.id else -1
            regi, uj, q2 = None, None, -1
            if q >= 0 and resz.id[q:q + hossz] == ids and s[q:q + hossz] == op['regi']:
                q2, regi, uj = q, op['regi'], op['uj']
            elif op['osztaly'] == 'alaki:idezojel' and q >= 0 and ids[-1] in resz.id:
                q1 = resz.id.index(ids[-1]) + 1
                for a, b, u in A.szerkesztesek('idezojel', s):
                    if (a, b) == (q, q1):
                        q2, regi, uj = a, s[a:b], u
            if regi is None:
                fugg.add(op['sorszam'])
            else:
                azon = op['sorszam']
                resz.csere(q2, len(regi), uj, azon)
                beirt[azon] = (q2, regi, uj)
        teljes.csere(p, hossz, op['uj'], op['sorszam'])
    return resz.szoveg(), beirt, fugg


# ---------------------------------------------------------------------------
# a teljes építés
# ---------------------------------------------------------------------------
class Epito:
    def __init__(self):
        import keszit as K
        self.K = K
        self.sj, self.tn = TP._lapgen(GYOKER)
        self.jav, self.b78nev = TP._b78(GYOKER, self.sj)
        self.tablak = B.Tablak(GYOKER)
        self.f, self.elo, _ = TP._szakaszok(self.tablak)
        self.sz = self.tablak.tabla(SZ_TABLA)
        self.jegyzek = B.Jegyzek.betolt(GYOKER)
        self.cellak = {}                 # (tabla, kulcs, mezo) -> {'eredeti':…, 'ops': [], 'strong', 'sz', 'sor'}
        self.sorszam = 0
        self.figy = collections.Counter()
        self.filemon_merleg = collections.defaultdict(collections.Counter)
        self.hamis_lista = []
        self.meres_heber = []

    # --- cella-kezelés ---------------------------------------------------
    def cella(self, tabla, kulcs, mezo, **adat):
        k = (tabla, kulcs, mezo)
        if k not in self.cellak:
            t = self.tablak.tabla(tabla)
            szoveg = t.cella(t.keres(kulcs), mezo)
            self.cellak[k] = dict(eredeti=szoveg, ops=[], most=szoveg, **adat)
        return self.cellak[k]

    def csere(self, c, tabla, kulcs, mezo, p, regi, uj, osztaly, eredet, alosztaly='', par='', tanuk='', proba='',
              allapot=None, ok=''):
        t = c['most']
        assert t[p:p + len(regi)] == regi and regi and regi != uj, (kulcs, p, regi[:60], uj[:60])
        pozik = B.elofordulasok(t, regi)
        self.sorszam += 1
        op = dict(sorszam=self.sorszam, tabla=tabla, kulcs=kulcs, mezo=mezo, p=p, regi=regi, uj=uj, osztaly=osztaly,
                  alosztaly=alosztaly, eredet=eredet, par=par, tanuk=tanuk, proba=proba, allapot=allapot, ok=ok,
                  nyelv='hu' if tabla == F_TABLA else 'en', elofordulas='%d/%d' % (pozik.index(p) + 1, len(pozik)),
                  elotte=t, strong=c['strong'], szakasz=c['sz'])
        c['ops'].append(op)
        c['most'] = t[:p] + uj + t[p + len(regi):]
        return op

    def helyorzo(self, tabla, kulcs, mezo, c, osztaly, eredet, par, ok):
        self.sorszam += 1
        c['ops'].append(dict(sorszam=self.sorszam, tabla=tabla, kulcs=kulcs, mezo=mezo, p=0, regi='', uj='',
                             osztaly=osztaly, alosztaly='', eredet=eredet, par=par, tanuk='', proba='',
                             allapot='nyitott', ok=ok, nyelv='en', elofordulas='', elotte=c['most'],
                             strong=c['strong'], szakasz=c['sz']))

    # --- tanúk -----------------------------------------------------------
    def vers_tanu(self, vers, strong):
        try:
            return [self.K.szo_tanu(self.K.TAGNT, 'TAGNT', vers, strong, 'igazol'),
                    self.K.szo_tanu(self.K.MACULA, 'MACULA_GOROG', vers, strong, 'igazol')]
        except AssertionError:
            return None

    def strong_van(self, vers, strong):
        return strong in self.K.TAGNT.strongok.get(vers, ()) or strong in self.K.MACULA.strongok.get(vers, ())

    # --- B78 ---------------------------------------------------------------
    def b78_osztaly(self, hibas, javitott, indok):
        pre = len(os.path.commonprefix([hibas, javitott]))
        suf = len(os.path.commonprefix([hibas[pre:][::-1], javitott[pre:][::-1]]))
        kulonb = hibas[pre:len(hibas) - suf] + javitott[pre:len(javitott) - suf]
        if kulonb and set(kulonb) <= set('()[]<> ') and set(kulonb) & set('()[]<>'):
            return 'b78:zarojel', ''
        if re.search('[\u0591-\u05f4]', hibas + javitott):
            if re.search('betűcsere|betű-OCR', indok):
                return 'b78:heber_betu', ''
            if re.search('sorrend|futam', indok):
                return 'b78:egyeb', 'heber_sorrend'
        if 'fordítása csonka' in indok:
            return 'b78:egyeb', 'mondatcsonk'
        if 'összetapadt' in indok:
            return 'b78:egyeb', 'tapadas'
        if 'páratlan zárójel' in indok or 'zárójel' in indok:
            return 'b78:egyeb', 'zarojel_szoveggel'
        if re.search('OCR|digitaliz', indok):
            return 'b78:egyeb', 'ocr'
        return 'b78:egyeb', 'forditas_vagy_iras'

    def heber_tanu(self, strong, regi, uj):
        """(tanuk, proba) a héber betűcseréhez: olyan vers, ahol a Macula héber szava az új szó, és ott a görög párja a
        szócikk Strongja; a TAHOT ugyanazon szavával (közös héber szöveg) és a Macula `gorog_strong`-jával (másik
        család)."""
        ujak = [w for w in B._heber_szavak(uj) if w not in B._heber_szavak(regi)]
        if len(ujak) != 1:
            return '', ''
        cel = B._massalhangzok(ujak[0])
        if (strong, cel) in HEBER_TANU:
            tanuk = HEBER_TANU[strong, cel]
            for nev, hely, _i, idezet in B.tanu_bont(tanuk):
                assert self.jegyzek.idezet_megvan(nev, hely, idezet), (strong, nev, hely)
            return tanuk, ''
        jg = self.jegyzek
        index, fejek = jg._tsv_index('MACULA_HEBER')
        th, th_fej = jg._tsv_index('TAHOT')
        if not hasattr(self, '_mh'):
            self._mh = collections.defaultdict(list)     # mássalhangzós szó -> [(hely, gorog_strong, szo)]
            for hely, sorok in index.items():
                for ut, s in sorok:
                    fej = fejek[ut]
                    m = s.rstrip('\r').split('\t')
                    d = dict(zip(fej, m))
                    self._mh[B._massalhangzok(d.get('szo', ''))].append((hely, d.get('gorog_strong', ''), d.get('szo', '')))
        jeloltek = sorted(x for x in self._mh.get(cel, ())
                          if x[0] and strong in {'G%04d' % int(n) for n in re.findall(r'G0*(\d+)', x[1])})
        for hely, gs, _szo in jeloltek:
            for ut, s in th.get(hely, ()):
                cellak_ = s.rstrip('\r').split('\t')
                j_ = th_fej[ut].index('Ragozott alak')
                alak = cellak_[j_] if len(cellak_) > j_ else ''
                if B._massalhangzok(alak) == cel:
                    tanuk = ['TAHOT::%s::igazol::%s' % (hely, alak), 'MACULA_HEBER::%s::igazol::%s' % (hely, gs)]
                    return ' ;; '.join(tanuk), 'hibas::%s::gepi' % hely
        # csak a közös héber szöveg: egy tanú
        for hely, _gs, szo in sorted(x for x in self._mh.get(cel, ()) if x[0]):
            return 'MACULA_HEBER::%s::igazol::%s' % (hely, szo), ''     # a szó ott áll; jelentését a javítókör soronként nézte
        return '', ''

    # --- magyar cellák ----------------------------------------------------
    def magyar(self):
        K, tn = self.K, self.tn
        elvesz = {}
        for r in self.elveszett:
            n = int(re.search(r'javitas\.tsv (\d+)\. sor', r['proveniencia'])[1])
            elvesz[n] = r
        javasolt = {int(r['b78_sor']): r for r in self.be_jelzo if r['dontes'] == 'javasolt'}
        self.javasolt = javasolt
        kezi = {}                        # B78 sor -> (tanuk, hely) a KI23.10 két tanús sorai
        for fnev in ('glossza', 'kotott_sorrend'):
            for r in tsv_olvas(os.path.join(GYOKER, 'naplok', 'THAYER_DONTESEK', fnev + '.tsv')):
                if r['dontes'] == 'csere' and not r['ok'].startswith('alaki'):
                    n = int(re.search(r'javitas\.tsv (\d+)\. sor', r['proveniencia'])[1])
                    kezi[n] = (r['tanuk'], B.tanu_bont(r['tanuk']), r['regi'], r['uj'], fnev)
        sorszam_b78 = {}
        for n, r in K.B78.items():
            sorszam_b78.setdefault((r[1], r[2]), []).append(n)
        self.hu = {}
        for i in self.elo:
            strong, sz, nyers = self.f.cella(i, 'strong'), self.f.cella(i, 'jelentes_szam'), self.f.cella(i, 'forditas_hu')
            kulcs = TP._kulcs(self.f, i)
            c = self.cella(F_TABLA, kulcs, 'forditas_hu', strong=strong, sz=sz)
            self.hu[strong, sz] = (kulcs, c)
            # 1. B78
            for n in sorszam_b78.get((strong, sz), []):
                r = K.B78[n]
                hibas, indok = r[3], r[6]
                javitott = B78_FELULIRAS.get((strong, sz, hibas), r[4])
                t = c['most']
                assert t.count(hibas) == 1, ('a hibas_alak nem egyszer áll (a pótlás megtörte?)', n, hibas, t.count(hibas))
                p = t.find(hibas)
                if (strong, sz, hibas, javitott) in VESSZO_ATVETT:
                    # a mai lapot javító F0.70 sor átvétele; a kiesett elem ettől még hiányzik (angol oldal: nyitott)
                    self.csere(c, F_TABLA, kulcs, 'forditas_hu', p, hibas, javitott, 'b78:egyeb', 'b78:%d' % n,
                               tanuk=ATEMELT_JEL + 'egyeb', allapot='atemelt', ok=VESSZO_OK)
                    c['ops'][-1]['b78'] = n
                    continue
                if n in elvesz:
                    m = re.search(r',(?: ?;)+', hibas)
                    darab = m.group().count(';')
                    if n in javasolt and n not in self.nem_dontheto:
                        assert darab == 1, n
                        uj = hibas[:m.start()] + ', %s;' % javasolt[n]['jelolt'] + hibas[m.end():]
                        osztaly = 'potlas'
                    else:
                        uj = hibas[:m.start()] + ',' + ' […];' * darab + hibas[m.end():]
                        osztaly = 'jel'
                    self.csere(c, F_TABLA, kulcs, 'forditas_hu', p, hibas, uj, osztaly, 'b78:%d jelzo' % n,
                               par='p%04d' % n)
                    c['ops'][-1]['b78'] = n
                    continue
                if javitott == hibas.replace(' [ET]', ''):
                    szerk = [(s, e) for s, e, _u in A.szerkesztesek('et_torles', t) if p <= s and e <= p + len(hibas)]
                    if len(szerk) == hibas.count('[ET]'):
                        eltol = 0
                        for s, e in szerk:
                            self.csere(c, F_TABLA, kulcs, 'forditas_hu', s - eltol, t[s:e], '', 'alaki:et_torles',
                                       'b78:%d' % n, tanuk=A.JEL + 'et_torles')
                            eltol += e - s
                        assert c['most'] == t[:p] + javitott + t[p + len(hibas):], n
                        continue
                    self.figy['ET-sor nem a szabály szerint'] += 1
                nev = TP._alaki_e(t, p, hibas, javitott)
                if nev:
                    self.csere(c, F_TABLA, kulcs, 'forditas_hu', p, hibas, javitott, 'alaki:' + nev, 'b78:%d' % n,
                               tanuk=A.JEL + nev)
                    continue
                osztaly, alo = self.b78_osztaly(hibas, javitott, indok)
                tanuk, proba = '', ''
                if n in kezi:
                    tanuk, tetelek, mregi, muj, tabla_nev = kezi[n]
                    if tabla_nev == 'kotott_sorrend':       # a sorrendfüggetlen (legrövidebb egyedi) alak
                        pre = len(os.path.commonprefix([hibas, javitott]))
                        veg = p + len(hibas) - len(os.path.commonprefix([hibas[pre:][::-1], javitott[pre:][::-1]]))
                        o = [x for x in B.elofordulasok(t, mregi) if x <= p + pre and x + len(mregi) >= veg]
                        assert len(o) == 1 and t[:o[0]] + muj + t[o[0] + len(mregi):] == t[:p] + javitott + t[p + len(hibas):], n
                        p, hibas, javitott = o[0], mregi, muj
                    hely = sorted({h for _n, h, _i, _q in tetelek if _n != 'LSJ'})
                    proba = 'hibas::%s::nem_keresheto: nem héber szó változik' % ('; '.join(hely))
                    if osztaly == 'b78:zarojel':    # a tétel csak a szó végződését mutatja, a zárójelet nem igazolja
                        tanuk, proba = '', ''
                elif osztaly == 'b78:heber_betu':
                    tanuk, proba = self.heber_tanu(strong, hibas, javitott)
                self.csere(c, F_TABLA, kulcs, 'forditas_hu', p, hibas, javitott, osztaly, 'b78:%d' % n, alosztaly=alo,
                           tanuk=tanuk, proba=proba)
            self.normalizal(c, kulcs, strong, sz)

    def normalizal(self, c, kulcs, strong, sz):
        tn = self.tn

        def cs(p, regi, uj, osztaly, eredet, **kw):
            return self.csere(c, F_TABLA, kulcs, 'forditas_hu', p, regi, uj, osztaly, eredet, **kw)
        # 2a. árva „>”
        t = c['most']
        cel = tn.szetesett_jel(t)
        ki, nyitott, torolni = 0, 0, []
        for i, ch in enumerate(t):
            if ch == '<':
                nyitott += 1
            elif ch == '>':
                elozo = t[i - 1] if i else ''
                if nyitott:
                    nyitott -= 1
                elif elozo and not elozo.isspace() and elozo not in '-=':
                    torolni.append(i)
        for k, i in enumerate(torolni):
            cs(i - k, '>', '', 'arva_jel', 'normalizalo:szetesett_jel')
        while True:
            sz_ = A.szerkesztesek('zarojel_szokoz', c['most'])
            if not sz_:
                break
            s, e, uj = sz_[0]
            cs(s, c['most'][s:e], uj, 'alaki:zarojel_szokoz', 'normalizalo:szetesett_jel', tanuk=A.JEL + 'zarojel_szokoz')
        assert c['most'] == cel, kulcs
        # 2b. névalak
        poz = 0
        while True:
            t = c['most']
            m = tn._NEV_RX.search(t, poz)
            if not m:
                break
            alaki = {(s, e) for s, e, _u in A.szerkesztesek('nevalak', t)}
            hamis = next((h for h in HAMIS if (h[0], h[1], h[2]) == (strong, sz, m.group(1))
                          and h[3] in t[max(0, m.start() - 18):m.end() + 18]), None)
            if hamis:
                self.hamis_lista.append(dict(
                    kulcs=kulcs, fajta=hamis[4], mai_lap=self._reszlet(t, m.start(), m.end(), tn.NEVALAKOK[m.group(1)]),
                    helyes=self._reszlet(t, m.start(), m.end(), m.group(1))))
                poz = m.end()
                continue
            uj = tn.NEVALAKOK[m.group(1)]
            if (m.start(), m.end()) in alaki:
                cs(m.start(), m.group(), uj, 'alaki:nevalak', 'normalizalo:nevalak', tanuk=A.JEL + 'nevalak')
            elif t[m.end():m.end() + 4] == '-tól':
                magyar = next(x for x in tn.NEVSOROK if m.group(1) in x[0])[2]
                self.hamis_lista.append(dict(
                    kulcs=kulcs, fajta='uj_talalat (ragozott alak)', mai_lap=self._reszlet(t, m.start(), m.end() + 4, uj + '-tól'),
                    helyes=self._reszlet(t, m.start(), m.end() + 4, magyar)))
                cs(m.start(), t[m.start():m.end() + 4], magyar, 'ketseges_nev', 'normalizalo:nevalak (rag)',
                   alosztaly='ragozott', allapot='dontesre',
                   ok='a lapgen „%s-tól” alakot ad; a helyes rag a névtáblából' % uj)
                uj = magyar
            else:
                cs(m.start(), m.group(), uj, 'ketseges_nev', 'normalizalo:nevalak')
            if _LATIN_MUCIM.search(t[:m.start()]):
                c['ops'][-1].update(allapot='nyitott', ok=LATIN_OK, _kezi=True)
                self.hamis_lista.append(dict(
                    kulcs=kulcs, fajta='uj_talalat (latin műcím)', mai_lap=self._reszlet(t, m.start(), m.end(), uj),
                    helyes=self._reszlet(t, m.start(), m.end(), m.group())))
            poz = m.start() + len(uj)
        # 2c. idézőjel (a héber betűs pár kimarad: az ayin átírásjele)
        elotte = c['most']
        while True:
            sz_ = A.szerkesztesek('idezojel', c['most'])
            if not sz_:
                break
            s, e, uj = sz_[0]
            cs(s, c['most'][s:e], uj, 'alaki:idezojel', 'normalizalo:idezojel', tanuk=A.JEL + 'idezojel')
        teljes = tn.idezojel(elotte)
        if teljes != c['most']:
            kulonb = sum(1 for a, b in zip(teljes, c['most']) if a != b)
            assert (strong, sz) in AYIN, (kulcs, kulonb)
            self.figy['ayin jel'] += kulonb
            for o, k in tn.idezojel_parok(elotte)[0]:
                if A._HEBER.search(elotte[o:k + 1]):
                    self.hamis_lista.append(dict(kulcs=kulcs, fajta='ismert', mai_lap=self._reszlet(
                        elotte, o, k + 1, tn.idezojel(elotte[o:k + 1])), helyes=self._reszlet(elotte, o, k + 1, elotte[o:k + 1])))
        # 2d. héber szórend
        delta = 0
        for s, e, uj in tn.heber_sorrend_szerkesztesek(c['most']):
            p = s + delta
            regi = c['most'][p:e + delta]
            if regi == uj:
                continue
            cs(p, regi, uj, 'heber_sorrend', 'normalizalo:heber_sorrend')
            delta += len(uj) - len(regi)

    @staticmethod
    def _reszlet(t, a, b, kozep):
        return (t[max(0, a - 50):a] + kozep + t[b:b + 40]).replace('\t', ' ')

    def sofista_helyek(self):
        """A `SOFISTA` négy helye a hamis listába (a korábbi HAMIS-bejegyzés helyére, ha volt)."""
        for strong, sz, hibas, helyes, lapszam in SOFISTA:
            kulcs, c = self.hu[strong, sz]
            hu = self.jav.javit('Thayer', strong, sz, c['eredeti'])
            lap = str(self.tn.normalizal(hu))
            a = lap.find(hibas)
            assert a >= 0, (strong, sz, hibas)
            uj = dict(kulcs=kulcs, fajta='uj_talalat (LSJ: Pl. Sph. %s)' % lapszam,
                      mai_lap=self._reszlet(lap, a, a + len(hibas), hibas),
                      helyes=self._reszlet(lap, a, a + len(hibas), helyes))
            regi = [i for i, h in enumerate(self.hamis_lista) if h['kulcs'] == kulcs and 'Pl. Sph' in h['fajta']]
            if regi:
                self.hamis_lista[regi[0]] = uj
            else:
                self.hamis_lista.append(uj)

    # --- kézi felülbírálat, vak ítélet, glosszaváltozás --------------------
    def nem_dontheto_betolt(self):
        """A 66 pótlás vak ítélete (`vak/jelzo66_valasz.tsv`, sorszám -> B78 a `vak/jelzo66_kulcs.tsv`-ből).
        -> {B78 sor: más jelöltek} a `nem_eldontheto` sorokra; a többi `igazolt`."""
        valasz = {r['sorszam']: r for r in tsv_olvas(os.path.join(ITT, 'vak', 'jelzo66_valasz.tsv'))}
        itelet = {int(r['b78_sor']): valasz[r['sorszam']]
                  for r in tsv_olvas(os.path.join(ITT, 'vak', 'jelzo66_kulcs.tsv'))}
        javasolt = {int(r['b78_sor']) for r in self.be_jelzo if r['dontes'] == 'javasolt'}
        assert set(itelet) == javasolt, 'a vak ítélet nem fedi a javasolt pótlásokat'
        ismeretlen = {v['itelet'] for v in itelet.values()} - {'igazolt', 'nem_eldontheto'}
        if ismeretlen:
            raise ValueError('ismeretlen vak ítélet: %r' % sorted(ismeretlen))
        return {n: v['mas_jelolt'] for n, v in itelet.items() if v['itelet'] == 'nem_eldontheto'}

    def kezi_felulbiralat(self):
        for r in tsv_olvas(os.path.join(ITT, 'be_kezi.tsv')):
            talalat = [op for c in self.cellak.values() for op in c['ops']
                       if (op['nyelv'], op['strong'], op['szakasz'], op['osztaly'], op['regi'])
                       == (r['nyelv'], r['strong'], r['szakasz'], r['osztaly'], r['regi'])]
            if len(talalat) != 1:
                raise ValueError('be_kezi.tsv: %d illeszkedő sor: %r' % (len(talalat), r))
            talalat[0].update(allapot=r['allapot'], ok=r['ok'], _kezi=True)

    def idezojel_glossza(self):
        """Az a cella, ahol a (II) végleges glossza az idézőjelcsere miatt tér el szóban a mai laptól (nem csak az
        idézőjel alakjában): ott az `alaki:idezojel` sorok `nyitott`."""
        glossza, _ = glossza_fuggveny(self)
        utvonal = {(self.sz.cella(i, 'strong'), 'sz' + self.sz.cella(i, 'sorszam')): self.sz.cella(i, 'utvonal')
                   for i in self.sz.adat_sorok()}
        self.glossza_szavas = []
        for (strong, sz), (_kulcs, c) in self.hu.items():
            ut = utvonal.get((strong, sz))
            idez = [o for o in c['ops'] if o['osztaly'] == 'alaki:idezojel']
            if ut is None or not idez:
                continue
            nyers = c['eredeti']
            hu = self.jav.javit('Thayer', strong, sz, nyers) if nyers else None
            mai_lap = glossza(strong, ut, self.tn.normalizal(hu) if hu else '', lap=True)
            g2 = glossza(strong, ut, alkalmaz_reszhalmaz(nyers, c['ops'], lambda o: True)[0])
            nelkul = glossza(strong, ut, alkalmaz_reszhalmaz(
                nyers, c['ops'], lambda o: o['osztaly'] != 'alaki:idezojel')[0])
            if szavak(g2) != szavak(mai_lap) and szavak(g2) != szavak(nelkul):
                self.glossza_szavas.append((strong, sz))
                for o in idez:
                    o['allapot'], o['ok'] = 'nyitott', GLOSSZA_OK

    # --- versszám és Filemon (magyar + angol) ------------------------------
    def en_cella(self, strong, sz):
        kulcs = 'strong=%s|sorszam=%s' % (strong, sz[2:])
        return kulcs, self.cella(SZ_TABLA, kulcs, 'szoveg', strong=strong, sz=sz)

    def proba_mert(self, regi_helyek, uj_helyek, strong):
        """A régi alak lefuttatott próbája: áll-e a címszó a régi versben (TAGNT, Macula). -> (helyek, eredmény, mit mért, forrás);
        a mérés a `regi_proba_meres.tsv`-be kerül, a csereterv arra hivatkozik (`proba_mezo`)."""
        regi_van = [h for h in regi_helyek if self.strong_van(h, strong)]
        uj_nincs = [h for h in uj_helyek if self.vers_tanu(h, strong) is None]
        return ('; '.join(regi_helyek), 'jo' if regi_van else 'nem_merheto' if uj_nincs else 'hibas',
                'a %s a régi igehelyen (%s) %s, az újon (%s) %s' % (
                    strong, ', '.join(regi_helyek), 'áll: ' + ', '.join(regi_van) if regi_van else 'sem a TAGNT, sem a Macula szerint nem áll',
                    ', '.join(uj_helyek), 'nem mindkét tanúnál áll' if uj_nincs else 'mindkettő szerint áll'),
                'konkordancia/TAGNT_kivonat.tsv, konkordancia/Macula_gorog.tsv')

    def proba_mezo(self):
        """A mért próbák (helyek, eredmény, …) a `regi_proba` mező alakjára: a mérési TSV sorára mutatnak. A sorkulcs az `azon`."""
        for op in self.operaciok():
            if isinstance(op['proba'], tuple):
                op['mert'] = op['proba']
                op['proba'] = '%s::%s::nem_keresheto: merve: %s#%s' % (
                    {'jo': 'jo', 'hibas': 'hibas', 'nem_merheto': 'nem_eldontheto'}[op['mert'][1]], op['mert'][0], MERES_UT, op['azon'])

    def versszam(self):
        sorok = [r for r in self.be_versszam if r['nalunk_szo'] == 'nem' and r['csv_szo'] == 'igen']
        assert len(sorok) == 13, len(sorok)
        en_index = collections.defaultdict(list)
        for i in self.sz.adat_sorok():
            en_index[self.sz.cella(i, 'strong')].append(('sz' + self.sz.cella(i, 'sorszam'), self.sz.cella(i, 'szoveg')))
        for r in sorok:
            strong = r['strong']
            konyv, resz = r['nalunk'].rsplit(' ', 1)
            fej = int(resz.split(':')[0])
            uj_vers = int(r['csv_vers'].rsplit(':', 1)[1])
            toredek = ' '.join(r['kornyezet'].split())
            szakaszok = [sz for sz, t in en_index[strong] if toredek[:30] in ' '.join(t.split())
                         or toredek[-30:] in ' '.join(t.split())]
            jeloltek = []
            for sz in (szakaszok or [sz for sz, _t in en_index[strong]]):
                if (strong, sz) not in self.hu:
                    continue
                t = self.hu[strong, sz][1]['most']
                for h in hivatkozasok(t):
                    if (h['konyv'], h['f'], h['v']) == (konyv, fej, 1):
                        jeloltek.append((sz, h))
            szakasz = sorted({s for s, _h in jeloltek})
            par = 'v%s' % strong
            if len(jeloltek) != 1:
                sz = (szakaszok or sorted(szakasz) or ['sz1'])[0]
                kulcs, c = self.hu[strong, sz]
                self.sorszam += 1
                c['ops'].append(dict(sorszam=self.sorszam, tabla=F_TABLA, kulcs=kulcs, mezo='forditas_hu', p=0, regi='',
                                     uj='', osztaly='versszam', alosztaly='', eredet='be_versszam', par=par, tanuk='',
                                     proba='', allapot='nyitott', nyelv='hu', elofordulas='', elotte=c['most'],
                                     ok='a magyarban %d „%s” hely (%s)' % (len(jeloltek), r['nalunk'], ', '.join(szakasz)),
                                     strong=strong, szakasz=sz))
                self.figy['versszam magyar nyitott'] += 1
                continue
            sz, h = jeloltek[0]
            kulcs, c = self.hu[strong, sz]
            regi_hely, uj_hely = '%s %d:1' % (konyv, fej), '%s %d:%d' % (konyv, fej, uj_vers)
            tanuk = self.vers_tanu(uj_hely, strong)
            okok = []
            if tanuk is None:
                okok.append('a szócikk szava nem áll mindkét tanúnál: %s' % uj_hely)
            if self.strong_van(regi_hely, strong):
                okok.append('a szócikk szava a régi versben (%s) is áll' % regi_hely)
            a = h['kkezd'] if h['kkezd'] is not None else h['vkezd']
            regi = c['most'][a:h['vveg']]
            uj = regi[:-1] + str(uj_vers)
            self.csere(c, F_TABLA, kulcs, 'forditas_hu', a, regi, uj, 'versszam', 'be_versszam %s' % r['nalunk'],
                       par=par, tanuk=' ;; '.join(tanuk or []), proba=self.proba_mert([regi_hely], [uj_hely], strong),
                       allapot='nyitott' if okok else None, ok='; '.join(okok))
            ekulcs, ec = self.en_cella(strong, sz)
            hits = [x for x in hivatkozasok(ec['most']) if (x['konyv'], x['f'], x['v']) == (konyv, fej, 1)]
            if len(hits) != 1:
                self.helyorzo(SZ_TABLA, ekulcs, 'szoveg', ec, 'versszam', 'be_versszam %s' % r['nalunk'], par,
                              'az angolban %d ilyen hely' % len(hits))
                continue
            x = hits[0]
            ea = x['kkezd'] if x['kkezd'] is not None else x['vkezd']
            eregi = ec['most'][ea:x['vveg']]
            self.csere(ec, SZ_TABLA, ekulcs, 'szoveg', ea, eregi, eregi[:-1] + str(uj_vers), 'versszam',
                       'be_versszam %s' % r['nalunk'], par=par, tanuk=' ;; '.join(tanuk or []),
                       proba=self.proba_mert([regi_hely], [uj_hely], strong),
                       allapot='nyitott' if okok else None, ok='; '.join(okok))

    def filemon(self):
        vj = tsv_olvas(os.path.join(GYOKER, 'adat', 'thayer_vers_jelentes.tsv'))
        csoport = collections.OrderedDict()
        for r in vj:
            if r['konyv'] in ('Fil', 'Filem') and r['fejezet'] == '1':
                csoport.setdefault((r['strong'], 'sz' + r['szakasz']), []).append(r)
        for (strong, sz), sorok in csoport.items():
            fsorok = [r for r in sorok if 'filemon_atkulcs' in r['proveniencia']]
            if not fsorok:
                continue
            for nyelv in ('hu', 'en'):
                if nyelv == 'hu':
                    if (strong, sz) not in self.hu:
                        self.filemon_merleg[nyelv]['nyitott'] += len(fsorok)
                        continue
                    kulcs, c = self.hu[strong, sz]
                    tabla, mezo, jo, uj_konyv = F_TABLA, 'forditas_hu', 'Filem', 'Filem'
                else:
                    kulcs, c = self.en_cella(strong, sz)
                    tabla, mezo, jo, uj_konyv = SZ_TABLA, 'szoveg', 'Phm', 'Phm'
                self._filemon_cella(c, tabla, kulcs, mezo, nyelv, strong, sz, sorok, uj_konyv)

    def _filemon_cella(self, c, tabla, kulcs, mezo, nyelv, strong, sz, sorok, uj_konyv):
        m = self.filemon_merleg[nyelv]
        t = c['most']
        osszes = [h for h in hivatkozasok(t) if h['konyv'] in ('Fil', 'Filem') and h['f'] == 1]
        allapotok = {}                  # lanc -> [(hivatkozás, filemon-e)]
        nyitott = collections.Counter()
        dontes = {}                     # id(hivatkozás) -> vj sorszám
        for v in sorted({int(r['vers']) for r in sorok}):
            vr = [r for r in sorok if int(r['vers']) == v]
            fil = [r for r in vr if 'filemon_atkulcs' in r['proveniencia']]
            if not fil:
                continue
            cand = [h for h in osszes if h['v'] == v]
            if len(cand) == len(vr):
                for h, r in zip(cand, vr):
                    if r in fil:
                        dontes[id(h)] = r
            elif len(fil) == len(vr) and 0 < len(cand) < len(vr):
                for h, r in zip(cand, fil):
                    dontes[id(h)] = r
                nyitott['kevesebb előfordulás, mint sor (%d/%d)' % (len(cand), len(vr))] += len(fil) - len(cand)
            else:
                nyitott['%d előfordulás, %d sor (%d Filemon)' % (len(cand), len(vr), len(fil))] += len(fil)
        lancok = collections.OrderedDict()
        for h in osszes:
            lancok.setdefault(h['lanc'], []).append(h)
        for lanc, hek in lancok.items():
            fil = [h for h in hek if id(h) in dontes]
            if not fil:
                continue
            van_konyv = next((h for h in hek if h['kkezd'] is not None), None)
            nevek = ', '.join('1:%d' % h['v'] for h in fil)
            if van_konyv is not None and t[van_konyv['kkezd']:van_konyv['kveg']] in ('Filem', 'Phm'):
                m['mar_jo'] += len(fil)
                continue
            elso = [h for h in hek if h is van_konyv]
            if van_konyv is None or len(fil) != len(hek):
                ok = 'a lánc vegyes (%s Filemon a %d tagú láncban)' % (nevek, len(hek)) if van_konyv is not None \
                    else 'a láncnak nincs saját könyvneve (%s)' % nevek
                nyitott[ok] += len(fil)
                continue
            h = van_konyv
            a = h['kkezd']
            regi = c['most'][a:h['vveg']]
            uj = uj_konyv + c['most'][h['kveg']:h['vveg']]
            okok, tanuk = [], []
            for x in fil:
                uj_hely, regi_hely = 'Filem 1:%d' % x['v'], 'Fil 1:%d' % x['v']
                tn_ = self.vers_tanu(uj_hely, strong)
                if tn_ is None:
                    okok.append('a szócikk szava nem áll mindkét tanúnál: %s' % uj_hely)
                if self.strong_van(regi_hely, strong):
                    okok.append('a szócikk szava a régi versben (%s) is áll' % regi_hely)
                tanuk = tanuk or (tn_ or [])
            eredet = 'vers_jelentes %s' % ','.join(dontes[id(x)]['sorszam'] for x in fil)
            self.csere(c, tabla, kulcs, mezo, a, regi, uj, 'filemon', eredet,
                       par='f%s-%s-%d' % (strong, sz, fil[0]['v']), tanuk=' ;; '.join(tanuk),
                       proba=self.proba_mert(['Fil 1:%d' % x['v'] for x in fil], ['Filem 1:%d' % x['v'] for x in fil], strong),
                       allapot='nyitott' if okok else None, ok='; '.join(okok))
            m['csere_hivatkozas'] += len(fil)
            # a lánc hosszabbodott: a többi lánc helyzete a `_CV` szerint újraszámolandó
            eltol = len(uj) - len(regi)
            for hk in osszes:
                if hk['lanc'] > lanc:
                    for o in ('kkezd', 'kveg', 'vkezd', 'vveg'):
                        if hk[o] is not None:
                            hk[o] += eltol
        for ok, db in nyitott.items():
            m['nyitott'] += db
            self.helyorzo(tabla, kulcs, mezo, c, 'filemon', 'vers_jelentes', 'f%s-%s' % (strong, sz), ok)
            c['ops'][-1]['nyelv'] = nyelv
            c['ops'][-1]['darab'] = db
        # a nem feldolgozott, már jó helyek (a magyarban/angolban eleve Filem/Phm)

    # --- angol beszúrás és az elveszett elem angol párja --------------------
    def beszuras(self):
        for r in tsv_olvas(os.path.join(GYOKER, 'adat', 'thayer_forras_javitas.tsv')):
            if r['allapot'] != 'javitva':
                continue
            kulcs, c = self.en_cella(r['strong'], 'sz' + r['sorszam'])
            t = c['most']
            p, elotte = int(r['sor_poz']), r['elotte']
            assert t[p - len(elotte):p] == elotte, r['strong']
            a = p - len(elotte)
            alak = r['javitott_alak']
            koz = ' ' if elotte[-1:].isalnum() and alak[:1].isalnum() else ''     # betűhöz tapadna
            szokozos = alak
            for tapadt, jo in BESZURAS_KOZ.get(r['strong'], ()):
                assert szokozos.count(tapadt) == 1, (r['strong'], tapadt)
                szokozos = szokozos.replace(tapadt, jo)
            op = self.csere(c, SZ_TABLA, kulcs, 'szoveg', a, elotte, elotte + koz + szokozos, 'beszuras',
                            'thayer_forras_javitas %s#%s' % (r['strong'], r['sorszam']))
            op['szokoz_nelkul'] = elotte + alak

    def angol_par(self):
        K = self.K
        hasznalt = {}
        for n in sorted(int(re.search(r'javitas\.tsv (\d+)\. sor', r['proveniencia'])[1]) for r in self.elveszett):
            r = K.B78[n]
            strong, sz = r[1], r[2]
            _k, p0 = K.nyers_hely(n)
            cella = K.CELLA[strong, sz]
            m = re.search(r',(?: ?;)+', r[3])
            p, q = p0 + m.start(), p0 + m.end()
            kulcs, c = self.en_cella(strong, sz)
            res = K.res_parosit(c['most'], cella, p, q)
            par = 'p%04d' % n
            potlas = n in self.javasolt and n not in self.nem_dontheto
            osztaly = 'potlas' if potlas else 'jel'
            if res is None or (kulcs, res[0]) in hasznalt:
                self.helyorzo(SZ_TABLA, kulcs, 'szoveg', c, osztaly, 'b78:%d jelzo' % n, par,
                              'az angol rés nem rendelhető egyértelműen' if res is None else
                              'ugyanarra az angol résre két magyar rés esik (B78 %d)' % hasznalt[kulcs, res[0]])
                c['ops'][-1]['b78'] = n
                continue
            hasznalt[kulcs, res[0]] = n
            s, e = res
            regi = c['most'][s:e]
            darab = regi.count(';')
            if potlas:
                hely = self.javasolt[n]['jelolt']
                konyv, cv = hely.rsplit(' ', 1)
                if darab != 1:
                    self.helyorzo(SZ_TABLA, kulcs, 'szoveg', c, osztaly, 'b78:%d jelzo' % n, par,
                                  'az angol résben %d pontosvessző' % darab)
                    c['ops'][-1]['b78'] = n
                    continue
                uj = ', %s %s;' % (EN_KONYV[konyv], cv)
            else:
                uj = ',' + ' […];' * darab
            self.csere(c, SZ_TABLA, kulcs, 'szoveg', s, regi, uj, osztaly, 'b78:%d jelzo' % n, par=par)
            c['ops'][-1]['b78'] = n

    # --- tanúk a pótlásra és a jelölésre, állapot ---------------------------
    def allapotok(self):
        el = {int(re.search(r'javitas\.tsv (\d+)\. sor', r['proveniencia'])[1]): r for r in self.elveszett}
        for c in self.cellak.values():
            for op in c['ops']:
                if op['osztaly'] == 'potlas' and op['regi']:
                    n = op['b78']
                    jelolt = self.javasolt[n]['jelolt']
                    tanuk = self.vers_tanu(jelolt, op['strong'])
                    op['tanuk'] = ' ;; '.join(tanuk or [])
                    ures = re.search(r',([^,;]*);', op['regi'])
                    assert ures and not ures[1].strip(), op['regi']
                    op['proba'] = (jelolt, 'hibas', 'a régi alakban a „,” és a „;” közt 0 betű áll: a hivatkozás hiányzik; az újban ott áll (%s), '
                                   'és a %s a versben mindkét tanú szerint áll' % (jelolt, op['strong']) if tanuk else
                                   'a hivatkozás hiányzik, de a javasolt versben a címszó nem áll mindkét tanúnál', op['tabla'])
                    if tanuk is None:
                        op['proba'] = (jelolt, 'nem_merheto') + op['proba'][2:]
                    if tanuk is None:
                        op['allapot'], op['ok'] = 'nyitott', 'a szócikk szava nem áll mindkét tanúnál: %s' % jelolt
                elif op['osztaly'] == 'jel' and op['regi']:
                    op['tanuk'] = el[op['b78']]['tanuk'].split(' ;; ')[-1]
                    mas = self.nem_dontheto.get(op['b78'])
                    op['allapot'] = 'dontesre'
                    op['ok'] = 'a látszó jelölés szövege a szerkesztőé (D62 5.)' if mas is None \
                        else 'nem dönthető el: %s' % mas

    def kapu(self):
        hely_tanu = {}
        for c in self.cellak.values():
            for op in c['ops']:
                if not op['regi']:
                    continue
                if op['osztaly'] == 'heber_sorrend':
                    op['tanuk'] = self.tahot_tanu(op)
                if op['allapot']:
                    continue
                r = self.sor(op, op['elotte'], op['p'], op['regi'], op['uj'])
                jo, ok = B.tanu_itelet(r, self.jegyzek, GYOKER)
                if jo:
                    baj = B.regi_proba_baj(r, self.jegyzek, op['elotte'], op['p']) \
                        if B.ALAKI.szabaly_neve(r['tanuk']) is None else None
                    if baj:
                        jo, ok = False, baj
                if jo and B.ALAKI.szabaly_neve(r['tanuk']) is not None and \
                        not A.szabaly_szerint(B.ALAKI.szabaly_neve(r['tanuk']), op['elotte'], op['p'], op['regi'], op['uj']):
                    jo, ok = False, 'alaki_nem_szabaly'
                op['allapot'] = 'irhato' if jo else 'nyitott'
                op['ok'] = '' if jo else ok[:200]
        # a magyar/angol pár egy állapotú: ha a magyar nem írható, az angol sem
        allas = {op['par']: op for c in self.cellak.values() for op in c['ops'] if op['par'] and op['nyelv'] == 'hu'}
        for c in self.cellak.values():
            for op in c['ops']:
                if op['nyelv'] == 'en' and op['par'] in allas and op['allapot'] == 'irhato' \
                        and allas[op['par']]['allapot'] != 'irhato':
                    op['allapot'], op['ok'] = 'nyitott', 'a magyar pár nem írható (%s)' % allas[op['par']]['ok'][:120]

    def sor(self, op, szoveg, p, regi, uj):
        pozik = B.elofordulasok(szoveg, regi)
        r = dict(tabla=op['tabla'], kulcs=op['kulcs'], mezo=op['mezo'], elofordulas='%d/%d' % (pozik.index(p) + 1, len(pozik)),
                 regi=regi, uj=uj, ok=op['osztaly'], tanuk=op['tanuk'], indok='241 KI23.4 előkészítés: %s' % op['eredet'],
                 proveniencia='scope=%s %s | forras=%s | ts=%s' % (op['strong'], op['szakasz'], SZKRIPT, TS),
                 _sor=op['sorszam'])
        if op['proba']:
            r['regi_proba'] = op['proba']
        return r

    # --- átemelt: a szerkesztő döntése -----------------------------------
    def vak_itelet(self):
        """{azon: 'uj' | 'regi' | 'egyforma' | 'nem_eldontheto'} a vak/ kulcsokból és a valasz_1..5 fájlokból."""
        import vak_kiertekel as VK
        ki = {}
        for kulcsfajl, reszek in (('kulcs.tsv', (1, 2, 3)), ('kulcs_teljes.tsv', (4, 5))):
            kulcs = {r['sorszam']: r for r in VK.olvas(os.path.join(VK.VAK, kulcsfajl))}
            valaszok = VK.valasz_olvas(reszek, kulcs)
            for sorsz, k in kulcs.items():
                assert k['azon'] not in ki, k['azon']
                ki[k['azon']] = (VK.itel(k, valaszok[sorsz], sorsz), k['osztaly'])
        return ki

    def atemelt_dontes(self):
        """A `nyitott` / `dontesre` sorok közül a szerkesztő döntése szerint megmaradók: `atemelt`."""
        ops = self.operaciok()
        itelet = self.vak_itelet()
        jelolt = [o for o in ops if (o['nyelv'], o['osztaly']) in ATEMELT_CSOPORT and o['regi']
                  and o['allapot'] in ('nyitott', 'dontesre')
                  and not (o.get('_kezi') and o['osztaly'] != 'ketseges_nev')]      # név szerint kivett sor nyitva marad
        csoport = collections.defaultdict(list)
        for o in jelolt:
            osztaly = ATEMELT_CSOPORT[o['nyelv'], o['osztaly']]
            v = itelet.get(o['azon'])
            if v is not None and osztaly != 'kiesesjel':
                assert v[1] == '%s:%s' % (o['nyelv'], o['osztaly']), (o['azon'], v)
            o['_vak'] = v[0] if v else None
            csoport[osztaly].append(o)
        self.csoport_minta = {}
        for osztaly, sorok in sorted(csoport.items()):
            if osztaly == 'kiesesjel':
                megy = sorok
            else:
                nem_itelt = [o for o in sorok if o['_vak'] is None]
                minta = [o for o in sorok if o['_vak'] is not None]
                jo = sum(o['_vak'] == 'uj' for o in minta)
                if nem_itelt:
                    assert osztaly in RESZLEGESEN_ITELT, (osztaly, len(nem_itelt))
                    assert minta and jo * 100 >= 98 * len(minta), (osztaly, jo, len(minta))
                self.csoport_minta[osztaly] = (jo, len(minta), len(sorok))
                megy = [o for o in sorok if o['_vak'] in ('uj', None)]
                for o in sorok:
                    if o['_vak'] not in ('uj', None):
                        ok = 'vak ítélet: %s, nem az új alak a jobb' % o['_vak']
                        o['ok'] = ok if not o['ok'].startswith('Platón') else '%s; %s' % (ok, o['ok'])
                        o['allapot'] = 'nyitott'
            for o in megy:
                o['tanuk'] = ' ;; '.join(x for x in (ATEMELT_JEL + osztaly, o['tanuk']) if x)
                if osztaly == 'kiesesjel':
                    o['ok'] = '%s; %s' % (o['ok'], JEL_OK) if o['ok'].startswith('nem dönthető el') else JEL_OK
                else:
                    o['ok'] = MARADJANAK_OK
                o['allapot'] = 'atemelt'

    def kapu_atemelt(self):
        """A tanúkapu ítélete az `atemelt` sorokra (mérés; a kapu ma elutasítja őket)."""
        ki = collections.Counter()
        for r in self.irhato_sorok:
            if r['tanuk'].startswith(ATEMELT_JEL):
                jo, ok = B.tanu_itelet(dict(r, lanc='thayer'), self.jegyzek, GYOKER)
                ki['elfogadva' if jo else B.okkod(ok.split(' (')[0])] += 1
        return ki

    def motoron(self):
        """A kötött sorrendben, másolaton: az `irhato` sorok a kapuval, az `atemelt` sorok próbamódban (kapu=False).
        -> (állapot, naplósorok, elutasítottak)."""
        allapot = B.Allapot(B.Tablak(GYOKER))
        uj_sorok, elut = [], []
        sorok = self.irhato_sorok
        a = 0
        while a < len(sorok):
            kapu = not sorok[a]['tanuk'].startswith(ATEMELT_JEL)
            b = a + 1
            while b < len(sorok) and (not sorok[b]['tanuk'].startswith(ATEMELT_JEL)) == kapu:
                b += 1
            # az elavulás-őr (cella_hash) a teljes fájlra szól: a szakaszos hívásban ki, a teljesre `hash_proba` méri
            u, e = B.cserek_alkalmazasa(allapot, sorok[a:b], 'proba', 1 + len(uj_sorok), self.jegyzek, kapu=kapu,
                                        elavulas=False)
            uj_sorok += u
            elut += e
            a = b
        return allapot, uj_sorok, elut

    def hash_proba(self):
        """A teljes fájl egyben, `cella_hash` elavulás-őrrel (kapu nélkül): [elutasított]."""
        _u, elut = B.cserek_alkalmazasa(B.Allapot(B.Tablak(GYOKER)), self.irhato_sorok, 'proba', 1, self.jegyzek,
                                        kapu=False)
        return elut

    # --- a négy Platón-hely (A szofista) ----------------------------------
    def sofista_atiras(self):
        """A szerkesztő, 2026-12-23: „Igen, írjátok át”. Magyar csere, `sofista`, `atemelt`; a sorok a meglévők után,
        a cella végén állnak (a meglévő `azon`-ok nem csúsznak). A G1365 `ketseges_nev` sora helyettesítve."""
        for strong, sz, regi, uj, lapszam in SOFISTA_CSERE:
            kulcs, c = self.hu[strong, sz]
            assert c['eredeti'].count(regi) == 1, (strong, sz, regi)
            helyett = [o for o in c['ops'] if o['osztaly'] == 'ketseges_nev' and o['regi'] in regi]
            assert len(helyett) == (strong == 'G1365'), (strong, helyett)
            for o in helyett:
                o['allapot'] = 'helyettesitett'
                o['ok'] = 'a `sofista` csere helyettesíti (%s)' % SOFISTA_OK
                c['most'] = alkalmaz_reszhalmaz(c['eredeti'], c['ops'], lambda _o: True)[0]
            assert c['most'].count(regi) == 1, (strong, sz, regi)
            lsj = self.lsj_tanu(strong, lapszam)
            self.csere(c, F_TABLA, kulcs, 'forditas_hu', c['most'].find(regi), regi, uj, 'sofista',
                       'sofista Pl. Sph. %s' % lapszam, tanuk=' ;; '.join(x for x in (ATEMELT_JEL + 'sofista', lsj) if x),
                       allapot='atemelt', ok=SOFISTA_OK)

    def szokoz_csere(self):
        """A 15 beszúrás hat magyar párja: a fordítás a tapadt angolból készült; `beszuras_szokoz`, a cella végén."""
        for strong, sz, regi, uj in SZOKOZ_CSERE:
            kulcs, c = self.hu[strong, sz]
            assert c['eredeti'].count(regi) == 1 and c['most'].count(regi) == 1, (strong, sz, regi)
            self.csere(c, F_TABLA, kulcs, 'forditas_hu', c['most'].find(regi), regi, uj, 'beszuras_szokoz',
                       'beszuras_szokoz %s#%s' % (strong, sz[2:]), tanuk=ATEMELT_JEL + 'egyeb', allapot='atemelt', ok=SZOKOZ_OK)

    def ures_zarojel(self):
        """A `be_ures_zarojel.tsv` 12 helye, magyar és angol: „()” -> „([…])” (`ures_zarojel`, `kiesesjel` osztály)."""
        for r in tsv_olvas(os.path.join(ITT, 'be_ures_zarojel.tsv')):
            strong, sz = r['strong'], r['szakasz']
            tanu = 'THAYER::%s::nem_dont::%s' % (strong, r['angol_regi'])
            assert self.jegyzek.idezet_megvan('THAYER', strong, r['angol_regi']), r
            for nyelv, regi in (('hu', r['magyar_regi']), ('en', r['angol_regi'])):
                kulcs, c = self.hu[strong, sz] if nyelv == 'hu' else self.en_cella(strong, sz)
                tabla, mezo = (F_TABLA, 'forditas_hu') if nyelv == 'hu' else (SZ_TABLA, 'szoveg')
                assert c['eredeti'].count(regi) == 1 and c['most'].count(regi) == 1, (nyelv, r)
                self.csere(c, tabla, kulcs, mezo, c['most'].find(regi), regi, regi[:-1] + '[…])', 'ures_zarojel',
                           'be_ures_zarojel', par='u%s%s' % (strong, regi.split(':')[1][:2]),
                           tanuk=ATEMELT_JEL + 'kiesesjel ;; ' + tanu, allapot='atemelt', ok=URES_OK)

    def kozvetlen_csere(self):
        """A `KOZVETLEN_CSERE` helyei: a köztes (B78) és a ráépülő héber szórendsor `helyettesitett`, helyettük egy csere a mai
        cella alakjából a véglegesbe; a sor a lista végén áll. A tanú a TAHOT teljes verse, amelyből a sorrend látszik."""
        self.tahot()
        for strong, sz, regi, uj, vers in KOZVETLEN_CSERE:
            kulcs, c = self.hu[strong, sz]
            assert c['eredeti'].count(regi) == 1, (strong, sz, regi)
            b78 = [o for o in c['ops'] if o['osztaly'] == 'b78:egyeb' and o['regi'] == regi]
            assert len(b78) == 1, (strong, sz, len(b78))
            kozbenso = [o for o in c['ops'] if o['osztaly'] == 'heber_sorrend' and o['regi'] == b78[0]['uj']]
            assert len(kozbenso) == 1 and kozbenso[0]['uj'] == uj, (strong, sz, [o['uj'] for o in kozbenso])
            for o in b78 + kozbenso:
                o['allapot'], o['ok'] = 'helyettesitett', KOZVETLEN_OK
            c['most'] = alkalmaz_reszhalmaz(c['eredeti'], c['ops'], lambda _o: True)[0]
            assert c['most'].count(regi) == 1, (strong, sz, regi)
            tanu = 'TAHOT::%s::igazol::%s' % (vers, self._tahot_vers[vers])
            op = self.csere(c, F_TABLA, kulcs, 'forditas_hu', c['most'].find(regi), regi, uj, 'b78:egyeb',
                            '%s kozvetlen' % b78[0]['eredet'], tanuk=ATEMELT_JEL + 'egyeb ;; ' + tanu, allapot='atemelt',
                            ok=KOZVETLEN_OK)
            op['_veg'] = 4

    def lsj_tanu(self, strong, lapszam):
        """Az LSJ saját tétele: a `strong` szócikke idézi a „Pl. Sph. <lapszám>” helyet (különben üres)."""
        idezet = 'Pl. Sph. %s' % lapszam.rstrip('ab')
        for hely in (strong, strong.replace('G0', 'G')):
            for i in (idezet + lapszam[-1], idezet + ' ' + lapszam[-1], idezet):
                if self.jegyzek.idezet_megvan('LSJ', hely, i):
                    return 'LSJ::%s::igazol::%s' % (hely, i)
        return ''

    def reszhalmaz_probaja(self):
        """Az (I) sorok a beolvasztó motorján, másolaton (`motoron`). A függő és az elutasított sor nyitott."""
        while True:
            self.irhato_sorok, rossz = [], {}
            for k, c in self.cellak.items():
                _s, beirt, fugg = alkalmaz_reszhalmaz(c['eredeti'], c['ops'], lambda o: o['allapot'] in IRT)
                for op in c['ops']:
                    if op['sorszam'] in fugg:
                        rossz[op['sorszam']] = 'fugg: egy nem írható, korábbi cserére épül'
                t = c['eredeti']
                for op in c['ops']:
                    if op['sorszam'] in beirt:
                        p, regi, uj = beirt[op['sorszam']]
                        r = self.sor(op, t, p, regi, uj)
                        if op['allapot'] == 'atemelt':
                            r['indok'] += ' | %s' % op['ok']
                        r['cella_hash'] = B.cella_hash(c['eredeti'])
                        self.irhato_sorok.append(r)
                        t = t[:p] + uj + t[p + len(regi):]
            if not rossz:
                allapot, uj_sorok, elut = self.motoron()
                for r, ok in elut:
                    rossz[r['_sor']] = 'a kapu a részlistán elutasítja: %s' % ok[:150]
                if not elut:
                    self.motor_allapot = allapot
                    self.motor_sorok = uj_sorok
                    return
            for c in self.cellak.values():
                for op in c['ops']:
                    if op['sorszam'] in rossz:
                        op['allapot'], op['ok'] = 'nyitott', rossz[op['sorszam']]

    def regi_jelek(self):
        """A „[…]” / „[...]” előfordulásai a MAI (a csere előtti) magyar Thayer-szövegben, a mai lapon és az angolban."""
        ki = {'magyar nyers': collections.Counter(), 'magyar lap': collections.Counter(),
              'angol szakasz': collections.Counter()}
        jel = re.compile(r'\[(?:…|\.\.\.)\]')
        f = self.tablak.tabla(F_TABLA)
        for i in f.adat_sorok():
            if f.cella(i, 'szotar') != 'Thayer':
                continue
            strong, sz, nyers = f.cella(i, 'strong'), f.cella(i, 'jelentes_szam'), f.cella(i, 'forditas_hu')
            n = len(jel.findall(nyers))
            if n:
                ki['magyar nyers'][strong] += n
            hu = self.jav.javit('Thayer', strong, sz, nyers) if nyers else None
            n = len(jel.findall(str(self.tn.normalizal(hu)))) if hu else 0
            if n:
                ki['magyar lap'][strong] += n
        t = self.tablak.tabla(SZ_TABLA)
        for i in t.adat_sorok():
            n = len(jel.findall(t.cella(i, 'szoveg')))
            if n:
                ki['angol szakasz'][t.cella(i, 'strong')] += n
        return ki

    # --- héber szórend: mérés ----------------------------------------------
    def tahot(self):
        if not hasattr(self, '_tahot'):
            index, fejek = self.jegyzek._tsv_index('TAHOT')
            versek, self._tahot_vers = collections.OrderedDict(), {}
            for hely, sorok in index.items():
                szavak = []
                for ut, s in sorok:
                    m = s.rstrip('\r').split('\t')
                    j = fejek[ut].index('Ragozott alak')
                    if len(m) > j:
                        szavak.append((B._massalhangzok(m[j]), m[j]))
                versek[hely] = [x for x in szavak if x[0]]
                self._tahot_vers[hely] = ' '.join(a for _w, a in szavak)
            self._tahot = versek
            self._tahot_nagy = '\n'.join(' %s |%s' % (' '.join(w for w, _a in v), h) for h, v in versek.items())
        return self._tahot

    @staticmethod
    def minta(massal):
        return re.compile('(?<= )' + ' ?'.join(map(re.escape, massal)) + '(?= )')

    def tahot_hol(self, szoveg, hely=None):
        """A szöveg héber egységei (maqqéf = szóköz) mássalhangzósan, TAHOT-szóhatárra igazítva: a hely versében, különben
        bárhol. -> a verskulcs vagy None."""
        massal = B._massalhangzok(szoveg.replace('\u05be', ' '))
        if not massal:
            return None
        v = self.tahot()
        rx = self.minta(massal)
        if hely:
            if hely in v and rx.search(' %s ' % ' '.join(w for w, _a in v[hely])):
                return hely
            return None
        m = rx.search(self._tahot_nagy)
        if m:
            sor_veg = self._tahot_nagy.find('\n', m.end())
            sor = self._tahot_nagy[m.end():sor_veg if sor_veg >= 0 else None]
            return sor.split('|', 1)[1]
        return None

    def idezett_osz(self, op):
        """A futam melletti (előtte/utána) idézett ószövetségi versek."""
        t = op['elotte']
        hiv = [h for h in hivatkozasok(t) if h['konyv'] and '%s %d:%d' % (h['konyv'], h['f'], h['v']) in self.tahot()]
        hiv.sort(key=lambda h: abs(h['vkezd'] - op['p']))
        return ['%s %d:%d' % (h['konyv'], h['f'], h['v']) for h in hiv[:2] if abs(h['vkezd'] - op['p']) <= 120]

    def tahot_tanu(self, op):
        """A teljes vers, amelyben az új sorrend szóról szóra, egész szavakkal áll: az idézett vers, különben az első ilyen. A
        `tahot_hol` a szóhatárt nem köti („בחר ב” ott a „ב חרבי”-ra is illik), ezért a tanúhoz ez a szigorúbb minta kell."""
        szavak = [w for w in (B._massalhangzok(x) for x in re.split('[ \u05be]', op['uj'])) if w]
        if not szavak:
            return ''
        rx = re.compile('(?<= )' + ' '.join(' ?'.join(map(re.escape, w)) for w in szavak) + '(?= )')
        v = self.tahot()
        for h in self.idezett_osz(op):
            if h in v and rx.search(' %s ' % ' '.join(w for w, _a in v[h])):
                return 'TAHOT::%s::igazol::%s' % (h, self._tahot_vers[h])
        m = rx.search(self._tahot_nagy)
        if not m:
            return ''
        veg = self._tahot_nagy.find('\n', m.end())
        hely = self._tahot_nagy[m.end():veg if veg >= 0 else None].split('|', 1)[1]
        return 'TAHOT::%s::igazol::%s' % (hely, self._tahot_vers[hely])        # a teljes vers: a sorrend csak ebből látszik

    def merj_heber(self):
        for c in self.cellak.values():
            for op in c['ops']:
                if op['osztaly'] != 'heber_sorrend':
                    continue
                helyek = self.idezett_osz(op)
                sor = dict(sorszam=op['sorszam'], kulcs=op['kulcs'], regi=op['regi'], uj=op['uj'],
                           idezett_vers='; '.join(helyek))
                for nev, szoveg in (('uj', op['uj']), ('regi', op['regi'])):
                    hol = next((h for h in helyek if self.tahot_hol(szoveg, h)), None)
                    sor[nev + '_vers'] = hol or self.tahot_hol(szoveg) or ''
                    sor[nev + '_melyik'] = 'idezett' if hol else ('barhol' if sor[nev + '_vers'] else '')
                u, r = bool(sor['uj_vers']), bool(sor['regi_vers'])
                sor['eredmeny'] = 'mindketto' if u and r else 'uj' if u else 'regi' if r else 'egyik_sem'
                # idézett versben elsőbbség
                if u and r and (sor['uj_melyik'] == 'idezett') != (sor['regi_melyik'] == 'idezett'):
                    sor['eredmeny'] = 'mindketto_de_idezett_%s' % ('uj' if sor['uj_melyik'] == 'idezett' else 'regi')
                self.meres_heber.append(sor)

    def epit(self):
        self.be_jelzo = tsv_olvas(os.path.join(ITT, 'be_jelzo.tsv'))
        self.be_versszam = tsv_olvas(os.path.join(ITT, 'be_versszam.tsv'))
        self.elveszett = self.K.elveszett_elem()[0]
        self.nem_dontheto = self.nem_dontheto_betolt()
        self.magyar()
        self.beszuras()
        self.angol_par()
        self.versszam()
        self.filemon()
        self.allapotok()
        self.proba_mezo()
        self.kapu()
        self.sofista_helyek()
        self.idezojel_glossza()
        self.kezi_felulbiralat()
        self.atemelt_dontes()
        self.kozvetlen_csere()
        self.sofista_atiras()
        self.szokoz_csere()
        self.ures_zarojel()
        self.reszhalmaz_probaja()
        self.merj_heber()
        return self

    # --- sorok és azonosítók -----------------------------------------------
    def glossza_minden(self, mezo):
        """(végleges glossza, mai lap glossza) párok, ahol eltérnek. `mezo`=None: minden sor, kivéve a glosszaváltozásos
        idézőjelcserét."""
        glossza, _ = glossza_fuggveny(self)
        utvonal = {(self.sz.cella(i, 'strong'), 'sz' + self.sz.cella(i, 'sorszam')): self.sz.cella(i, 'utvonal')
                   for i in self.sz.adat_sorok()}
        kell = (lambda o: o['allapot'] in IRT) if mezo == 'vegleges_I' else \
            (lambda o: o['ok'] != GLOSSZA_OK)
        ki = []
        for (strong, sz), (_kulcs, c) in self.hu.items():
            ut = utvonal.get((strong, sz))
            if ut is None:
                continue
            nyers = c['eredeti']
            hu = self.jav.javit('Thayer', strong, sz, nyers) if nyers else None
            mai = glossza(strong, ut, self.tn.normalizal(hu) if hu else '', lap=True)
            g = glossza(strong, ut, alkalmaz_reszhalmaz(nyers, c['ops'], kell)[0])
            if g != mai:
                ki.append((g, mai))
        return ki

    def operaciok(self):
        ki = [op for c in self.cellak.values() for op in c['ops']]
        ki.sort(key=lambda o: (o.get('_veg', SORREND_VEGE.get(o['osztaly'], 0)), o['nyelv'] != 'hu', o['tabla'], o['kulcs'], o['sorszam']))
        for i, op in enumerate(ki, 1):
            op['azon'] = 'thj-%05d' % i
        return ki

    def vegleges(self, kell=lambda o: True):
        """{(tabla, kulcs, mezo): végleges szöveg} a `kell` szerinti sorokkal."""
        return {k: alkalmaz_reszhalmaz(c['eredeti'], c['ops'], kell)[0] for k, c in self.cellak.items()}


# ---------------------------------------------------------------------------
# visszajátszás a listából
# ---------------------------------------------------------------------------
def visszajatszas(lista_sorok, gyoker=GYOKER):
    """A listából (nem üres `regi`) a táblák másolatán. -> {tabla: Tabla}."""
    tablak = B.Tablak(gyoker)
    for r in lista_sorok:
        if not r['regi'] or r.get('allapot') == 'helyettesitett':
            continue
        t = tablak.tabla(r['tabla'])
        i = t.keres(r['kulcs'])
        szoveg = t.cella(i, r['mezo'])
        k, n = map(int, r['elofordulas'].split('/'))
        pozik = B.elofordulasok(szoveg, r['regi'])
        if len(pozik) != n:
            raise ValueError('%s: a `regi` %d-szer áll, nem %d-szer' % (r['azon'], len(pozik), n))
        p = pozik[k - 1]
        t.ir(i, r['mezo'], szoveg[:p] + r['uj'] + szoveg[p + len(r['regi']):])
    return tablak


def listan_kivul(lista_sorok, vegleges_tablak, gyoker=GYOKER):
    """[leírás] a végleges tábla és a listával visszajátszott tábla eltérései, és a nem listázott, mégis változó
    cellák."""
    jatszott = visszajatszas(lista_sorok, gyoker)
    eredeti = B.Tablak(gyoker)
    kulcsok = {(r['tabla'], r['kulcs'], r['mezo']) for r in lista_sorok
               if r['regi'] and r.get('allapot') != 'helyettesitett'}
    hibak = []
    for nev in (F_TABLA, SZ_TABLA):
        a, b, e = jatszott.tabla(nev), vegleges_tablak.tabla(nev), eredeti.tabla(nev)
        if a.bajtok() != b.bajtok():
            hibak.append('%s: a listából visszajátszott tábla eltér a véglegestől' % nev)
        engedett = set()
        for tab, kulcs, mezo in kulcsok:
            if tab == nev:
                engedett.add((b.keres(kulcs), mezo))
        for i in b.adat_sorok():
            if b.sorok[i] != e.sorok[i]:
                m0, m1 = e._cellak(i), b._cellak(i)
                for j, (x, y) in enumerate(zip(m0, m1)):
                    if x != y and (i, b.fej[j]) not in engedett:
                        hibak.append('%s: a(z) %d. sor %s cellája listán kívül változott' % (nev, i + 1, b.fej[j]))
                if len(m0) != len(m1):
                    hibak.append('%s: a(z) %d. sor oszlopszáma változott' % (nev, i + 1))
        if len(e.sorok) != len(b.sorok):
            hibak.append('%s: a sorok száma változott' % nev)
    return hibak


# ---------------------------------------------------------------------------
# kimenetek
# ---------------------------------------------------------------------------
def jelek(s):
    ki = collections.Counter()
    ki['ET'] = s.count('[ET]')
    s = s.replace('[ET]', '')
    for ch in s:
        if ch.isalnum() or ch.isspace() or unicodedata.category(ch).startswith('M'):
            continue
        ki['zarojel' if ch in '()[]{}' else 'kacsacsor' if ch in '<>' else 'aposztrof' if ch in "'`’‘" else
           'vesszo' if ch == ',' else 'egyeb'] += 1
    return +ki


def _jelfajta(c):
    return c


_IDEZOJELEK = re.compile('[„"”“\'‘’`«»]')


def szavak(g):
    """A glossza szavai az idézőjel alakja nélkül."""
    return _IDEZOJELEK.sub('', g)


def glossza_fajta(uj, mai):
    """Az új glossza eltérése a mai lapétól: `csak jel` (csak írásjel), `új`, `eltűnt`, `rövidült`, `más`."""
    a, b = (re.sub(r'[\W_]+', ' ', x).strip() for x in (uj, mai))
    if a == b:
        return 'csak jel'
    if not b:
        return 'új'
    if not a:
        return 'eltűnt'
    return 'rövidült' if len(a) < len(b) and a in b else 'más'


def idezet_vegyes(e, kell):
    """Azok a magyar cellák, ahol van írandó idézőjelcsere (`kell`), és a végleges szövegben „…” mellett pár nélkül
    maradt '…' alakú jel is áll: ({páros maradt}, {páratlan (kétes) jel})."""
    paros, ketes = [], []
    for k, (_kulcs, c) in e.hu.items():
        if not any(o['osztaly'] == 'alaki:idezojel' and kell(o) for o in c['ops']):
            continue
        t = alkalmaz_reszhalmaz(c['eredeti'], c['ops'], kell)[0]
        if '„' not in t and '»' not in t:
            continue
        parok, maradt = e.tn.idezojel_parok(t)
        if parok:
            paros.append(k)
        if any(v == 'kétes' for v in maradt.values()):
            ketes.append(k)
    return paros, ketes


def glossza_fuggveny(e):
    import szotari_glossza as SG
    from lapgen.bemenet import gerinc
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver'))
    cimkek = {}
    for r in tsv_olvas(os.path.join(GYOKER, 'adat', 'szotar_szakasz_cimke.tsv')):
        if r['szotar'] == 'Thayer' and r['cimke_hu']:
            cimkek[r['strong'], r['szakasz']] = r['cimke_hu']

    def th_jel(ut, jel):
        if ut in ('fej', 'tagolatlan', 'cim', ''):
            return ''
        r = ut.split('/')
        elol = r[0] if r and r[0] != '-' else ''
        szam = '.'.join(x for x in r[1:] if x and x != '-')
        return ('%s %s' % (elol, szam)).strip()

    def glossza(strong, ut, hu, lap=False):
        if ut == 'fej':
            return SG.thayer_fej_glossza(hu) or ''
        jel = gerinc.szakasz_jel(ut) if lap else th_jel(ut, '')
        return SG.thayer_glossza(jel, cimkek.get((strong, ut), ''), hu) or ''
    return glossza, cimkek


def glossza_sorok(e, osztalyok_I, ops_allapot):
    glossza, cimkek = glossza_fuggveny(e)
    utvonal = {(e.sz.cella(i, 'strong'), 'sz' + e.sz.cella(i, 'sorszam')): e.sz.cella(i, 'utvonal') for i in e.sz.adat_sorok()}
    ki = []
    for (strong, sz), (kulcs, c) in e.hu.items():
        ut = utvonal.get((strong, sz))
        if ut is None:
            continue
        nyers = c['eredeti']
        hu = e.jav.javit('Thayer', strong, sz, nyers) if nyers else None
        lap_sz = e.tn.normalizal(hu) if hu else ''
        regi_o = glossza(strong, ut, nyers)
        regi_l = glossza(strong, ut, lap_sz, lap=True)
        sor = dict(kulcs=kulcs, utvonal=ut, mai_olvaso=regi_o, mai_lap=regi_l)
        elter = regi_o != regi_l
        for nev, kell in (('I', lambda o: o['allapot'] in IRT), ('II', lambda o: True)):
            uj = alkalmaz_reszhalmaz(nyers, c['ops'], kell)[0]
            g = glossza(strong, ut, uj)
            sor['vegleges_' + nev] = g
            if g != regi_o or g != regi_l:
                elter = True
            ok = []
            if g != regi_o:
                for cl in sorted({o['osztaly'] for o in c['ops'] if o['regi'] and kell(o)}):
                    masik = alkalmaz_reszhalmaz(nyers, c['ops'], lambda o, cl=cl: kell(o) and o['osztaly'] != cl)[0]
                    if glossza(strong, ut, masik) == regi_o:
                        ok.append(cl)
                sor['ok_' + nev] = ','.join(ok) if ok else 'tobb_osztaly_egyutt'
            elif g != regi_l:
                sor['ok_' + nev] = 'lapgen_ut (a végleges a mai olvasóval egyezik)'
        if elter:
            ki.append(sor)
    return ki


def nyers_beszuras_szocikkek():
    """[((strong, sorszám), a nyers Thayer.lexicon szócikke)] a 15 beszúrás szócikkeire."""
    import sqlite3
    ut = os.path.join(GYOKER, 'konkordancia', 'lexikonok_nyers', 'Thayer.lexicon').replace(os.sep, '/')
    kapcsolat = sqlite3.connect('file:%s?mode=ro' % ut, uri=True)
    try:
        lex = {'G%04d' % int(t[1:]): d for t, d in kapcsolat.execute('SELECT Topic, Definition FROM Lexicon') if re.fullmatch(r'G\d+', t)}
    finally:
        kapcsolat.close()
    return [((r['strong'], r['sorszam']), lex[r['strong']])
            for r in tsv_olvas(os.path.join(GYOKER, 'adat', 'thayer_forras_javitas.tsv'))]


def kimenetek(e):
    ops = e.operaciok()
    lista = []
    for op in ops:
        c = e.cellak[op['tabla'], op['kulcs'], op['mezo']]
        lista.append(dict(op, cella_hash=sha1(c['eredeti'])))
    ki = {}
    kk = '241 KI23.4 Thayer-javítás, másolaton'
    forras = 'adat/forditasok.tsv, thayer_szakaszok.tsv, thayer_forras_javitas.tsv, szotar_hu_javitas.tsv, thayer_vers_jelentes.tsv, naplok/THAYER_DONTESEK, be_jelzo.tsv, be_versszam.tsv, be_kezi.tsv, vak/jelzo66_valasz.tsv'
    ki['valtozaslista.tsv'] = tsv_bajt(kk, forras, DARAB_OSZLOPOK, lista)

    # a beolvasztó formátumában az `irhato` részlista
    osz = B.CSERE_OSZLOPOK + ('regi_proba', 'cella_hash')
    sorok = []
    for r in e.irhato_sorok:
        x = dict(r)
        x['regi_proba'] = r.get('regi_proba', '-') or '-'
        sorok.append(x)
    ki['irhato_csereterv.tsv'] = tsv_bajt(kk + ', írható és átemelt sorok (beolvasztó-formátum, a sorrend kötött; '
                                          'az ATEMELT:: sorokat a kapu elutasítja, amíg a napló lenyomata nincs az atemelt_naplok.tsv-ben)', forras, osz, sorok)

    ki['regi_proba_meres.tsv'] = tsv_bajt(
        kk + ', a nem héber cserék régi alakjának mért próbája', 'TAGNT_kivonat.tsv, Macula_gorog.tsv, a cellák szövege',
        ('sorkulcs', 'tabla', 'kulcs', 'mezo', 'regi', 'uj', 'mit_mert', 'eredmeny', 'proveniencia'),
        [dict(sorkulcs=o['azon'], tabla=o['tabla'], kulcs=o['kulcs'], mezo=o['mezo'], regi=o['regi'], uj=o['uj'], mit_mert=o['mert'][2],
              eredmeny=o['mert'][1], proveniencia='scope=%s %s | forras=%s | ts=%s' % (o['strong'], o['szakasz'], o['mert'][3], TS))
         for o in lista if o.get('mert') and o['regi']])
    ki['normalizalo_hamis.tsv'] = tsv_bajt(kk + ', a mai lapon hibás névalak és idézőjel', 'normalizalo hamis helyek',
                                           ('kulcs', 'fajta', 'mai_lap', 'helyes'), e.hamis_lista)

    # héber szórend
    m = collections.Counter(r['eredmeny'] for r in e.meres_heber)
    ki['heber_sorrend_meres.tsv'] = tsv_bajt(
        '%d héber futam' % len(e.meres_heber), 'konkordancia/TAHOT_kivonat.tsv (mássalhangzó, maqqéf = szóköz)',
        ('sorszam', 'kulcs', 'regi', 'uj', 'idezett_vers', 'uj_vers', 'uj_melyik', 'regi_vers', 'regi_melyik', 'eredmeny'),
        e.meres_heber)

    # kieső jelek
    jelsor, jelossz = [], collections.Counter()
    for op in lista:
        if not op['regi'] or op['allapot'] == 'helyettesitett':
            continue
        kies = jelek(op['regi']) - jelek(op['uj'])
        for fajta, db in sorted(kies.items()):
            jelsor.append(dict(azon=op['azon'], kulcs=op['kulcs'], nyelv=op['nyelv'], osztaly=op['osztaly'],
                               allapot=op['allapot'], jelfajta=fajta, db=db))
            jelossz[op['nyelv'], op['osztaly'], fajta] += db
    for (ny, osztaly, fajta), db in sorted(jelossz.items()):
        jelsor.append(dict(azon='ÖSSZ', nyelv=ny, osztaly=osztaly, jelfajta=fajta, db=db))
    e.jelossz = jelossz
    ki['kieso_jelek.tsv'] = tsv_bajt('cserénként és jelfajtánként; a végén összesítés', 'valtozaslista.tsv',
                                     ('azon', 'kulcs', 'nyelv', 'osztaly', 'allapot', 'jelfajta', 'db'), jelsor)

    # hivatkozások
    hsor = []
    e.hivossz = collections.Counter()
    for op in lista:
        if not op['regi'] or op['allapot'] == 'helyettesitett':
            continue
        t = op['elotte']
        utana = t[:op['p']] + op['uj'] + t[op['p'] + len(op['regi']):]
        a, b = hiv_multi(t), hiv_multi(utana)
        kies, uj = sorted((a - b).elements()), sorted((b - a).elements())
        for i in range(max(len(kies), len(uj))):
            x = kies[i] if i < len(kies) else ''
            y = uj[i] if i < len(uj) else ''
            fajta = 'megvaltozott' if x and y else 'kieso' if x else 'uj'
            hsor.append(dict(azon=op['azon'], kulcs=op['kulcs'], nyelv=op['nyelv'], osztaly=op['osztaly'],
                             fajta=fajta, regi_hivatkozas=x, uj_hivatkozas=y))
            e.hivossz[op['nyelv'], op['osztaly'], fajta] += 1
    ki['kieso_hivatkozasok.tsv'] = tsv_bajt('cellánként a hivatkozás-multihalmaz különbsége, a csere azonosítójával',
                                            'valtozaslista.tsv + Konyv_normalizalo_tabla.tsv',
                                            ('azon', 'kulcs', 'nyelv', 'osztaly', 'fajta', 'regi_hivatkozas',
                                             'uj_hivatkozas'), hsor)

    # elavuló hash
    valt = {k for k, c in e.cellak.items() if k[0] == SZ_TABLA and c['most'] != c['eredeti']}
    jel = {(e.sz.cella(i, 'strong'), e.sz.cella(i, 'sorszam')): (e.sz.cella(i, 'jel'), e.sz.cella(i, 'szoveg'))
           for i in e.sz.adat_sorok()}
    f = e.tablak.tabla(F_TABLA)
    by = collections.defaultdict(list)
    for i in f.adat_sorok():
        if f.cella(i, 'szotar') == 'Thayer':
            mm = re.match(r'sz(\d+)(~\d+)?$', f.cella(i, 'jelentes_szam'))
            if mm:
                by[f.cella(i, 'strong'), mm.group(1)].append(i)
    hashsor = []
    e.hashossz = collections.Counter()
    for k in sorted(valt):
        c = e.cellak[k]
        st, so = c['strong'], c['sz'][2:]
        j, _sz = jel[st, so]
        regi_s = sha1(' '.join(x for x in (j, c['eredeti']) if x))
        uj_s = sha1(' '.join(x for x in (j, c['most']) if x))
        for i in by[st, so]:
            h = f.cella(i, 'forras_hash')
            besz = c['eredeti']
            for o in c['ops']:
                if o['osztaly'] == 'beszuras':
                    besz = besz.replace(o['regi'], o['uj'], 1)
            kozn = c['most']
            for o in c['ops']:
                if o['osztaly'] == 'beszuras':
                    kozn = kozn.replace(o['uj'], o['szokoz_nelkul'], 1)
            hatas = 'nem_avul (már az új szöveg hash-e)' if h == uj_s else \
                'elavul (a mai hash a szóköz nélküli beszúrásé; a szóközös alak miatt új hash kell)' \
                if kozn != c['most'] and h == sha1(' '.join(x for x in (j, kozn) if x)) else \
                'motor_koveti (mai hash = régi szakasz SHA-1)' if h == regi_s else \
                'elavul (a mai hash a csak beszúrásos szövegé)' if h == sha1(' '.join(x for x in (j, besz) if x)) else \
                'elavul (egyiké sem)'
            e.hashossz[hatas] += 1
            hashsor.append(dict(strong=st, jelentes_szam=f.cella(i, 'jelentes_szam'), mezo=f.cella(i, 'mezo'),
                                allapot=f.cella(i, 'allapot'), mai_hash=h, regi_szakasz_sha1=regi_s,
                                uj_szakasz_sha1=uj_s, mai_hash_a_szakasz_sha1e='igen' if h == regi_s else 'nem', hatas=hatas))
    ki['elavulo_hash.tsv'] = tsv_bajt('%d változó angol szakasz fordítássorai' % len(valt), 'adat/forditasok.tsv',
                                      ('strong', 'jelentes_szam', 'mezo', 'allapot', 'mai_hash', 'regi_szakasz_sha1',
                                       'uj_szakasz_sha1', 'mai_hash_a_szakasz_sha1e', 'hatas'), hashsor)

    lexikon = []
    for (strong, sorszam), d in nyers_beszuras_szocikkek():
        for mm in re.finditer(r'<(?![/a-zA-Z])([^<]*)', d):
            elveszett = ' '.join(mm.group(1).split())
            jelzes = LEXIKON_HIANY_JELZES.get(strong, 'CSONKA: „λίαν πρωι β\'. ii., o. 292)” értelmetlen'
                                              if strong == 'G4404' and 'followed' in elveszett else '')
            lexikon.append(dict(strong=strong, szakasz='sz' + sorszam, osztaly='lexikon_hiany', regi='', uj='', nyelv='hu+en',
                                allapot='nyitott', azon='lex-%02d' % (len(lexikon) + 1),
                                ok=(jelzes + '; ' if jelzes else '') + LEXIKON_HIANY_OK % (elveszett or '(csak szóköz)')))
    assert len(lexikon) == 19, len(lexikon)
    lexikon.append(dict(ANGOL_ELIRAS))
    lexikon.extend(dict(x) for x in ANGOL_SZOREND)
    ki['nyitott_nev_szerint.tsv'] = tsv_bajt(
        'minden nem írható és nem átemelt sor', 'valtozaslista.tsv',
        ('strong', 'szakasz', 'osztaly', 'regi', 'uj', 'ok', 'nyelv', 'allapot', 'azon'),
        sorted([o for o in lista if o['allapot'] not in IRT + ('helyettesitett',)] + lexikon,
               key=lambda o: (o['strong'], int(o['szakasz'][2:].split('~')[0]), o['nyelv'], o['azon'])))

    ures = []
    joel = {(r['strong'], r['szakasz'], r['angol_regi']) for r in tsv_olvas(os.path.join(ITT, 'be_ures_zarojel.tsv'))}
    for i in e.sz.adat_sorok():
        t, strong, sz = e.sz.cella(i, 'szoveg'), e.sz.cella(i, 'strong'), 'sz' + e.sz.cella(i, 'sorszam')
        hu = e.hu[strong, sz][1]['eredeti'] if (strong, sz) in e.hu else ''
        for k, mm in enumerate(re.finditer(r'\(\s*\)', t), 1):
            if not any((strong, sz) == x[:2] and t[:mm.end()].endswith(x[2]) for x in joel):
                ures.append(dict(strong=strong, szakasz=sz, sorszam=k, kornyezet=' '.join(t[max(0, mm.start() - 40):mm.end() + 20].split()),
                                 magyarban=len(re.findall(r'\(\s*\)', hu))))
    ki['ures_zarojel_nyitott.tsv'] = tsv_bajt(
        '%d üres zárójel az angol szakaszokban, a 12 jóeli helyen kívül; név szerint nyitva a kiadás utánra (kapitányi döntés, 2026-12-25)'
        % len(ures), 'adat/thayer_szakaszok.tsv, adat/forditasok.tsv', ('strong', 'szakasz', 'sorszam', 'kornyezet', 'magyarban'), ures)

    jm = collections.OrderedDict()
    for o in sorted((o for o in lista if o['nyelv'] == 'hu' and o['osztaly'] == 'jel' and o['allapot'] == 'atemelt'),
                    key=lambda o: (o['strong'], int(o['szakasz'][2:].split('~')[0]))):
        x = jm.setdefault(o['strong'], dict(strong=o['strong'], szakaszok=[], db=0))
        if o['szakasz'] not in x['szakaszok']:
            x['szakaszok'].append(o['szakasz'])
        x['db'] += o['uj'].count('[…]') - o['regi'].count('[…]')
    e.jel_szocikk = jm
    ki['jel_magyarazat.tsv'] = tsv_bajt(
        '%d szócikk, %d jel' % (len(jm), sum(x['db'] for x in jm.values())), 'valtozaslista.tsv (hu, osztaly=jel)',
        ('strong', 'szakaszok', 'jelek_szama', 'mondat'),
        [dict(strong=x['strong'], szakaszok=', '.join(x['szakaszok']), jelek_szama=x['db'], mondat=JEL_MONDAT)
         for x in jm.values()])

    gl = glossza_sorok(e, None, None)
    e.glossza = gl
    ki['glossza_valtozas.tsv'] = tsv_bajt('eltérő glosszák szakaszonként (I = írható + átemelt, II = minden sor)',
                                          'szotari_glossza.thayer_glossza / thayer_fej_glossza, szotar_szakasz_cimke',
                                          ('kulcs', 'utvonal', 'mai_olvaso', 'mai_lap', 'vegleges_I', 'ok_I',
                                           'vegleges_II', 'ok_II'), gl)
    ki['osszesito.tsv'] = tsv_bajt('mérőszámok', 'e szkript (lásd a többi listát)', ('meroszam', 'vart', 'mert', 'ok'),
                                   osszesito(e, lista, m))
    e.lista = lista
    return ki


def osszesito(e, lista, mh):
    sorok = []

    def s(meroszam, vart, mert, ok=''):
        sorok.append(dict(meroszam=meroszam, vart=vart, mert=mert, ok=ok))
    s('beszúrás (angol)', 15, sum(1 for o in lista if o['osztaly'] == 'beszuras'))
    b78 = collections.Counter()
    for o in lista:
        if o['nyelv'] == 'hu' and o['eredet'].startswith('b78:'):
            b78[o['eredet'].split()[0]] += 0
    nk = {}
    for o in lista:
        if o['nyelv'] == 'hu' and o['eredet'].startswith('b78:'):
            nk.setdefault(o['eredet'].split()[0], o['osztaly'])
    osz = collections.Counter(nk.values())
    s('B78 sor összesen', 708, len(nk), 'a [ET]-törlő sor több csere is lehet')
    for k, v in sorted(osz.items()):
        s('B78 sor, osztály %s' % k, '', v)
    for (ny, k), v in sorted(collections.Counter((o['nyelv'], o['osztaly']) for o in lista).items()):
        s('csere %s, osztály %s' % (ny, k), '', v)
    for (ny, k, a), v in sorted(collections.Counter((o['nyelv'], o['osztaly'], o['allapot']) for o in lista).items()):
        s('állapot %s %s %s' % (ny, k, a), '', v)
    for (a, ok), v in sorted(collections.Counter(
            (o['allapot'], B.okkod(o['ok'].split(' (')[0]) if o['allapot'] == 'nyitott' else '') for o in lista
            if o['allapot'] == 'nyitott').items()):
        s('nyitott okkód %s' % ok, '', v)

    # a mai lap cseréi
    cserek, proba = [], collections.Counter()
    for i in e.elo:
        strong, sz, nyers = e.f.cella(i, 'strong'), e.f.cella(i, 'jelentes_szam'), e.f.cella(i, 'forditas_hu')
        hu = e.jav.javit('Thayer', strong, sz, nyers) if nyers else None
        lap = str(e.tn.normalizal(hu)) if hu else (hu or '')
        if lap != nyers:
            proba['elter'] += 1
            cserek.extend(TP._cserek(TP._kulcs(e.f, i), nyers, e.b78nev.get(('Thayer', strong, sz), []), e.tn))
    s('szakasz, ahol a lap eltér az olvasótól (ma)', 1932, proba['elter'])
    s('a lap mai cseréi (thayer_proba._cserek)', 3866, len(cserek))
    bontas = collections.Counter()
    for i in e.elo:
        strong, sz, nyers = e.f.cella(i, 'strong'), e.f.cella(i, 'jelentes_szam'), e.f.cella(i, 'forditas_hu')
        t = nyers
        for h, j, _a in e.b78nev.get(('Thayer', strong, sz), []):
            bontas['B78'] += 1
            t = t.replace(h, j, 1)
        j1 = e.tn.szetesett_jel(t)
        j2 = e.tn.nevalak(j1)
        bontas['nevalak'] += len(A.szerkesztesek('nevalak', j1))
        bontas['ketseges_nev'] += len(list(e.tn._NEV_RX.finditer(j1))) - len(A.szerkesztesek('nevalak', j1))
        al = sum(1 for a, b, u in A.szerkesztesek('idezojel', j2) for x, y in zip(j2[a:b], u) if x != y)
        bontas['idezojel (jel)'] += al
        bontas['idezojel héber betűs pár (jel)'] += sum(1 for x, y in zip(j2, e.tn.idezojel(j2)) if x != y) - al
        bontas['zarojel_szokoz (jel)'] += 2 * len(A.szerkesztesek('zarojel_szokoz', t))
        bontas['arva_jel'] += t.count('>') - j1.count('>')
        bontas['heber_sorrend'] += len(e.tn.heber_sorrend_szerkesztesek(e.tn.idezojel(j2)))
    for k, v in sorted(bontas.items()):
        s('a lap cseréi, bontás: %s' % k, {'B78': 708, 'idezojel (jel)': 1798, 'nevalak': 637, 'zarojel_szokoz (jel)': 8,
                                             'arva_jel': 342, 'heber_sorrend': 316, 'ketseges_nev': 53,
                                             'idezojel héber betűs pár (jel)': 4}[k], v)
    s('a lap cseréi, bontás összege', 3866, sum(bontas.values()))

    for ny in ('hu', 'en'):
        m = e.filemon_merleg[ny]
        osszes = m['csere_hivatkozas'] + m['nyitott'] + m['mar_jo']
        s('Filemon-hivatkozás %s: összesen (vers_jelentes sor)' % ny, 134, osszes)
        for k in ('csere_hivatkozas', 'mar_jo', 'nyitott'):
            s('Filemon %s: %s' % (ny, k), '', m[k])
    s('elveszett elem (B78)', 151, len(e.elveszett))
    s('pótlás (igazolt), magyar', 60, sum(1 for o in lista if o['nyelv'] == 'hu' and o['osztaly'] == 'potlas'),
      '66 javasoltból 6 nem dönthető el')
    s('jelölés […], magyar', 91, sum(1 for o in lista if o['nyelv'] == 'hu' and o['osztaly'] == 'jel'),
      '85 + 6 nem dönthető el')
    for osztaly in ('potlas', 'jel'):
        s('angol pár, %s' % osztaly, '', sum(1 for o in lista if o['nyelv'] == 'en' and o['osztaly'] == osztaly and o['regi']))
        s('angol pár nélkül, %s' % osztaly, '', sum(1 for o in lista if o['nyelv'] == 'en' and o['osztaly'] == osztaly and not o['regi']))
    v = [r for r in e.be_versszam if r['nalunk_szo'] == 'nem' and r['csv_szo'] == 'igen']
    s('hamis :1 versszám (javítandó)', 13, len(v))
    s('hamis :1, nyitott a 15-ből', 2, len(e.be_versszam) - len(v))
    for st in HAMIS_VERSSZAM_NYITOTT:
        r = next(r for r in e.be_versszam if r['strong'] == st)
        assert r not in v, st
        ok = 'a szócikk szava egyik versben sem áll' if (r['nalunk_szo'], r['csv_szo']) == ('nem', 'nem') \
            else 'a szócikk szava a nálunk álló versben (%s) is áll, a javasoltban (%s) is' % (r['nalunk'], r['csv_vers'])
        s('versszám %s: %s (javasolt: %s)' % (st, r['nalunk'], r['csv_vers']), '', 'nyitott',
          'kapitányi döntés 8.: név szerint nyitva; %s; nem dönthető el' % ok)
    for ny in ('hu', 'en'):
        s('versszám-csere %s' % ny, 13, sum(1 for o in lista if o['nyelv'] == ny and o['osztaly'] == 'versszam' and o['regi']))
    ism = [h for h in e.hamis_lista if h['fajta'] == 'ismert']
    s('ismert hamis hely (8 név + 2 ayin)', 10, len(ism))
    s('újonnan talált hamis hely', '', len(e.hamis_lista) - len(ism))

    # héber szórend
    for k in ('uj', 'regi', 'mindketto', 'mindketto_de_idezett_uj', 'mindketto_de_idezett_regi', 'egyik_sem'):
        s('héber futam: %s áll a TAHOT-ban' % k, '', mh[k])
    osszes = sum(mh.values())
    uj = mh['uj'] + mh['mindketto_de_idezett_uj']
    regi = mh['regi'] + mh['mindketto_de_idezett_regi']
    s('héber futam: összes', 316, osszes)
    s('módszer aránya, eldönthető futamokon (új/(új+régi))', '>= 98%', '%.1f%% (%d/%d)' % (100.0 * uj / max(1, uj + regi), uj, uj + regi))
    s('módszer aránya a teljes anyagon (új/összes)', '>= 98%', '%.1f%% (%d/%d)' % (100.0 * uj / max(1, osszes), uj, osszes),
      'a „mindkettő” és az „egyik sem” nem igazol sorrendet')
    idz = sum(1 for r in e.meres_heber if r['uj_melyik'] == 'idezett')
    s('héber futam: az új sorrend az idézett versben áll', '', idz)

    # eltérés a lap mai szövegétől
    for nev, kell in (('I (írható + átemelt)', lambda o: o['allapot'] in IRT), ('II (minden sor)', lambda o: True)):
        db, okok = 0, collections.Counter()
        for (strong, sz), (kulcs, c) in e.hu.items():
            nyers = c['eredeti']
            hu = e.jav.javit('Thayer', strong, sz, nyers) if nyers else None
            lap = str(e.tn.normalizal(hu)) if hu else (hu or '')
            uj_sz = alkalmaz_reszhalmaz(nyers, c['ops'], kell)[0]
            if uj_sz != lap:
                db += 1
                ok = set()
                for o in c['ops']:
                    if not o['regi']:
                        continue
                    if not kell(o):
                        ok.add('nem_irt:' + o['osztaly'])
                    elif o['osztaly'] in ('potlas', 'jel', 'versszam', 'filemon'):
                        ok.add('lapon_tul:' + o['osztaly'])
                if any(h['kulcs'] == kulcs for h in e.hamis_lista):
                    ok.add('hamis_hely')
                okok['+'.join(sorted(ok)) or 'egyeb'] += 1
        s('szakasz, amely eltér a lap mai szövegétől (%s)' % nev, '', db)
        egy = collections.Counter()
        for k, n in okok.items():
            for r in k.split('+'):
                egy[r] += n
        for k, n in sorted(egy.items()):
            s('  ok (%s): %s' % (nev, k), '', n, 'egy szakaszon több ok is lehet')

    jel = collections.Counter()
    for (ny, _o, fajta), v_ in e.jelossz.items():
        jel[ny, fajta] += v_
    for (ny, fajta), v_ in sorted(jel.items()):
        s('kieső jel %s: %s' % (ny, fajta), '', v_)
    h = collections.Counter()
    for (ny, _o, fajta), v_ in e.hivossz.items():
        h[ny, fajta] += v_
    for (ny, fajta), v_ in sorted(h.items()):
        s('hivatkozás %s: %s' % (ny, fajta), '', v_)
    for k, v_ in sorted(e.hashossz.items()):
        s('forditasok sor, hash: %s' % k, '', v_)
    for nev in ('I', 'II'):
        s('glossza eltérő a mai olvasótól (%s)' % nev, '', sum(1 for g in e.glossza if g['vegleges_' + nev] != g['mai_olvaso']))
        s('glossza eltérő a mai laptól (%s)' % nev, '', sum(1 for g in e.glossza if g['vegleges_' + nev] != g['mai_lap']))
    s('glossza: eltérő szakasz (a listában)', '', len(e.glossza))
    s('idézőjel: glosszaváltozás miatt `nyitott` cella', '', len(e.glossza_szavas),
      '%d csere' % sum(1 for o in lista if o['ok'] == GLOSSZA_OK))
    for nev, mezo in (('I', 'vegleges_I'), ('II', None)):
        parok = e.glossza_minden(mezo)
        szo = sum(1 for g, mai in parok if szavak(g) != szavak(mai))
        s('glossza szóváltozás a mai laptól (%s)' % nev, '', szo, 'az idézőjel alakja nem számít')
        s('glossza csak idézőjel-alak eltérés a mai laptól (%s)' % nev, '', len(parok) - szo)
    for nev, mezo in (('I (írható + átemelt)', 'vegleges_I'), ('II, a glosszaváltozásos idézőjelcsere nélkül', None)):
        ertekek = []
        for g in e.glossza_minden(mezo):
            ertekek.append(glossza_fajta(g[0], g[1]))
        s('glossza eltér a mai laptól, %s' % nev, '', len(ertekek))
        for fajta in ('csak jel', 'új', 'rövidült', 'eltűnt', 'más'):
            s('  fajta (%s): %s' % (nev, fajta), '', ertekek.count(fajta))
    for nev, kell in (('I (írható + átemelt)', lambda o: o['allapot'] in IRT), ('II (minden sor)', lambda o: True)):
        paros, ketes = idezet_vegyes(e, kell)
        s('cella vegyes idézőjellel: „…” és páratlan jel (%s)' % nev, '', len(set(ketes)))
        s('cella vegyes idézőjellel: „…” és párosítható \'…\' (%s)' % nev, '', len(set(paros)))
        s('cella vegyes idézőjellel: bármelyik (%s)' % nev, '', len(set(paros) | set(ketes)))
    s('(I) sorok a beolvasztó motorján (másolat; írható kapuval, átemelt kapu nélkül)', '', len(e.irhato_sorok),
      'naplósor (származtatottal): %d' % len(e.motor_sorok))

    # átemelt, (I), „[…]”
    for k, v in sorted(collections.Counter(o['tanuk'].split(' ;; ')[0][len(ATEMELT_JEL):] + ' ' + o['nyelv']
                                           for o in lista if o['allapot'] == 'atemelt').items()):
        s('átemelt: %s' % k, '', v)
    for k, (jo, m, ossz_) in sorted(e.csoport_minta.items()):
        s('átemelt vak minta: %s' % k, '>= 98%', '%d/%d' % (jo, m), '%d jelölt sor' % ossz_)
    for ny in ('hu', 'en'):
        for a in IRT:
            s('(I) sorok %s: %s' % (ny, a), '', sum(1 for o in lista if o['nyelv'] == ny and o['allapot'] == a and o['regi']))
        s('(I) sorok %s: összesen' % ny, '', sum(1 for o in lista if o['nyelv'] == ny and o['allapot'] in IRT and o['regi']))
    for k, v in sorted(e.kapu_atemelt().items()):
        s('tanúkapu az átemelt sorokra: %s' % k, '', v, 'a mai kapu, a `thayer` lánc sora: a lenyomat rögzítéséig elutasítja')
    ir = [o for o in lista if o['allapot'] in IRT and o['regi']]
    jel1, hiv1 = collections.Counter(), collections.Counter()
    for o in ir:
        for fajta, db in (jelek(o['regi']) - jelek(o['uj'])).items():
            jel1[o['nyelv'], fajta] += db
        t = o['elotte']
        a, b = hiv_multi(t), hiv_multi(t[:o['p']] + o['uj'] + t[o['p'] + len(o['regi']):])
        kies, uj_ = a - b, b - a
        hiv1[o['nyelv'], 'kieso'] += sum(kies.values())
        hiv1[o['nyelv'], 'uj'] += sum(uj_.values())
    for (ny, fajta), v_ in sorted(jel1.items()):
        s('(I) kieső jel %s: %s' % (ny, fajta), '', v_)
    for (ny, fajta), v_ in sorted(hiv1.items()):
        s('(I) hivatkozás-multihalmaz %s: %s' % (ny, fajta), '', v_, 'a megváltozott hivatkozás mindkét oldalon számít')
    s('jel_magyarazat: szócikk', '', len(e.jel_szocikk))
    s('jel_magyarazat: jel', '', sum(x['db'] for x in e.jel_szocikk.values()))
    for nev, talalt in e.regi_jelek().items():
        s('„%s” már ma is a szövegben: %s' % ('[…]', nev), '', sum(talalt.values()),
          ', '.join('%s (%d)' % x for x in sorted(talalt.items())) or 'nincs')
    for k, v in sorted(collections.Counter((o['nyelv'], o['osztaly'], o['ok'].split(':')[0])
                                           for o in lista if o['allapot'] not in IRT + ('helyettesitett',)).items()):
        s('nyitva ok szerint: %s %s: %s' % k, '', v)

    # (I): a motor másolatán csak a listázott cellák szövege változik
    e_t, m_t = B.Tablak(GYOKER), e.motor_allapot.tablak
    engedett = {(o['tabla'], o['kulcs']) for o in lista if o['allapot'] in IRT}
    kivul = 0
    for nev, mezo in ((F_TABLA, 'forditas_hu'), (SZ_TABLA, 'szoveg')):
        a, b = e_t.tabla(nev), m_t.tabla(nev)
        jo_sor = {a.keres(k) for t, k in engedett if t == nev}
        kivul += sum(1 for i in a.adat_sorok() if a.cella(i, mezo) != b.cella(i, mezo) and i not in jo_sor)
    vegl = e.vegleges(lambda o: o['allapot'] in IRT)
    kulonb = sum(1 for (t, k, mz), szoveg in vegl.items()
                 if m_t.tabla(t).cella(m_t.tabla(t).keres(k), mz) != szoveg)
    s('(I) listán kívül változó cella a motor másolatán', 0, kivul)
    s('a teljes csereterv egyben, cella_hash-sel (motor, kapu nélkül): elutasított', 0, len(e.hash_proba()))
    s('(I) cella, ahol a motor eredménye eltér a részhalmaz-alkalmazástól', 0, kulonb)

    # listán kívüli változás
    vt = B.Tablak(GYOKER)
    for (tabla, kulcs, mezo), c in e.cellak.items():
        t = vt.tabla(tabla)
        if c['most'] != c['eredeti']:
            t.ir(t.keres(kulcs), mezo, c['most'])
    hibak = listan_kivul([dict(o) for o in lista], vt)
    s('listán kívüli változás', 0, len(hibak), '; '.join(hibak[:3]))
    if kivul or kulonb:
        hibak.append('(I): listán kívül %d, eltérő cella %d' % (kivul, kulonb))
    e.hibak = hibak
    return sorok


def main(argv):
    if '--atmasol' in argv:
        atmasol(argv[argv.index('--atmasol') + 1])
        return 0
    e = Epito().epit()
    ki = kimenetek(e)
    elteres = 0
    for nev, bajtok in ki.items():
        ut = os.path.join(ITT, nev)
        if '--ellenoriz' in argv:
            jo = B.fajl_bajtok(ut) == bajtok
            elteres += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'wb') as f:
                f.write(bajtok)
            print('%s: %d bájt' % (nev, len(bajtok)))
    for x in e.hibak[:10]:
        print('HIBA:', x)
    print('figyelmeztetések:', dict(e.figy))
    return 1 if elteres or e.hibak else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
