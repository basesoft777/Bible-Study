"""Hibrid Károli-szótövező, 3. változat (F94.2, FELADATOK #94). A 2. változat: `hibrid_v2.py` (az előmérés
átvétele, F94.1). Saját szabályok + kivételtábla + a Károli saját szóalak-lexikona (`adat/szoto/karoli_lexikon.tsv`)
+ a változattól függően a simplemma (a kód MIT; a nyelvi adat licence függőben: DT-F94c) vagy a saját K tábla
(`adat/szoto/gyakori_alakok.tsv`).
Használat: from hibrid import to, elemez; to('teremté') -> 'teremt'; elemez('teremté') -> dict (szótári alak, mai
alak, alapige, további elfogadható, módszer, szabályforrás, régies jegy).

Változatok (`valtozat(...)`; az alapértelmezés 'A'):
- A: simplemma tartalék-lemmatizáló és igető-jelölt próba (a v2 A-jának megfelelője, a v3 javításaival);
- B: simplemma nélkül, igető-igazolás nélkül (a régies igevégződés-réteg nem vág);
- C: simplemma nélkül; az igető-igazolás a Károli-lexikonból (l. `_ige_jelolt`);
- CK: a C + a K tábla (a leggyakoribb 400 Károli-alak saját, modell-javasolt szótári alakja; DT-F94c).

A v2-höz képest (osztály- és szabályszintű javítások, F94_SZOTOVEZES_BRIEF.md .2; nem egyes alakokra szabva):
1. -é kérdőszócska kötőjellel (láttad-é): a kötőjeles -é leválik, a maradék tövez.
2. Birtokos + rag (igéjéért, házadhoz, barátaiért, kerekségének): a csupasz-tő lépés a -ja/-je/-a/-e mellett a
   -ai/-ei/-jai/-jei, -ad/-ed/-od/-öd és a hosszú magánhangzós -ám/-ém/-ád/-éd birtokos jelet is próbálja, a maradék
   Károli-attesztációjával.
3. Igekötő + ismeretlen ige (meggyarapodnak, feloldja): ha az alak változatlan maradt és igekötővel kezdődik, a
   maradék tövez, és ha igeként igazolt, az igekötő visszakerül; a régies végződés levágása után az igekötő mögött
   legalább 3 betűnek kell maradnia (megkiván ↛ megki). A ^kiván → kíván helyesírási szabály igekötő után is érvényes.
4. Kivételtábla (általános Károli-ismeret, nem a mérés hibáiból): a visszaható névmás (maga …), a névutók és
   határozószók -á/-é végű alakjai (alá, elé, mellé, közé, felé, fölé, mögé, többé, kevéssé — DT130 (9)), a hozzá
   és a reá ragos személyes névmásként (DT130 (3)), a v-tövű igék -vén alakja (tevén, vevén, evén, ivén, hivén,
   vivén, levén, lévén), a jő- alakok (jőtök, jövünk …).
5. Tőváltó: kötel- → kötél, atyj- → atya.
6. Régies -ök → -ük (legelőjök, közülök): a csere a Károli-lexikonban attesztált -ük alakra is megtörténik.
7. Felszólító -j- alakok (éljen, maradjanak): a -j + személyrag leválasztása, igei attesztációval.
8. Szigorított régies ige-felismerés (v1.1): a jelölt igetövet csak igei alak igazolja (főnévi igenév -ni, múlt
   -t/-tt, -ván/-vén, felszólító -jon/-jen/-jön, -ik-es alak); a névszóval közös -nak/-nek/-tok/-tek/-tök végződés
   nem attesztáció, és a simplemma-ismeret önmagában sem (házának ↛ ház mint ige).
9. Régies igei jegy (`regies_jegy`, v1.1): a felismert régies végződés nyelvtani jegye (értékkészlet: SEMA 2.27);
   a jegy a régies alakot írja le, nem a mai megfelelőt (monda: mult.alanyi.E3, mai megfelelője mégis: mondta). Az -ék
   -ik-es igénél `mult.E3` (tartózkodék), egyébként `mult.E1` (láték) — N-F94e, az első befagyasztás után javítva.
A KIADOTT változat a CK (DT-F94e, a felhasználó döntése, 2026-10-13): a szótárialak-tábla (`szotari_alak_epit.py`) simplemma
nélkül készül; az A (simplemmával) csak fejlesztési mérce.
Az ELLENOR_F94 utáni javítás (F94.5, általános szabályok): R1 — névszóképzős tő (-ság/-ség, -mány/-mény, -vány/-vény,
-alom/-elem; -ás/-és, ha előtte igető áll vagy a tő legalább 6 betű) nem régies igető; R2 — a birtokos névszó (a megnyújtott
tő névszói raggal is áll) nem -a/-e, -ának/-ének igealak; a C/C+K-ban az -at/-et/-ot/-öt végű tőnél a névszóval közös
-nak/-nek attesztáció nem elég (kivéve a -hat/-het, -tat/-tet igeképzőt); a csupasz-tő lépés igevizsgálata csak szigorú igei
alakot néz; simplemma nélkül az -ás/-és/-ság/-ség képzős főnév ragos alakja attesztáció nélkül is szótári alakot kap.
10. Szabályforrás (`szabaly_forras`): a helyesírási és tőváltó szabályoknál a szabályellenőrzés
   (`adat/szoto/szabaly_ellenorzes.tsv`, 2026-10-13) alátámasztott szabályai `korpusz_strong`, a cz → c `manual`
   (a felhasználó utasítása, 2026-10-13), a többi és az új szabályok `modell_ellenorizetlen`."""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

try:
    import simplemma
except ImportError:  # a B, C és CK változat nélküle fut
    simplemma = None

VALTOZATOK = ('A', 'B', 'C', 'CK')
_VALTOZAT = 'A'


def valtozat(v):
    """A mérési változat beállítása: 'A' | 'B' | 'C' | 'CK' (l. a modul leírását)."""
    global _VALTOZAT
    if v not in VALTOZATOK:
        raise ValueError(v)
    if v == 'A' and simplemma is None:
        raise RuntimeError('az A változathoz a simplemma kell')
    _VALTOZAT = v


# 0. Korpusz-lexikon (a sor-formátum: alak, kisbetus, nagy_belul, nagy_kezdo; a #-sorok és a fejléc átugorva)
_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_LEX = os.path.join(_REPO, 'adat', 'szoto', 'karoli_lexikon.tsv')
_KTAB = os.path.join(_REPO, 'adat', 'szoto', 'gyakori_alakok.tsv')
KIS, NAGY_BELUL = {}, {}
K = {}


def lexikon_betolt(p=_LEX):
    KIS.clear()
    NAGY_BELUL.clear()
    for _l in open(p, encoding='utf-8'):
        # a fejlécsor pontos egyezéssel (az „alak” a Károliban valódi szóalak is, előtag szerint nem szűrhető)
        if _l.startswith('#') or _l.rstrip('\n') == 'alak\tkisbetus\tnagy_belul\tnagy_kezdo':
            continue
        _w, _k, _nb, _nk = _l.rstrip('\n').split('\t')
        if int(_k):
            KIS[_w] = int(_k)
        if int(_nb):
            NAGY_BELUL[_w] = int(_nb)


def k_betolt(p=_KTAB):
    """A K tábla: alak -> (szotari_alak, szotari_alak_mai, alapige, tovabbi_elfogadhato)."""
    K.clear()
    sorok = [s for s in open(p, encoding='utf-8').read().split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    for s in sorok[1:]:
        r = dict(zip(fej, s.split('\t')))
        K[r['alak']] = (r['szotari_alak'], r['szotari_alak_mai'], r['alapige'], r['tovabbi_elfogadhato'])


if os.path.exists(_LEX):
    lexikon_betolt()
if os.path.exists(_KTAB):
    k_betolt()

# Nyomkövetés az elemez() számára: a tövezés közben alkalmazott lépések (típus, azonosító, adat)
_NYOM = []

# 1. Károli-helyesírás -> mai helyesírás (szóalakon, a tövezés előtt): (minta, csere, azonosító)
HELYESIRAS = [
    (r'űl$', 'ül', 'űl$ → ül'), (r'űle', 'üle', 'űle → üle'), (r'^szűl', 'szül', '^szűl → szül'),
    (r'körűl', 'körül', 'körűl → körül'), (r'sűly', 'süly', 'sűly → süly'), (r'nyny', 'nny', 'nyny → nny'),
    (r'^setét', 'sötét', '^setét → sötét'), (r'cz', 'c', 'cz → c'),
    (r'^((?:meg|el|ki|be|fel|föl|le|át|vissza|össze)?)kiván', r'\1kíván', '^kiván → kíván'),
]
# a Károli-írásmód visszaállítása a szótári alakon (azonosító -> (minta a mai alakon, csere))
_VISSZA = {'űl$ → ül': (r'ül$', 'űl'), 'űle → üle': (r'ül', 'űl'), '^szűl → szül': (r'^szül', 'szűl'),
           'körűl → körül': (r'körül', 'körűl'), 'sűly → süly': (r'süly', 'sűly'), 'nyny → nny': (r'nny', 'nyny'),
           '^setét → sötét': (r'^sötét', 'setét'), 'cz → c': (r'c(?!s|z)', 'cz'), '^kiván → kíván': (r'kíván', 'kiván')}

# A szabályellenőrzés (adat/szoto/szabaly_ellenorzes.tsv, 2026-10-13) alátámasztott szabályai; a cz → c manual
KORPUSZ_STRONG = {'űle → üle', '^szűl → szül', 'lelk', 'tav', 'magv', 'sátr', 'derek', 'kez', 'nev', 'viz', 'tüz', 'kenyer',
                  'madar', 'ökr', 'szav', 'lov', 'nyar', 'pohar', 'gyöker', 'szeker', 'ajk', 'torny', 'esztendej', 'idej',
                  'mezej', 'tetej', 'fi', 'kegyelm', 'szerelm', 'eg'}
MANUAL = {'cz → c'}


def szabaly_forras(azon):
    if azon in KORPUSZ_STRONG:
        return 'korpusz_strong'
    if azon in MANUAL:
        return 'manual'
    return 'modell_ellenorizetlen'


# 2. Kivételtábla: rendhagyó és tőváltó alakok (kisbetűs alak -> tő), általános Károli-ismeret alapján
KIVETEL = {}
IGEI = set()
JEGY = {}  # a kivételtábla régies igealakjainak jegye


def _k(to, *alakok, ige=False):
    for a in alakok:
        KIVETEL[a] = to
        if ige:
            IGEI.add(a)


def _j(jegy, *alakok):
    for a in alakok:
        JEGY[a] = jegy


_k('mond', 'monda', 'mondá', 'mondék', 'mondának', 'mondotta', 'mondja', ige=True)
_k('van', 'vala', 'valának', 'valék', 'valál', 'valánk', 'valátok', 'volt', 'voltak', 'vagyon', 'vagynak', 'vagyok', 'vagyunk', 'vagytok',
   ige=True)
_k('nincs', 'nincsen', 'nincsenek')
# F182 javítókör (ELLENOR_F182 #9): az -ik-es ige szótári alakja a szabály „megroml” csonkja helyett (a HAMART-001 4.13-a,
# Zsolt 14:1, 53:2; a többi -ik-es csonk, pl. „elroml”, „leroml”: N-F182i)
_k('megromlik', 'megromlott', 'megromlottak', 'megromlottam', 'megromlunk', ige=True)
_k('lesz', 'lesz', 'lesznek', 'leszek', 'leszel', 'leszünk', 'lesztek', ige=True)
_k('visz', 'visz', 'viszen', 'visznek', ige=True)
_k('hisz', 'hisz', 'hiszen', 'hisznek', ige=True)
_k('tesz', 'tesz', 'teszen', 'tesznek', ige=True)
_k('vesz', 'vesz', 'veszen', 'vesznek', ige=True)
_k('lesz', 'lőn', 'lőnek', 'lőnének', 'lőne', 'lészen', 'lésznek', 'legyen', 'legyenek', 'lett', 'lettek',
   'lenne', 'lennének', 'lennék', 'lennénk', 'lennétek', 'lennél', 'levén', 'lévén', 'levének', ige=True)
_k('vesz', 'vevé', 'vevék', 'vevének', 'vőn', 'vőnek', 'vegye', 'vegyed', 'vegyétek', 'vett', 'vette', 'vevén', ige=True)
_k('tesz', 'tevé', 'tevék', 'tevének', 'tőn', 'tőnek', 'tegye', 'tegyed', 'tett', 'tette', 'tevén', ige=True)
_k('megy', 'méne', 'menének', 'menék', 'mene', 'ment', 'mentek', 'menj', 'menjetek', 'menvén', ige=True)
_k('jön', 'jöve', 'jövének', 'jövék', 'jőve', 'jőjön', 'jövel', 'jöjj', 'jő', 'jőnek', 'jőjj', 'jőjjön', 'jőjjenek',
   'jövén', 'jőtök', 'jövök', 'jősz', 'jövünk', 'jőjetek', 'jőjenek', ige=True)
_k('eszik', 'evé', 'evék', 'evének', 'egyél', 'egyetek', 'egyék', 'evett', 'evén', 'egyétek', 'egyed', 'egyem', ige=True)
_k('iszik', 'ivá', 'ivék', 'ivának', 'igyál', 'igyatok', 'igyék', 'ivott', 'ivén', ige=True)
_k('hisz', 'hivé', 'hivének', 'higyj', 'higyjetek', 'hitt', 'hittek', 'hivén', ige=True)
# F270 (F241-K9 1., az integrátor mérése): a „hív” négy ritka alakja a lexikon-/szabályágon rossz tőre ment (hívni→hívni, hívák→hívák,
# hívám→hívá, híván→hí; 1Móz 4:26, 1Kir 18:26, Zsolt 116:4, ApCsel 22:16); igekötős alakot nem érint (ige=False)
_k('hív', 'hívni', 'hívák', 'hívám', 'híván', 'hívj', 'hívnám', 'hívlak')
# F241-K36 (HF95, H:2190, H:2199): a lexikon-ág önmagára vitte az „elveszessek” alakot, a szabály-ág a „ragadománynyal”
# -nyal ragját nem választotta le (a mai alak „ragadománnyal” lett); a HAMART-001 4.10 címszava ragozott alak volt
_k('elveszt', 'elveszessek', ige=True)
_k('megront', 'megrontotta', 'megrontottad', ige=True)  # DT-F241dnm: a múlt idejű igealak nem a „megrontott” melléknévi igenév (1Móz 6:12, Jel 19:2)
_k('ragadomány', 'ragadománynyal')
_k('visz', 'vivé', 'vivék', 'vivének', 'vigye', 'vidd', 'vitt', 'vitte', 'vivén', ige=True)
_k('ő', 'néki', 'nékik', 'vele', 'velök', 'velük', 'őnéki', 'őnékik', 'őtet', 'őket', 'őt', 'ővele', 'ő', 'hozzá', 'reá')
_k('én', 'nékem', 'engem', 'engemet', 'velem', 'énnékem')
_k('te', 'néked', 'téged', 'tégedet', 'veled', 'tenéked')
_k('mi', 'nékünk', 'minket', 'minékünk', 'velünk')
_k('ti', 'néktek', 'titeket', 'tinéktek', 'veletek')
_k('maga', 'maga', 'magát', 'magának', 'magával', 'magában', 'magából', 'magára', 'magáról', 'magához', 'magától',
   'magam', 'magad', 'magunk', 'magatok', 'maguk', 'magok', 'magamat', 'magadat', 'magunkat', 'magatokat', 'magukat',
   'magokat', 'magamnak', 'magadnak', 'magunknak', 'magatoknak', 'maguknak', 'magoknak')
_k('fiú', 'fia', 'fiai', 'fiak', 'fiakat', 'fiaid', 'fiaim', 'fiam', 'fiad', 'fiát', 'fiának', 'fiamnak', 'fiadnak', 'fiaitok', 'fiainak', 'fiaiknak', 'fiaival', 'fiaid')
_k('úr', 'ura', 'urak', 'uram', 'urad', 'urát', 'urának', 'uramnak', 'uraknak', 'urunk', 'urunknak', 'uratok', 'urat', 'urakat')
_k('szó', 'szava', 'szavát', 'szavának', 'szavam', 'szavamat', 'szavad', 'szavadat', 'szavai', 'szavait', 'szavak', 'szavakat')
_k('fű', 'füvet', 'fűvet', 'füve', 'füvét')
_k('atyafi', 'atyjafia', 'atyjafiának', 'atyádfia', 'atyádfiának', 'atyámfia', 'atyámfiai', 'atyafiai', 'atyafiait', 'atyafiak', 'atyafiaim', 'atyafiainak')
_k('íme', 'ímé', 'ím', 'ime', 'imé')
for _a in ('azért', 'ezért', 'miért', 'mikor', 'amikor', 'akkor', 'ekkor', 'valamikor', 'semmikor', 'mindenkor',
           'alá', 'elé', 'mellé', 'közé', 'felé', 'fölé', 'mögé', 'belé', 'többé', 'kevéssé'):
    KIVETEL[_a] = _a
_j('mult.alanyi.E3', 'monda', 'vala', 'méne', 'mene', 'jöve', 'jőve')
_j('mult.targyas.E3', 'mondá', 'vevé', 'tevé', 'evé', 'ivá', 'hivé', 'vivé')
_j('mult.T3', 'mondának', 'valának', 'vevének', 'tevének', 'menének', 'jövének', 'evének', 'ivának', 'hivének', 'vivének',
   'lőnének', 'levének')
_j('mult.E1', 'mondék', 'valék', 'vevék', 'tevék', 'menék', 'jövék', 'vivék')
_j('mult.E3', 'evék', 'ivék')  # N-F94e: az -ik-es eszik/iszik régies múlt E/3-a (1Móz 3:6, 9:21)
# DT-F94f pontosítás (felhasználó, 2026-10-13): a megevék a Károli mind a 4 helyén T/3 tárgyas (2Krón 30:18, Ezsd 6:21,
# Mk 4:4, Luk 8:5); a jegykészletben (SEMA 2.27) nincs rá címke, ezért jegy nélküli kivételtábla-sor (üres), nem az evék öröksége
JEGY['megevék'] = ''
_j('mult.E2', 'valál')
_j('mult.T1', 'valánk')
_j('mult.T2', 'valátok')
_j('hatarozoi_igenev', 'levén', 'lévén', 'vevén', 'tevén', 'menvén', 'jövén', 'evén', 'ivén', 'hivén', 'vivén', 'híván')

# 2b. Ragos személyes névmások (3. döntés: a tő a személyes névmás): rag-tő × személyrag, a régies -ök alakkal
_SZEM = [('én', 'em', 'am'), ('te', 'ed', 'ad'), ('ő', 'e', 'a'), ('mi', 'ünk', 'unk'), ('ti', 'etek', 'atok'),
         ('ő', 'ük', 'uk'), ('ő', 'ök', 'ok')]
for _rt, _mely in (('benn', True), ('belől', True), ('től', True), ('ról', False), ('rajt', False), ('nál', False),
                   ('érett', True)):
    for _n, _e, _a in _SZEM:
        KIVETEL[_rt + (_e if _mely else _a)] = _n
for _a, _n in (('reám', 'én'), ('reád', 'te'), ('reánk', 'mi'), ('reátok', 'ti'), ('reájok', 'ő'), ('reájuk', 'ő'),
               ('rám', 'én'), ('rád', 'te'), ('ránk', 'mi'), ('rátok', 'ti'), ('rájok', 'ő'), ('rájuk', 'ő'),
               ('belém', 'én'), ('beléd', 'te'), ('belénk', 'mi'), ('belétek', 'ti'), ('beléjök', 'ő'), ('beléjük', 'ő'),
               ('hozzám', 'én'), ('hozzád', 'te'), ('hozzánk', 'mi'), ('hozzátok', 'ti'), ('hozzájok', 'ő'), ('hozzájuk', 'ő')):
    KIVETEL[_a] = _n

# Mai alak (DT130 (2): ugyanazon szó régi és mai alakja) és kétértelmű alak (DT130 (11))
MAI = {'mely': 'amely', 'mostan': 'most', 'leány': 'lány', 'cselekedik': 'cselekszik', 'emlékezik': 'emlékszik',
       'férfiú': 'férfi', 'nevekedik': 'növekedik', 'minekutánna': 'miután', 'miképen': 'miképpen', 'vajjon': 'vajon',
       'veszsző': 'vessző', 'köny': 'könny', 'szin': 'szín', 'sziv': 'szív',
       'nyujt': 'nyújt', 'tanusít': 'tanúsít', 'bir': 'bír', 'in': 'ín', 'tanu': 'tanú'}
TOVABBI = {'vagy': 'van', 'ki': 'aki', 'hozzá': 'hozzá', 'reá': 'rá'}

# 3. Tőváltó névszók: a rag/birtokos jel előtti tőváltozat -> szótári alak
TOVALTO = {
    'lelk': 'lélek', 'ur': 'úr', 'tav': 'tó', 'magv': 'mag', 'sátr': 'sátor', 'derek': 'derék', 'kez': 'kéz',
    'nev': 'név', 'viz': 'víz', 'tüz': 'tűz', 'kenyer': 'kenyér', 'level': 'levél', 'madar': 'madár', 'falv': 'falu',
    'ökr': 'ökör', 'bokr': 'bokor', 'szav': 'szó', 'erej': 'erő', 'lov': 'ló', 'köv': 'kő', 'füv': 'fű', 'nyar': 'nyár',
    'pohar': 'pohár', 'gyöker': 'gyökér', 'tehen': 'tehén', 'szeker': 'szekér', 'kebl': 'kebel', 'terh': 'teher',
    'ajk': 'ajak', 'fark': 'farok', 'dolg': 'dolog', 'torny': 'torony', 'esztendej': 'esztendő', 'idej': 'idő',
    'mezej': 'mező', 'tetej': 'tető', 'fi': 'fiú', 'kegyelm': 'kegyelem', 'félelm': 'félelem', 'értelm': 'értelem',
    'szerelm': 'szerelem', 'eg': 'ég', 'kötel': 'kötél', 'atyj': 'atya',
    # F241 N302: az attesztáció nélküli -alom/-elem tövek (a Károliban a szótári alak önállóan nem áll)
    'alkalm': 'alkalom', 'bizalm': 'bizalom', 'figyelm': 'figyelem', 'győzelm': 'győzelem', 'rágalm': 'rágalom',
    'türelm': 'türelem', 'védelm': 'védelem', 'gerjedelm': 'gerjedelem', 'cimbalm': 'cimbalom',
    'tork': 'torok',  # F241-D20 (KAROLI-SZOTARI-ALAK): torkában, torkát — a fark/farok, ajk/ajak mintájára
}

_TOVALTO_SZOTARI = set(TOVALTO.values())
# F241 N302: a magányos -i (tő + i, további rag nélkül) -i képzős melléknév (fejedelmi, hatalmi, alkalmi): szótári alakja önmaga
_ALOM_ELEM_NEM_I = {'alkalm', 'bizalm', 'figyelm', 'győzelm', 'rágalm', 'türelm', 'védelm', 'gerjedelm', 'cimbalm'}
# a -val/-vel ragos alakból lexikalizált határozószó: szótári alakja önmaga (azonnal ↛ azon, nappal ↛ nap)
_HATAROZOSZO_VAL = {'azonnal', 'ezennel', 'nappal', 'bizonnyal'}
# a hasonult -val/-vel szabály mért téves tövei (a helyes alak másik szóra menne: félszemmel ↛ félsz, figyelemmel ↛ figyel);
# a szabály ezekre nem fut, a régi érték marad. Mérés: a B55 régi → új testvéralak-próbája, 1123 változó sorból 7
# (naplok/F241_D20_team_jegyzetek/b55_meres.md; DT-F241tmc). A javítás iránya (nyitott lelet): a hasonult tőre a birtokos
# és többes jel leválasztása csak a tő igazolt szófajával.
_HASONULT_TEVES = {'félszemmel', 'figyelemmel', 'ismeretekkel', 'sártökkel', 'karommal', 'öveddel', 'étkemmel'}
# a birtokos listában álló többes jel: a ragtalan névről a gyakorisági arány nélkül is leválik (Filiszteusok -> Filiszteus)
_TOBBES = ('ok', 'ek', 'ök', 'ak')

# 4. Rag- és birtokosjel-listák a névszói leválasztáshoz
RAG = ['éi', 'é', 'nak', 'nek', 'ban', 'ben', 'ból', 'ből', 'tól', 'től', 'hoz', 'hez', 'höz', 'ról', 'ről', 'nál', 'nél', 'val',
       'vel', 'ért', 'ként', 'ig', 'ba', 'be', 'ra', 're', 'vá', 'vé', 'on', 'en', 'ön', 'at', 'et', 'ot', 'öt', 't', 'n']
BIRT = ['jaink', 'jeink', 'aink', 'eink', 'jaim', 'jeim', 'aim', 'eim', 'jaid', 'jeid', 'aid', 'eid', 'jai', 'jei',
        'ai', 'ei', 'atok', 'etek', 'otok', 'ötök', 'unk', 'ünk', 'juk', 'jük', 'jok', 'jök', 'uk', 'ük', 'ok', 'ök', 'ak', 'ek',
        'am', 'em', 'om', 'öm', 'ad', 'ed', 'od', 'öd', 'ja', 'je', 'a', 'e', 'm', 'd', 'i']
_MGH = set('aáeéiíoóöőuúüű')
_MGH_BIRT = ('a', 'e', 'ok', 'ek', 'ök', 'ak', 'ai', 'ei', 'aim', 'eim', 'aid', 'eid', 'aink', 'eink', 'am', 'em', 'ad', 'ed', 'atok', 'etek')
IGEKOTO = ['vissza', 'össze', 'egybe', 'utána', 'hozzá', 'széjjel', 'szét', 'meg', 'fel', 'föl', 'ki', 'be', 'el', 'le', 'rá',
           'reá', 'át', 'oda', 'ide', 'alá', 'elő', 'ellen', 'végig', 'után']
# régies igevégződés -> a régies alak jegye
IGEVEG = [(r'ván$', 'hatarozoi_igenev'), (r'vén$', 'hatarozoi_igenev'), (r'ának$', 'mult.T3'), (r'ének$', 'mult.T3'),
          (r'ánk$', 'mult.T1'), (r'énk$', 'mult.T1'), (r'átok$', 'mult.T2'), (r'étek$', 'mult.T2'), (r'ék$', 'mult.E1'),
          (r'ál$', 'mult.E2'), (r'él$', 'mult.E2'), (r'á$', 'mult.targyas.E3'), (r'é$', 'mult.targyas.E3'),
          (r'a$', 'mult.alanyi.E3'), (r'e$', 'mult.alanyi.E3')]
# igei attesztáció (v1.1): csak igei alak; a névszóval közös -nak/-nek/-tok/-tek/-tök nem
IGEI_ATTEST = ['ni', 'ani', 'eni', 'ott', 'ett', 'ött', 'tt', 'ván', 'vén', 'jon', 'jen', 'jön']
# a névszóval közös végződés csak akkor igazol, ha a tő a Károliban névszói raggal nem fordul elő (elhamvad-nak: igen;
# ház-nak: nem, mert ház-at, ház-ban is van)
IGEI_ATTEST_FELTETELES = ['nak', 'nek', 'tok', 'tek', 'tök']
_NEMBETU = re.compile(r'[^\wÁÉÍÓÖŐÚÜŰáéíóöőúüű-]')


def _ismert(t):
    if _VALTOZAT != 'A':
        return False
    try:
        return simplemma.is_known(t, lang='hu')
    except Exception:
        return False


def _lem(t):
    if _VALTOZAT != 'A':
        return t
    lem = _NEMBETU.sub('', simplemma.lemmatize(t, lang='hu'))
    # kisbetűs alakra nagybetűs (tulajdonnévi) lemma nem fogadható el (véghetetlen ↛ Végh)
    if t[:1].islower() and lem[:1].isupper():
        return t
    return lem


def _helyesiras(w):
    for minta, csere, azon in HELYESIRAS:
        u = re.sub(minta, csere, w)
        if u != w:
            _NYOM.append(('H', azon, None))
        w = u
    return w


def _helyesiras_csendes(w):
    for minta, csere, _ in HELYESIRAS:
        w = re.sub(minta, csere, w)
    return w


def _hosszitas_vissza(t):
    # rag előtti tővégi magánhangzó-nyúlás visszafordítása: Júdá- -> Júda, méhé- -> méhe
    if t.endswith('á'):
        return t[:-1] + 'a'
    if t.endswith('é'):
        return t[:-1] + 'e'
    return t


def _gyak(t):
    return KIS.get(t, 0) + NAGY_BELUL.get(t, 0)


_ONMAGA = ['']  # a tövezett alak maga: önmagát nem igazolhatja (megkíván ↛ megkí + -ván)


def _att(c, v):
    return (c + v) in KIS and (c + v) != _ONMAGA[0]


def _att_igei(c):
    """Szigorú igei attesztáció (önmaga nélkül), a feltételes névszói-közös végződésekkel. Legfeljebb hárombetűs
    tőnél legalább két különböző igei alak kell (ki-ván, fel-ett egyedül nem igazol)."""
    db = sum(1 for v in IGEI_ATTEST if _att(c, v))
    if db >= (2 if len(c) <= 3 else 1):
        return True
    if len(c) <= 3:
        return False
    # a gyenge, névszóval közös -nak/-nek/-tok/-tek/-tök attesztáció csak az A-ban (ott a simplemma igei tudása is dönt);
    # a C/C+K-ban kimarad (ELLENOR_F94: ritka névszónál átengedte a tövet, pl. felekezet-nek, születés-ének)
    if _nevszoi(c) or not any(_att(c, v) for v in IGEI_ATTEST_FELTETELES):
        return False
    if _VALTOZAT == 'A':
        return True
    # C/C+K (ELLENOR_F94): az -at/-et/-ot/-öt végű tőnél (a névszóképző -at/-et osztálya: felekezet, gyülekezet) a
    # névszóval közös végződés nem elég, szigorú igei alak kell (az ilyen igéknek — mutat, szeret — van)
    # (a -hat/-het és a -tat/-tet igeképző kivétel: szólhat, megfelelhet, elemésztet)
    return not re.search(r'(at|et|ot|öt)$', c) or bool(re.search(r'(hat|het|tat|tet)$', c))


def _ik_ige(c):
    """-ik-es ige: c + -ik előfordul, c mássalhangzóra végződik (szolgáik: birtokos többes), a puszta c nem fordul
    elő önállóan (üt, gyűjt: akkor a c+ik tárgyas T/3), és c-nek van szigorú igei alakja (esett, született)."""
    if (c + 'ik') not in KIS or c[-1:] in _MGH or c in KIS or c in IGEKOTO:
        return False
    for ik in IGEKOTO:
        if c.startswith(ik) and c[len(ik):] in KIS:
            return False  # egybegyűjt: a gyűjt önállóan is áll
    return sum(1 for v in IGEI_ATTEST if _att(c, v)) >= (2 if len(c) <= 3 else 1)


def _igei(c):
    """Igei attesztáció: a tő valamely igei alakja (IGEI_ATTEST) vagy -ik-es alakja előfordul a Károliban."""
    return _att_igei(c) or _ik_ige(c)


# a -nak/-nek nincs benne: az igei T/3-mal közös, nem dönt
_NEVSZOI_RAG = ('t', 'ot', 'et', 'at', 'ban', 'ben', 'ra', 're', 'ról', 'ről', 'ba', 'be', 'ból', 'ből',
                'hoz', 'hez', 'val', 'vel', 'ért')


# egyértelmű névszói esetragok (az -at/-et/-t nem: igéből is képez főnevet, kezd-et, áll-at)
_ESETRAG = ('ban', 'ben', 'ra', 're', 'ba', 'be', 'ból', 'ből', 'ról', 'ről', 'hoz', 'hez', 'höz')


def _nevszoi(w):
    """Az alak névszói raggal is előfordul a Károliban (halál: halálra, halált)."""
    return any((w + r) in KIS for r in _NEVSZOI_RAG)


# Képzett igealak (DT130 (10)): a -hat/-het képzős és a szenvedő igealak külön szótári alak, alapigével
_HATHET = re.compile(r'^(.+?)(hat|het)(játok|jétek|ják|jék|juk|jük|ja|je|nánk|nénk|nák|nék|ná|né|na|ne|unk|ünk|tok|tek|tök|'
                     r'nak|nek|ott|ett|om|em|öm|ok|ek|ök|od|ed|ik|sz|i|ja)?$')
_HATHET_ALAP = {'me': 'megy', 'te': 'tesz', 've': 'vesz', 'vi': 'visz', 'hi': 'hisz', 'le': 'lesz', 'jö': 'jön',
                'e': 'eszik', 'i': 'iszik'}
_SZENVEDO = re.compile(r'^(.+?)(tat|tet|at|et)(ik|nak|nek|ott|ett|ék|ának|ének|tak|tek|ván|vén|ni|nék|nának|nének)$')
# Mai igei ragozás (simplemma nélkül, igei attesztációval): a leghosszabb végződés előbb
_MAI_VEG = sorted({'játok', 'jétek', 'ják', 'jék', 'juk', 'jük', 'jatok', 'jetek', 'tátok', 'tétek', 'ottak', 'ettek',
                   'öttek', 'tak', 'tek', 'ottam', 'ettem', 'öttem', 'tam', 'tem', 'ottál', 'ettél', 'öttél', 'tál', 'tél',
                   'ottunk', 'ettünk', 'öttünk', 'tunk', 'tünk', 'ott', 'ett', 'ött', 'unk', 'ünk', 'nak', 'nek', 'tok',
                   'tök', 'ok', 'ek', 'ök', 'om', 'em', 'öm', 'sz', 'ja', 'je', 'ta', 'te', 'i', 'ni', 'ani', 'eni', 'va',
                   've', 'tad', 'ted', 'od', 'ed', 'öd', 'jon', 'jen', 'jön', 'jak', 'jek', 'janak', 'jenek', 'jad', 'jed', 'jam', 'jem', 'nék', 'nánk', 'nénk', 'nák'},
                  key=len, reverse=True)
_SZEMELYRAG = ('nak', 'nek', 'tok', 'tek', 'tök', 'ok', 'ek', 'ök', 'unk', 'ünk', 'om', 'em', 'öm')
_HASONULT = re.compile(r'^(.*)(ss|zz|cc)(a|e|ák|ék|uk|ük|átok|étek|on|en|ön|anak|enek|unk|ünk|ad|ed|ál|él|ék|ák)$')


def _ige_to(c):
    """A c igető szótári alakja igei attesztációval (-ik-es alak előbb), vagy None."""
    if len(c) < 2:
        return None
    if _ik_ige(c) and c not in KIS and not re.search(r'(tat|tet|ít|szt)$', c):
        return c + 'ik'
    if _att_igei(c):
        # igeként igazolt tő: ha az -ik-es alak is előfordul, és a puszta tő önállóan nem, az -ik-es a szótári alak
        # (megháborod-ott -> megháborodik)
        if (c + 'ik') in KIS and c not in KIS and c[-1:] not in _MGH and not re.search(r'(tat|tet|ít|szt)$', c):
            return c + 'ik'
        if _VALTOZAT == 'A' and _lem(c) == c + 'ik':
            return c + 'ik'
        return c
    return None


_SZEMELYES = ('om', 'em', 'öm', 'sz', 'lak', 'lek', 'ja', 'je', 'juk', 'jük', 'nak', 'nek', 'od', 'ed', 'öd', 't')


def _ige_to_j(c):
    """A -j- jelű igealak töve: _ige_to, vagy ha az igei végződések (IGEI_ATTEST) hiányoznak, legalább három különböző
    személyragos alak (magasztal: -om, -od, -sz, -lak, -ja, -juk, -t) és egyetlen névszói esetrag-alak sem (N-F94i)."""
    r = _ige_to(c)
    if r or len(c) < 4 or c in IGEKOTO or any((c + x) in KIS for x in _ESETRAG):
        return r
    if sum(1 for x in _SZEMELYES if (c + x) in KIS) >= 3:
        return c + 'ik' if (c + 'ik') in KIS and c not in KIS else c
    return None


def _igekotovel(c, f):
    """f(c), vagy ha c igekötővel kezdődik, igekötő + f(maradék); visszaad (szótári alak, alapige) vagy None."""
    t = f(c)
    if t:
        return t, ''
    for ik in IGEKOTO:
        if c.startswith(ik) and len(c) - len(ik) >= 2:
            t = f(c[len(ik):])
            if t:
                return ik + t, t
    return None


def _kepzett(w2):
    """-hat/-het és szenvedő igealak: (szótári alak, alapige) vagy None."""
    if _VALTOZAT == 'B':
        return None
    m = _HATHET.match(w2)
    if m:
        alap = m.group(1)
        ered = None
        if alap in _HATHET_ALAP:
            ered = (alap + m.group(2), _HATHET_ALAP[alap])
        else:
            r = _igekotovel(alap, _ige_to)
            if r:
                # az alapige az igekötő és a képző nélküli ige (elérheted -> elérhet, alapige: ér)
                ered = (alap + m.group(2), _alapige(r[0]))
        if ered:
            _NYOM.append(('C', 'hat/het', None))
            return ered
    m = _SZENVEDO.match(w2)
    if m:
        lemma = m.group(1) + m.group(2) + 'ik'
        kepzett = m.group(1) + m.group(2)
        # a -tat/-tet/-at/-et előtti rész+képző önálló igeként igazolt: múlt vagy műveltető, nem szenvedő (égettek, megismertetni)
        if lemma in KIS and kepzett not in KIS and not _att_igei(kepzett):
            r = _igekotovel(m.group(1), _ige_to)
            if r:
                _NYOM.append(('C', 'szenvedo', None))
                return lemma, _alapige(r[0])
    return None


def _alapige(t):
    """Az igekötő nélküli ige (megver -> ver), ha a maradék igeként igazolt; különben t."""
    for ik in IGEKOTO:
        if t.startswith(ik) and len(t) - len(ik) >= 2:
            r = _ige_to(t[len(ik):]) or (t[len(ik):] if t[len(ik):].endswith('ik') and t[len(ik):] in KIS else None)
            if r:
                return r
    return t


def _mai_ige(w2):
    """Mai igei ragozás leválasztása igei attesztációval (feloldja, bíznak, megütközzék): (szótári alak, alapige)."""
    if _VALTOZAT == 'B':
        return None
    for v in _MAI_VEG:
        # -j- jelű felszólító/határozott ragozás (magasztal-játok, ad-ják): lazább igei igazolás; az -ja/-je csak
        # mássalhangzós, legalább háromjegyű tőn (híja ↛ hí, veje ↛ ve, polyvája ↛ polyvá)
        j = v[0] == 'j' and (v not in ('ja', 'je') or (len(w2) - len(v) >= 3 and w2[-len(v) - 1] not in _MGH))
        if w2.endswith(v) and len(w2) - len(v) >= (2 if j else 3) and not (
                v[0] == 't' and w2[-len(v) - 1] in _MGH) and not (
                v in _SZEMELYRAG and w2[-len(v) - 1] in 'aáeé'):  # születte-nek ↛  # a -ta/-te/-tam … múlt mássalhangzós tőre jár (nevezete ↛ neveze)
            r = _igekotovel(w2[:-len(v)], _ige_to_j if j else _ige_to)
            if r:
                _NYOM.append(('M', v, None))
                return r
    m = _HASONULT.match(w2)
    if m:
        alap = {'ss': ('t', 's', 'sz'), 'zz': ('z', 'sz'), 'cc': ('c',)}[m.group(2)]
        for veg in alap:
            r = _igekotovel(m.group(1) + veg, _ige_to)
            if r:
                _NYOM.append(('M', m.group(2), None))
                return r
    return None


_ALOM_ELEM_RX = re.compile(r'^(.{2,})([ae])lm$')


def _alom_elem(t):
    """-alom/-elem tőváltó (fájdalm → fájdalom, veszedelm → veszedelem): a tő -alm/-elm végű, és a hosszabb szótári alak
    a Károliban attesztált; különben None. (F241 N302, KAROLI-SZOTARI-ALAK)"""
    m = _ALOM_ELEM_RX.match(t)
    if not m:
        return None
    v = m.group(1) + m.group(2) + 'l' + ('o' if m.group(2) == 'a' else 'e') + 'm'
    return v if KIS.get(v, 0) >= 1 else None


# A ritka toldaléksorokat csak az igazolt tőcsaládra engedjük rá: a közös BIRT és RAG
# bővítése más szavak elemzését is megváltoztatná. A magányos -i melléknév marad.
_ALOM_ELEM_TOLD = re.compile(
    r'(.{2,}[ae]lm)(?:[ae]i(?:k|tek|tok)(?:on|en|ból|ből|ra|re)?|i(?:d|m[ae]t)|'
    r'[oe]ké(?:t|nak|nek|val|vel)|(?:[oe]k|unk|ünk)?[uü]l|[ae]d(?:ban|ben))')

# Csak rag előtt, ha a korábbi elemzés a teljes alakot meghagyta. A többes és
# birtokos jelet a tőváltozattal együtt ellenőrizzük (vétk-ünk-ben, férg-é-vel).
_RAG_ELOTT = re.compile(r'(.{3,})(nak|nek|ban|ben|tól|től|ról|ről|hoz|hez|höz|val|vel)')
_RITKA_RAG_ELOTT = re.compile(_RAG_ELOTT.pattern.replace('nak|', 'ból|ből|nak|', 1))
_RAGOS_TOVALTO = {
    'vétk': 'vétek', 'férg': 'féreg', 'tegz': 'tegez', 'fészk': 'fészek', 'gyomr': 'gyomor',
    'ökl': 'ököl', 'vedr': 'veder', 'verm': 'verem', 'gödr': 'gödör', 'fazek': 'fazék',
    'tulk': 'tulok', 'álm': 'álom', 'izm': 'izom', 'kölyk': 'kölyök', 'kapcs': 'kapocs',
    'mark': 'marok', 'kosar': 'kosár', 'eger': 'egér', 'szamar': 'szamár', 'cserep': 'cserép',
}
_RAGOS_JEL = ('á', 'é', 'ak', 'ok', 'uk', 'ök', 'ünk', 'ai', 'ei', 'aik', 'eik', 'eitek')


# N315. A rövid tövet és a teljes toldaléksort az eredeti szóalakon vizsgáljuk.
# A már részben lefejtett szótári alak (vétkeimért → vétkeim) önmagában kevés.
_CSALADOK = {
    **_RAGOS_TOVALTO,
    'barm': 'barom', 'titk': 'titok', 'haszn': 'haszon', 'lepl': 'lepel', 'tízezr': 'tízezer',
    'ajk': 'ajak', 'dolg': 'dolog', 'sátr': 'sátor', 'bokr': 'bokor', 'tork': 'torok',
    'balkez': 'balkéz', 'esztend': 'esztendő', 'falv': 'falu', 'gyapj': 'gyapjú',
    'gyöker': 'gyökér', 'hav': 'hó', 'hev': 'hév', 'jav': 'jó', 'köv': 'kő', 'nyil': 'nyíl',
    'rézökr': 'rézökör', 'sav': 'só', 'szen': 'szén', 'szá': 'száj', 'szől': 'szőlő', 'szőlej': 'szőlő',
    'ter': 'tér', 'ur': 'úr', 'ut': 'út',
    'csodadolg': 'csodadolog', 'csudadolg': 'csudadolog', 'in': 'ín', 'juhakl': 'juhakol',
    'kézimalm': 'kézimalom', 'lev': 'lé', 'mennyköv': 'mennykő', 'rud': 'rúd', 'töv': 'tő',
    'vasfazek': 'vasfazék', 'vérmezej': 'vérmező', 'öccs': 'öcs', 'önkez': 'önkéz', 'őrtorny': 'őrtorony',
}
_CSALAD_TO = re.compile('|'.join(sorted(_CSALADOK, key=len, reverse=True)))
_ESET = r'(?:[aoeö]?t|[oeö]?n|n[ae]k|b[ae]n?|[btr][óő]l|n[áé]l|h[oeö]z|r[ae]|v[ae]l|ért|ig|ul|ül|éi?)'
_JEL = r'(?:[ae]i(?:m|d|k|nk|tok|tek)?|[aeoö](?:m|d|k|tok|tek)|[uü]n?k|[ae])'
_TOLD = re.compile(
    rf'(?:{_JEL}(?:{_ESET}|[kmd][ae]l)?|[áé]{_ESET}|[aoeö][tn]|[uü]l)')

# A rövidebb, más szavakkal egybeeső töveknél csak a megadott jelek engedhetők meg.
# Például követek, terem, szám, szánk és javít más szót vagy igét is jelölhet.
_SZUK_JEL = {
    'köv': r'ei(?:k|tek|nk)', 'ur': r'ai(?:k|tok|nk)',
    'szől': r'ei', 'esztend': r'ei', 'jav': r'a[ik]', 'ter': r'(?:ek|é)',
    'szen': r'e[kt]', 'nyil': r'(?:a|á|ok)', 'ut': r'(?:a|á[bt])',
    'hav': r'(?:a|á)', 'hev': r'[eé]', 'sav': r'(?:ai|á)', 'in': r'a[ik]', 'lev': r'é',
}
_SZAJ_TOLD = re.compile(rf'(?:d|tok)(?:{_ESET}|dal|kal)?')
_MAS_SZOFAJ = {'titkon', 'használ', 'álmodnak', 'álmoda', 'esztendei'}


def _tovalto_nevszo(w):
    """A névszói toldaléksor alapján lehetséges (tőváltozat, szótári alak) pár vagy None."""
    m = _CSALAD_TO.match(w)
    if not m or w in _MAS_SZOFAJ:
        return None
    to = m[0]
    alap = _CSALADOK[to]
    veg = w[m.end():]
    if to == 'szá':
        return (to, alap) if _SZAJ_TOLD.fullmatch(veg) else None
    if w in ('gyökerestől', 'nyillal'):
        return to, alap
    if to in _SZUK_JEL and not re.match(_SZUK_JEL[to], veg):
        return None
    if _TOLD.fullmatch(veg):
        return to, alap
    return None


def tovalto_par(w, kis, szotari):
    """A célzott keresésben csak a mért lexikon vagy a TOVALTO igazolhatja a párt."""
    par = _tovalto_nevszo(w)
    if par and (kis.get(par[1], 0) or par[1] in szotari):
        return par
    return None


# A régi ragvizsgálatban már látott, vershelyen ellenőrzött családok, ahol
# az önálló szótári alak hiányzik. Csak az alábbi jel és egy további esetrag
# együtt jogosít a leválasztásra. A célzott számláló igazolási köre nem bővül.
_RITKA_JELEK = {
    'csodadolg': 'ai', 'csudadolg': 'ok', 'in': 'ak', 'juhakl': 'ok', 'kézimalm': 'ok',
    'lev': 'é', 'mennyköv': 'ek', 'rud': 'ak', 'töv': 'é', 'vasfazek': 'ak', 'vérmezej': 'é',
    'öccs': 'é', 'önkez': 'é', 'őrtorny': 'ok',
}


def _ritka_ragos_par(w):
    """A teljes ragos alak ellenőrzése, a többes -k után a hasonult -val/-vel is."""
    m = _RITKA_RAG_ELOTT.fullmatch(w)
    if m:
        jelolt = m[1]
    elif w.endswith(('kkal', 'kkel')):
        jelolt = w[:-3]
    else:
        return None
    m = _CSALAD_TO.match(jelolt)
    if m and _RITKA_JELEK.get(m[0]) == jelolt[m.end():]:
        return m[0], _CSALADOK[m[0]]
    return None


def _ritka_nevszo(w, t):
    """A CK köznévi elemzésében maradt toldalék. Az eredmény a szótári alak és a szabály kulcsa."""
    m = _ALOM_ELEM_TOLD.fullmatch(w)
    if m:
        torzs = m[1]
        # A sokadalom csak a rövid tövével fordul elő (sokadalmat, sokadalmadban).
        alap = 'sokadalom' if torzs == 'sokadalm' else TOVALTO.get(torzs) or _alom_elem(torzs)
        if alap and t != alap:
            return alap, torzs
    if t != w:
        return None
    m = _RAG_ELOTT.fullmatch(w)
    if not m:
        return None
    a = m[1]
    for jel in _RAGOS_JEL:
        if a.endswith(jel) and a[:-len(jel)] in _RAGOS_TOVALTO:
            torzs = a[:-len(jel)]
            return _RAGOS_TOVALTO[torzs], torzs
    # A névszóképző jelzi a szófajt akkor is, ha a főnév csak ragosan fordul elő.
    # A rövid igék (késnek) és a nagybetűvel igazolt nevek (Jékóniás) kimaradnak.
    if len(a) >= 4 and a.endswith(('ás', 'és', 'ság', 'ség')) and a.capitalize() not in NAGY_BELUL:
        return a, 'képzett főnév ragja'
    return None



# A régi teljes és a mai rövidített többjegyű kettőzés ugyanazt a hasonulást jelöli.
_HAS_NEV_BETU = {'nyny': 'ny', 'lyly': 'ly', 'tyty': 'ty', 'gygy': 'gy',
                 'szsz': 'sz', 'zszs': 'zs', 'cscs': 'cs',
                 'nny': 'ny', 'lly': 'ly', 'tty': 'ty', 'ggy': 'gy',
                 'ssz': 'sz', 'zzs': 'zs', 'ccs': 'cs'}
_HAS_NEV_TOBB = frozenset(_HAS_NEV_BETU)
_HAS_NEV_BETU.update({c + c: c for c in 'bdfgklmnprstvz'})
_HAS_NEV_RX = re.compile(r'^(.*)(' + '|'.join(sorted(_HAS_NEV_BETU, key=lambda x: (-len(x), x))) +
                         r')([áé]|al|el)$')


def _hasonult_nevszo_mag(w):
    """Morfológiai jelölt; szótári/lexikoni igazolása a hívó feladata."""
    m = _HAS_NEV_RX.match(w)
    if not m:
        return None
    # A régi teljes kettőzés új kezelése csak a kért -val/-vel családra szól.
    if len(m.group(2)) == 4 and m.group(3) in ('á', 'é'):
        return None
    return m.group(1) + _HAS_NEV_BETU[m.group(2)]



# A lemmák helyett változatlan korpusz-szóalakokból származó bizonyíték.
# Az alakhalmaz azonos a generált szótárialak-tábla alak oszlopával;
# az újragenerálás eredményét ezért nem kell visszaolvasni a tövezéshez.
_HAS_NEV_MAS_VEG = ('t', 'at', 'et', 'ot', 'öt', 'nak', 'nek', 'ban', 'ben', 'ból', 'ből',
                    'ra', 're', 'ba', 'be', 'ról', 'ről', 'hoz', 'hez', 'höz', 'nál', 'nél',
                    'ért', 'ig', 'ok', 'ak', 'ek', 'ök', 'a', 'e', 'ja', 'je', 'ai', 'ei',
                    'jai', 'jei', 'am', 'em', 'om', 'ad', 'ed', 'od', 'unk', 'ünk', 'otok',
                    'etek', 'atok', 'uk', 'ük', 'im', 'id')


def _hasonult_mas_alakok(t, vizsgalt, lex=None):
    """Különböző más ragos alakok; az input és helyesírási változata nem bizonyíték."""
    if lex is None:
        lex = KIS
    sajat = _helyesiras_csendes(vizsgalt.lower())
    return tuple(sorted({t + v for v in _HAS_NEV_MAS_VEG if lex.get(t + v, 0) and
                         _helyesiras_csendes(t + v) != sajat}))


def _nevszo_to(w, nev=False, szigoru=False, laza=False):
    """Rag és birtokos jel leválasztása. A maradék akkor elfogadott, ha tőváltó-táblás, vagy a Károliban önálló
    szóalakként előfordul (névnél nagybetűvel mondat belsejében, köznévnél kisbetűvel, és a simplemma is szótári
    alaknak tartja). Szigorú mód (a simplemma szótári alaknak tartja w-t, pl. istenem, föld, halom): csak birtokos
    jel, és a maradék tőváltó-táblás, vagy legalább 4 betű és a Károliban legalább háromszor olyan gyakori, mint w.
    Laza mód (a simplemma a szót nem ismeri): a simplemmának ismeretlen maradék is elfogadott, ha a Károliban
    legalább kétszer önállóan előfordul. A tőváltó-táblás jelöltet, egyébként a leggyakoribbat adja; ha nincs elfogadott, None."""
    tablas, jeloltek = [], []
    rovid_ok = set()  # a magánhangzós birtokos jellel vagy birtokos jel nélkül kapott jelöltek
    alapok = [(w, 0)]
    if not szigoru:
        alapok += [(w[:-len(r)], len(r)) for r in RAG if w.endswith(r) and len(w) - len(r) >= 2]
        alapok += [(_hosszitas_vissza(a), 0) for a, h in alapok if h and _hosszitas_vissza(a) != a]
    # a -vá/-vé és a -val/-vel hasonult alakja: a v a tővégi mássalhangzóvá válik (kővé ↛, házzá -> ház; F241-D20:
    # torokkal -> torok, lélekkel -> lélek); a tő csak attesztálva fogadható el (l. lent), igekötő nem lehet (fellel ↛ fel)
    _ah = None if szigoru else _hasonult_nevszo_mag(w)
    if _ah and _ah not in IGEKOTO and w not in _HATAROZOSZO_VAL and w not in _HASONULT_TEVES:
        alapok.append((_ah, -1))
    for a, rhossz in alapok:
        # az -m/-d birtokos jel kötőhangzó nélkül csak magánhangzó után áll (atyá-m; föld ↛ föl + -d)
        lista = [(a, 0)] + [(a[:-len(b)], len(b)) for b in BIRT if a.endswith(b) and len(a) - len(b) >= 2 and not (
            b in ('m', 'd') and a[:-len(b)][-1:] not in _MGH) and not (b in ('ai', 'ei') and a[:-2].endswith('i'))]
        b_mgh = {a[:-len(b)]: b for b in BIRT if a.endswith(b) and b in _MGH_BIRT}
        for t, bh in lista:
            if a == w and bh == 0:
                continue
            # a tőváltó névszó szótári alakja (torok) önállóan ritka a Károliban, de a tábla igazolja (F241-D20)
            if bh == 0 and rhossz == -1 and (t in NAGY_BELUL if nev else (
                    t in KIS or t in _TOVALTO_SZOTARI or (
                        w.endswith(('al', 'el')) and _HAS_NEV_RX.match(w) and
                        _HAS_NEV_RX.match(w).group(2) in _HAS_NEV_TOBB and
                        len(_hasonult_mas_alakok(t, w)) >= 2))):
                jeloltek.append(t)
            for t2 in dict.fromkeys((t, _hosszitas_vissza(t))):  # rendezett (a halmaz bejárása hash-függő volt)
                kulcs = t2.lower()
                _magany_i = w.lower() == kulcs + 'i'  # a melléknév (fejedelmi, alkalmi) marad önmaga
                if kulcs in TOVALTO and not (_magany_i and kulcs in _ALOM_ELEM_NEM_I):
                    v = TOVALTO[kulcs]
                    tablas.append((v[:1].upper() + v[1:] if nev else v, kulcs))
                elif not nev and not _magany_i and _alom_elem(kulcs) is not None:
                    # F241 N302 (KAROLI-SZOTARI-ALAK): -alom/-elem tőváltó (fájdalm-a → fájdalom)
                    tablas.append((_alom_elem(kulcs), kulcs))
                elif szigoru:
                    if len(t2) >= 4 and t2 in KIS and _gyak(t2) >= 3 * max(_gyak(w), 1):
                        jeloltek.append(t2)
                elif nev:
                    # ragtalan névről a birtokos jel csak akkor válik le, ha a tő legalább harmadannyiszor áll, mint a név
                    # (a `_csupasz` mércéje; F241-D20: Lévita 12 ↛ Lévit 1, Lévinek -> Lévi)
                    if t2 in NAGY_BELUL and len(t2) >= 2 and (
                            a != w or bh == 0 or a[len(t):] in _TOBBES or 3 * NAGY_BELUL[t2] >= NAGY_BELUL.get(w, 0)):
                        jeloltek.append(t2)
                elif (laza and _VALTOZAT != 'A' and bh and len(t2) >= 5 and KIS.get(t2, 0) < 2
                      and re.search(r'(ás|és|ság|ség)$', t2)):
                    # simplemma nélkül: -ás/-és/-ság/-ség képzős főnév birtokos/ragos alakja attesztáció nélkül is
                    # (dicsekvés-ének, születés-e); a csupasz-tő lépés -a/-e szabályának párja
                    jeloltek.append(t2)
                    rovid_ok.add(t2)
                elif t2 in KIS and len(t2) >= 3 and (
                        (_ismert(t2) and _lem(t2) == t2) or (laza and not _ismert(t2) and KIS[t2] >= 2)):
                    jeloltek.append(t2)
                    if bh == 0 or a[len(t):] in _MGH_BIRT or b_mgh.get(t):
                        rovid_ok.add(t2)
    if tablas:
        _NYOM.append(('T', tablas[0][1], None))
        return tablas[0][0]
    if not jeloltek:
        return None
    _NYOM.append(('L', None, None))
    if _VALTOZAT in ('C', 'CK') and not nev and not szigoru:
        # simplemma nélkül a birtokos jel nem szűrődik ki: a rövidebb, legalább kétszer attesztált jelölt nyer
        # (testvérének: testvér, nem testvére)
        jo = [t for t in jeloltek if _gyak(t) >= 2 and t in rovid_ok] or None
        if jo:
            return min(jo, key=lambda t: (len(t), -_gyak(t)))
    return max(jeloltek, key=lambda t: (_gyak(t), len(t)))


_CSUPASZ_BIRT = ('jaink', 'jeink', 'aink', 'eink', 'jaid', 'jeid', 'jaim', 'jeim', 'aid', 'eid', 'aim', 'eim', 'jai', 'jei',
                 'ai', 'ei', 'ánk', 'énk', 'átok', 'étek', 'ám', 'ém', 'ád', 'éd', 'ad', 'ed', 'od', 'öd', 'ja', 'je', 'a', 'e')


def _csupasz(t, nev=False):
    """Ha az eredmény még birtokos alak (szolgája, búsulása, Istene, barátai, háza, atyám), és a csupasz töve a
    Károliban önállóan előfordul, legalább harmadannyiszor, mint t, akkor a csupasz tövet adja. A puszta -a/-e
    birtokos jelnél a tő legalább 4 betű (a v2 feltétele), a többinél legalább 3."""
    lex = NAGY_BELUL if nev else KIS
    if not nev and (any(_att(t, v) for v in IGEI_ATTEST) or any(_att(t, v) for v in ('ja', 'je', 'ják', 'jék', 'ta', 'te', 'ták', 'ték', 'á', 'é'))):
        return t  # igeként igazolt tő (fogad, marad, tagad): nem birtokos alak
    for b in _CSUPASZ_BIRT:
        if t.endswith(b) and len(t) > len(b):
            if b in ('ai', 'ei') and t[:-2].endswith('i'):
                continue  # -i képzős melléknév (babilóniai), nem birtokos többes
            if b[0] in 'áé':
                # hosszú magánhangzós birtokos jel: a tővégi -a/-e nyúlt meg (atyám -> atya)
                c = t[:-len(b)] + ('a' if b[0] == 'á' else 'e')
            else:
                c = _hosszitas_vissza(t[:-len(b)])
            if len(c) >= (4 if nev and b in ('a', 'e') else 3) and c in lex and lex[c] >= (2 if len(c) == 3 else 1) and (
                    b[0] in 'áé' or 3 * lex[c] >= lex.get(t, 0)) and (
                    nev or not _ismert(c) or _lem(c) == c):
                _NYOM.append(('L', None, None))
                return c
            if not nev and b in ('a', 'e') and re.search(r'(ság|ség|ás|és)$', c) and len(c) >= 5:
                # -ság/-ség képzős főnév birtokos -a/-e-vel (kereksége -> kerekség), attesztáció nélkül is
                _NYOM.append(('L', None, None))
                return c
    return t


def _simplemma_ige(c):
    """Az A-ban: a simplemma igeként ismeri c-t — főnévi igeneve vagy múlt idejű alakja c-re (vagy c+ik-re)
    lemmatizál (igei tudás, nem a névszói „ismert szó” próba; házni ↛ ház)."""
    for v in ('ni', 'ani', 'eni', 'ott', 'ett', 'ött', 'tt'):
        if _ismert(c + v) and _lem(c + v) in (c, c + 'ik'):  # csak ismert alak (királyni: ismeretlen, nem igazol)
            return True
    return False


def _ige_jelolt(c):
    """A jelölt tő igeként igazolva (v3, szigorított): igei alakja előfordul a Károliban (`_igei`). Az A-ban a
    simplemma dönti el az -ik-es és a tárgyas olvasat közti választást. Visszaadja a szótári alakot vagy None-t."""
    if _VALTOZAT == 'B' or len(c) < 2 or c in IGEKOTO:
        return None  # az igekötő önmagában nem igető (kié ↛ ki, felének ↛ fel)
    if len(c) == 2:
        # kétbetűs igető (ad-ának, öl-é): csak szigorú igei attesztációval
        if _ik_ige(c):
            return c + 'ik'
        return c if _att_igei(c) else None
    ik = c + 'ik'
    _a_ik = _VALTOZAT == 'A' and _lem(c) == ik
    if _VALTOZAT == 'A':
        # -ik-es ige előbb: a simplemma szótári alaknak tartja, és a Károliban előfordul (az -ik-es alak igei)
        if _ismert(ik) and _lem(ik) == ik and ik in KIS and c[-1:] not in _MGH and c not in KIS and c not in IGEKOTO:
            return ik
        if _ismert(c) and _lem(c) in (c, ik) and (_igei(c) or _simplemma_ige(c)):
            return _lem(c)
    # műveltető/tárgyas képzős tőnél (-tat/-tet/-ít/-szt) az -ik a tárgyas T/3 (helyeztetik), nem -ik-es ige
    if _ik_ige(c) and c not in KIS and not _ismert(ik) and not re.search(r'(tat|tet|ít|szt)$', c):
        return ik
    if _att_igei(c):
        # igeként igazolt tő: ha az -ik-es alak is előfordul, és a puszta tő önállóan nem, az -ik-es a szótári alak
        # (megháborod-ott -> megháborodik)
        if (c + 'ik') in KIS and c not in KIS and c[-1:] not in _MGH and not re.search(r'(tat|tet|ít|szt)$', c):
            return c + 'ik'
        return ik if _a_ik else c
    return None


def _regies_ige(w2):
    if w2.endswith(('felé', 'felől')):
        return None  # irányhatározószó (fölfelé, lefelé, kifelé)
    jeloltek = [(v, j, re.sub(v, '', w2)) for v, j in IGEVEG if re.search(v, w2)]
    # felszólító: -jál/-jél; kettőzött sziszegővel -zzál/-zzél, -sszál/-sszél (régies E/2)
    m = re.match(r'^(.*)j(ál|él)$', w2)
    if m:
        jeloltek.append(('j', 'felszolito.E2', m.group(1)))
    m = re.match(r'^(.*)(zz|ssz|ss|zzs)(ál|él)$', w2)
    if m:
        jeloltek.append(('j', 'felszolito.E2', m.group(1) + {'zz': 'z', 'ssz': 'sz', 'ss': 's', 'zzs': 'zs'}[m.group(2)]))
    # mai felszólító -j + személyrag (éljen, maradjanak): nem régies, jegy nélkül
    m = re.match(r'^(.*[^j])j(on|en|ön|enek|anak|unk|ünk|atok|etek|ak|ek)$', w2)
    if m:
        jeloltek.append(('jm', '', m.group(1)))
    for v, jegy, c in jeloltek:
        # az -a/-e (múlt, alanyi) csak akkor, ha az alak nem ismert névszó (fia, keze, háza)
        if v in (r'a$', r'e$') and _ismert(w2):
            continue
        if re.search(r'(ság|ség|mány|mény|vány|vény|alom|elem)$', c) or (
                re.search(r'(ás|és)$', c) and (len(c) >= 6 or _att_igei(c[:-2]))):
            continue  # R1 (ELLENOR_F94): névszóképzős tő nem igető (születés-e, lakosság-a, teremtés-ének); a rövid ás/vés ige marad
        if v in (r'ának$', r'ének$', r'a$', r'e$') and any(
                (c + ('á' if v in (r'ának$', r'a$') else 'é') + r) in KIS for r in _ESETRAG + ('t', 'vel', 'val')):
            continue  # R2 (ELLENOR_F94): birtokos névszó — a megnyújtott tő névszói raggal is áll (felekezeté-ben)
        if v in (r'ának$', r'ének$', r'a$', r'e$') and any((c + r) in KIS for r in _ESETRAG):
            continue  # a tő egyértelmű névszói esetraggal is előfordul (fej-re, szív-ben): fejének, szívének névszó
        if v in (r'ál$', r'él$', r'ék$') and _nevszoi(w2):
            continue  # a -ál/-él/-ék végű névszó (halál, hajlék, maradék) névszói raggal is előfordul
        if v == r'ék$' and re.search(r't{1,2}ék$', w2) and _att_igei(re.sub(r't{1,2}ék$', '', w2)):
            continue  # -ték/-tték: múlt T/3 tárgyas (megismer-ték), nem régies E/1
        if v in (r'ván$', r'vén$') and len(c) >= 4 and c[-1] not in _MGH and c not in IGEKOTO and _VALTOZAT != 'B' and (
                (_VALTOZAT == 'A' and _ismert(c)) or _igei(c)
                or any(_att(c, x) for x in ('á', 'é', 'ék', 'ának', 'ének', 'nak', 'nek', 'ja', 'je', 'ni'))):
            # a -ván/-vén határozói igenév maga igei: a ritka ige (temetget-vén) más alak nélkül is elfogadott
            t = _ige_jelolt(c) or (c + 'ik' if _VALTOZAT == 'A' and _lem(c) == c + 'ik' else c)
            _NYOM.append(('R', v, jegy))
            return t
        if v == 'jm' and len(c) == 2 and _VALTOZAT != 'B' and _igei(c):
            # kétbetűs igető a -j- előtt (él-jen, ál-ljon nem): csak igei attesztációval
            _NYOM.append(('R', v, jegy))
            return c
        t = _ige_jelolt(c)
        if t:
            _NYOM.append(('R', v, jegy))
            return t
        for ik in IGEKOTO:
            if c.startswith(ik):
                if len(c) - len(ik) < 3:
                    break  # az igekötő mögött legalább 3 betű (megkiván ↛ megki)
                t = _ige_jelolt(c[len(ik):])
                if t:
                    _NYOM.append(('R', v, jegy))
                    _NYOM.append(('A', t, None))
                    return ik + t
    return None


def _kivetel(w):
    if w in KIVETEL:
        _NYOM.append(('X', w, JEGY.get(w, '')))
        return KIVETEL[w]
    for ik in IGEKOTO:
        if w.startswith(ik) and w[len(ik):] in IGEI:
            # az igekötős alak saját jegye (ha van) elsőbb az igekötő nélküli alakénál (megevék, DT-F94f)
            _NYOM.append(('X', w[len(ik):], JEGY.get(w, JEGY.get(w[len(ik):], ''))))
            _NYOM.append(('A', KIVETEL[w[len(ik):]], None))
            return ik + KIVETEL[w[len(ik):]]
    return None


def _to_alap(alak):
    """A szóalak szótári alakja (a helyesírási réteg után: mai írásmódú tővel; l. elemez())."""
    del _NYOM[:]
    if re.search(r'..-é$', alak):
        # -é kérdőszócska kötőjellel (láttad-é, értheti-é)
        _NYOM.append(('Q', None, None))
        alak = alak[:-2]
    w = alak.lower()
    if _VALTOZAT == 'CK' and w in K and not (alak[:1].isupper() and NAGY_BELUL.get(alak, 0) > KIS.get(w, 0)):
        _NYOM.append(('K', w, None))
        return K[w][0]
    nev = alak[:1].isupper() and _kivetel(w) is None and NAGY_BELUL.get(alak, 0) > KIS.get(w, 0)
    if not nev and alak[:1].islower() and _kivetel(w) is None:
        # F241-D20 (KAROLI-SZOTARI-ALAK): kisbetűsített tulajdonnévi alak (seolban, baálnak): a nagybetűs ikre mondatbelseji
        # nagybetűvel gyakoribb, a leválasztott tő a Károliban kisbetűvel soha nem áll (nem köznév: istennek ↛ Isten), legalább
        # olyan gyakori nagybetűs név, mint a ragos alak (lévita ↛ Lévit), és a köznévi ág az alakot változatlanul hagyta
        # (atyátoknak: atya marad)
        cap = alak[:1].upper() + alak[1:]
        if NAGY_BELUL.get(cap, 0) > KIS.get(w, 0):
            r = _nevszo_to(cap, nev=True)
            del _NYOM[:]
            if r and r != cap and r.lower() not in KIS and NAGY_BELUL.get(r, 0) >= NAGY_BELUL[cap] and _to_koznev(w) == w:
                nev, alak = True, cap
    if nev:
        del _NYOM[:]
        _NYOM.append(('N', None, None))
        return _csupasz(_nevszo_to(alak, nev=True) or alak, nev=True)
    del _NYOM[:]
    t = _to_koznev(w)
    if _VALTOZAT == 'CK' and not any(n[0] == 'X' for n in _NYOM):
        par = tovalto_par(w, KIS, _TOVALTO_SZOTARI) or _ritka_ragos_par(w)
        if par and t != par[1]:
            # A korábbi téves igei elemzés (javai) nyoma ne kerüljön a névszóhoz.
            _NYOM[:] = [n for n in _NYOM if n[0] == 'Q']
            _NYOM.append(('T', par[0], None))
            return par[1]
    if t in KIVETEL.values() or any(n[0] in ('R', 'M', 'C', 'A', 'X') for n in _NYOM):
        return t  # kivétel vagy igei elemzés: a birtokos jel leválasztása nem alkalmazható (fogad ↛ fog)
    if _VALTOZAT == 'CK':
        ritka = _ritka_nevszo(_helyesiras_csendes(w), t)
        if ritka:
            alap, kulcs = ritka
            _NYOM.append(('T', kulcs, None))
            return alap
    return _csupasz(t)



# A -nak/-nek névszói rag és igei személyrag azonos alakú. A három
# szójegyzék a Károli korábbi jelöltlistájának és lexikonjának összevetéséből
# származik. A névszói toldaléksorokat és az igei alakokat itt képezzük.
_R_KOZNEVEK = frozenset("""
ajtóőrző alma alábbvaló anyaszentegyház arcz asszir asszonyember beszéd
beszédű borjú bűbájos bűnbocsánat csatorna csel cselekedő cselekvő
cselszövő csont csésze csípő csúcs czitera dadogó dal
diadalmas dühösködő eb egyedülvaló elhagyatott elkényeztetett ellenség elmulandó
elvétel embergyilkos erőszakoskodó erőszaktétel esküvő fakadékos favágó fejedelemasszony
felebarát felekezet feleség fenyíték fiútestvér fogház fonaték forgócsont
frigyláda fészek fölkent főzelék fűszer galagonyabokor gerlicze gyalom
gyámoszlop gyászoló gyümölcsfa gúny hadnagy hajlék hallgató hangszer
harcz harczoló harczos harmincz has határozat hetvenhárom hivatalnok
holló hágó hódító istenfélő ivadék jegyző játék jóakarat
jókedv jóltévő jóvolt kanczellár kapunálló katona kedvelő kegyelt
kemencze keresztfa kettős kincstartó kincstár kiválasztatott kor korsó
kár kérkedő késedelem kíméletes köpeny körülmetélt kürtölő küszöb
kőbánya lehelet leány lisztláng lopó lángliszt látó macedón
malom mammon marha megbecsült megkötözött megtartó menedékváros mese
mulató munkatárs nyak nyolcz nádas nárdus oldalépület orcza
paradicsom parancsolat paripa parittya paréj pata piacz platán
plánta pomagránát pontocska pusztító pálcza pánczél párducz rabló
rejteget rettenetes rokonság részestárs róka sarczoltató sarjadék segítő
skorpió struczmadár susárló szakács szakáll szarvasmarha szegelet szemöldök
szenthajlék szenvedő szerecsen szerencse számkivetett számú szándék szövő
szülött szőlő sütő tanácsos tanító temető terpentinfa tető
tiszt tornácz tárház tömlöcz tömlöcztartó udvarmester unoka utcza
vadkecske vakondok varázsló vendég verő vese villám viselős
vitel zavar zsenge ácsmester ágazat ágyas ágyék áspiskígyó
égyiptomi égés éhező ékes élőfa ércz író íz
öcs új újj úrnő őr őrálló
""".split())

_R_NEVEK = frozenset("""
Abagta Abdiel Abednegó Abija Adriel Afek Afiákh Agur
Agé Aher Ahira Ahásbai Akeldama Akhinóám Akhitob Alekszánder
Allon-Bákhut Amana Amrafel Anamélek Antipás Anáth Appia Areopágus
Ariókh Arkhippus Armageddon Asalia Ashúr Askenáz Asmon Aspenáz
Astóret Ataroth-Adár Aznoth-Tábor Azázel Azótus Azúr Baasa Baál-Berit
Baál-perásim Bekoráth Bela Belsazár Benammi Benóni Beth-Esel Beth-Peór
Bethesda Bethsemes Bidkár Bithia Bizta Bohán Bókim Cilicia
Czafenát-Pahneákh Czóba Czóár Daberáth Dibri Disán Disón Dédán
Déhuel Déker Ebron Eczer Efai Elasa Elisa Eliézer
Emek Emmór Erzsébet Esek Ethbaál Filemon Fülöp Gabbatha
Gamaria Geliloth Gessur Gittha-Héfer Gálhéd Géber Géder Habasánia
Hadassa Hadriel Hammon Hannathon Harhaja Harhás Hasra Helkáth-Hassurim
Hesron Hobáb Hormáh Hosája Hukkók Hámor Hánókh Hárbona
Hárum Hélem Hésed Hóbáb Hósz Igdaliás Immanuel István
Itiel Ittha-Kaczin Jafia Janoáh Jedaja Jedidja Jegár-Sahadutha Jehova-Salom
Jemini Jerohám Jerákhméel Jerákmeél Jokneám Jupiter Jáván Jéhójada
Jékóniás Jérikó Jéther Jójakim Jósia Kabul Kandaké Karkás
Kedes Ketura Khús Khúza Kibrot-thaava Kir-Háreseth Kiszlév Klauda
Kusán-Risathaim Kádes-Barnea Lassáron Libna Likaónia Ló-Ammi Ló-Rukháma Ló-Rukhámáh
Lótán Maakhát Mahanáim Makkeda Mammon Manoáh Marót Matréd
Mattán Melita Melkiás Meni Menáhem Merkúrius Meron Meselémiás
Miczpa Miczrajim Milkóm Missábib Moreset-Gát Mádon Mákhir Mán
Mára Méhumán Nahalól Naham Natánia Niger Nisrók Nákhór
Nákon Nékhustán Nóbáh Obed-Edom Oreb Oregim Ozánia Pekája
Peninna Perecz Potifera Pul Páthmós Péka Péres-Uzza Ramath-Lehi
Rehobóth Rehuél Remfán Reuél Rufus Safir Sahásgáz Sarár
Sedád Selémia Semida Seth Sibáh Sihon Sikkeron Siloah
Simi Sisa Sittim Skéva Sukkoth Suppim Szenir Szidon
Szirjon Szitna Szépkikötők Sáláf Sámgár Ségub Sénir Séraja
Séres Séror Sóbál Taanák Taddeus Tankumet Tappuáh Thaanak
Thaanath-Siló Thabera Thidál Timótheus Tircza Tirus Ukál Vérmező
Zelotes Zerah Zetár Zákeus Ádma Ámós Ásel Ében-Háézer
Él-Béthel Én-Dór Én-Semes Én-Tappuah Észek
""".split())

_R_IGEK = frozenset("""
ad adakozik bizonyít botlik buzog bántalmaz bérel búsul
bűnhődik csapong cselekszik csudálkozik csúfoskodik csügg duzzad dőzsöl
elfeledkezik elfelejt elhagy elolvad eloszlik elszakasztatik elsötétedik elsülyed
eltaszít engedelmeskedik ereszkedik erőszakoskodik eszik felbomlik feljegyeztetik feljön
feszít fosztogat fut fénylik főz gyaláz hadakozik hagy
hajlik hanyatlik hatalmaskodik háborog hág hárít hízeleg hömpölyög
húz int iszik játszadozik jön kapkod kesereg kifoszt
kohol kérkedik kérődzik késlekedik kóstol költ költetik köszönt
következik különbözik lakik lankad legelészik lel leomlik lep
letelepszik lop megbotlik megfoszt meghanyatlik meghasonlik megijed megiratik
megszomorodik megtompul megtántorodik megállapodik melegszik menekedik metszetik mulat
mázol nevel nyal nyomul omlik ostoroztatik pironkodik rakodik
rejtőzik rejtőzködik serken szomjuhozik szürcsöl sóhajt teljesedik tetszik
tipor tisztul tánczol táplál tátog törekszik tündököl vagdal
verseng vidámít vigasztal virrad virraszt virágzik vonatkozik vág
vágyakozik vígad vív árul óhajt ömlik özönlik őrködik
""".split())


_R_NEV = {n.lower(): n for n in _R_NEVEK}
_R_IGE = {}
for _r_ige in _R_IGEK:
    _r_to = _r_ige[:-2] if _r_ige.endswith('ik') else _r_ige
    _R_IGE.setdefault(_r_to, set()).add(_r_ige)
_R_NEV_JEL = tuple(sorted(set(BIRT + ['já', 'jé', 'á', 'é', 'ád', 'éd', 'ám', 'ém',
                                      'jaik', 'jeik', 'aik', 'eik', 'áik', 'éik',
                                      'jaim', 'jeim', 'aim', 'eim', 'jaid', 'jeid', 'aid', 'eid',
                                      'jaink', 'jeink', 'aink', 'eink', 'im', 'id', 'i']),
                             key=lambda x: (-len(x), x)))
_R_IGE_VEG = ('', 'a', 'e', 'o', 'ö', 'á', 'é', 'ja', 'je', 'ná', 'né', 'ana', 'ene', 'ona', 'öne')


def _ragos_nak_nek(alak):
    """A -nak/-nek három családja. Több lehetséges tő esetén megőrzi a korábbi elemzést."""
    w = alak.lower()
    if not w.endswith(('nak', 'nek')):
        return None
    t = w[:-3]
    if len(t) < 3:
        return None
    nevek = set()
    if alak[:1].isupper():
        for c in (t, _hosszitas_vissza(t)):
            if c in _R_NEV and not KIS.get(c, 0):
                nevek.add(_R_NEV[c])
    koz = set()
    alapok = {t, _hosszitas_vissza(t)}
    for j in _R_NEV_JEL:
        if t.endswith(j) and len(t) - len(j) >= 3:
            if j in ('m', 'd') and t[-2:-1] not in _MGH:
                continue
            c = t[:-len(j)]
            alapok.update((c, _hosszitas_vissza(c)))
    for c in alapok & _R_KOZNEVEK:
        if not any(_att(c, v) for v in IGEI_ATTEST) and not KIS.get(c + 'ik', 0):
            koz.add(c)
    igek = set()
    for j in _R_IGE_VEG:
        if j and not t.endswith(j):
            continue
        c = t[:-len(j)] if j else t
        if c in _R_IGE and not _nevszoi(c):
            igek.update(_R_IGE[c])
    if len(nevek) + len(koz) + len(igek) != 1:
        return None
    if nevek:
        return next(iter(nevek)), 'nev'
    if koz:
        return next(iter(koz)), 'nevszoi'
    return next(iter(igek)), 'igei'



# Szótári tövek a harmadik kör családlistájából; a bemeneti alakokat toldalékszabály bontja.
_BV_KOZ = frozenset("""
aczéltűz akol akármelyik alamizsna anyaszentegyház aranyöv arány atyafi
becsület bennevaló beállta bizalom bálványisten bálványkép békó bűbáj
cselekvő csoport csuda csók csűr czitera czédrus-deszka czédrusfa
divat drágakő déltáj dühösködő dűlőfél eltelő előbőr erdő
falu fejezet felbuzdult felerész felszó fennszó fenszó feredő
fiútestvér fogház fogó fuvola férfikor fürt főfőpolgár gyanta
gyepű gyászruha gyöngysor gyűrű göröngy hadsereg haláltusa halánték
halófél harcz harmadíz harsona hasadék hasonlat hegedű hegedűszó
himzőmunka hintó hiány hodály hosszmérték hoszsz hálókamara hálószoba
hárfaszó hímzőmunka időkor időtáj igyekezet ijedt irány istálló
jegy jelenlét járat jászol jóllét kalász karika katona
kebel kecskefiú kedv kedvencz kemencze kemenczehamu kendő keszkenő
kezemunka kincstár kiséret kohó koporsó kor kormánypálcza kova-kő
krónika-könyv kár kés kíséret kísértet könny köny könyvtekercs
kör környezet körtáncz kötelék közsing közép kőedény kőeső
lajstrom lakóföld legény lencse lepedő leánykor liget lopó
lábszár lány lúg magaviselet malom marha megnőtt megőrző
menetel mennyország mestermunka mezőváros mozsár mozsártörő máglya másodíz
méreg mérleg mérlegserpenyő mérőpálcza mészárszék nedv nemzetbeli nyolczadmaga
nádas nádszál négyféle négyszög olaj-patak orcza orr oskola
ostor pajta palota paradicsom parancsolat parittya piszok pompa
próféczia pálcza rejtekház rendelés roskadó rosta rét saru
seprő serpenyő sisak szak szakáll szegy szekrény szentély
szerencse szikla-hasadék sziklabarlang sziklavár sziv szoba szándék szégyenlet
szín szóharcz súlymérték sütőteknő takácsmunka tanácsos tartalék tekintet
temetőhely temjén tenta tenyér terméskő tetem timagatok tinta
tornácz trombitaszó táj tárház társiskő távollét tégely tétel
tölgyes tömeg tömjénező tömlöcz törvénykönyv tükör tűzoszlop udvariszolga
utcza uzsora vadon valóláncz vasvessző veder veríték vese
vesekövér veszsző villa villácska visszatérő visszavonult vitel vádló
végváros vérhas vérrokon véső zabola zeneszó zsinagóga zug
zugoly zálog ábrázat ágyasház ágyék állapot állcsont átmenő
átutazó éjfél éjféltáj él életmód élőszó éneklőszerszám énekszó
érczfazék érdek év évkönyv íróvessző ítélettétel ítélő-szék ítélőszék
ív óság ökörösztöke öl öv özön úrvacsora út
ürmérték üstök őrtorony ősidő
""".split())
_BV_NEV = {n.lower(): n for n in """
Abija Abrona Almon-Diblathaim Alóth Amók Aruma Aróer Arúbot
Asthárót Athák Athén Athéné Azótus Baál-Hásor Baálhamon Benjámin-kapu
Bené-Jaakán Beth-Biri Beth-Markabót Beth-Milló Beth-Pélet Beth-le-Afra Bilga Bilha
Béth-Asbea Béth-El Béth-Hanán Béth-Sean Béthabara Bétuel Bézek Czalmona
Cziklág Czéfát Dibon-Gád Dofka Dótán Eczjon-Geber En-Rimmon Endor
Estemoa Eunika Filadelfia Frigia Gedera Gileád-Jaézer Gittajim Gúr-Baál
Haczar-Suál Haczar-Szuszim Harada Haróseth Haserót Hasmona Hasár-Suál Haséson-Tamár
Hedrei Hije-Abarim Hilkija Háczaczon-Thámár Hádid Hám Hárim Hásór
Hór-Hagidgád Iddó Ijé-Abárim Izsák Jahás Jarmuth Jathir Jedaja
Jekabseél Jerápolis Jotbatha Jésua Jójárib Kappadócia Kappadóczia Kehélát
Kenkrea Khezib Kibrot-Taava Kibrót-Thaava Kolossé Kor-Asán Kádes-Barnea Káleb-Efrata
Kámon Kárkor Kárkémis Kárnajim Laodiczea Lois Lód Makhélót
Massa Maszsza Mekóna Meliku Merajóth Mezopotámia Migdól Milétum
Mitka Moszérót Mákás Móadia Mólada Neballát Nebusáz Netaim
Oboth Obóth Onó Onó-völgy Pasdamim Pergámum Pharvarim Pireathon
Pontus Púnon Refidim Rimmon-Pérecz Rissza Rithma Rákál Rógelim
Saalbim Sahálbim Saáraim Sebania Sifmót Sittim Smirna Szalkha
Szallai Szefarád Szerelmes Széku Szúfa Sárdis Sávé-Kirjáthajim Sóvölgy
Tehafnehesz Telassár Thabera Thekoa Thelasár Tháhát Thárakh Thélaim
Timnat-Héresz Timnat-Szera Tolád Trogillium Tébes Zánoáh Áfek Álús
Ékeskapu Énon Úr-Kaszdim
""".split()}


def _ragos_ban_val(alak):
    """Helyhatározó és társhatározó rag, igazolt névszói/névi tővel, ütközés nélkül."""
    w = alak.lower()
    magok = set()
    if w.endswith(('ban', 'ben', 'val', 'vel')):
        magok.add(w[:-3])
    if w.endswith(('al', 'el')):
        a = _hasonult_nevszo_mag(w)
        if a:
            magok.add(a)
    if not magok:
        return None
    nevek = set()
    if alak[:1].isupper() and w.endswith(('ban', 'ben')):
        for a in magok:
            for c in (a, _hosszitas_vissza(a)):
                if c in _BV_NEV and not KIS.get(c, 0):
                    nevek.add(_BV_NEV[c])
    alapok = set()
    for a in magok:
        for t in (a, _hosszitas_vissza(a)):
            alapok.update((t, _hosszitas_vissza(t)))
            for j in _R_NEV_JEL:
                if t.endswith(j) and len(t) - len(j) >= 3:
                    if j in ('m', 'd') and t[-2:-1] not in _MGH:
                        continue
                    c = t[:-len(j)]
                    alapok.update((c, _hosszitas_vissza(c)))
    koz = alapok & _BV_KOZ
    if len(nevek) + len(koz) != 1:
        return None
    return (next(iter(nevek)), 'nev') if nevek else (next(iter(koz)), 'nevszoi')



# Ötödik kör: lemmatípus-jelöltek az előző családfelmérésből, korpuszos kapuval.
_OT_IGE = tuple("""
ad adakozik adattatik aggat alkalmaz alkudozik alásülylyed avúl
barangol beborít bedug beevez bejár belefú belefúl betelik
betolakodik bezáratik bir bizonyít boldogul bolondoskodik bosszankodik botlik
bujtogat bukkan burkolózik buzgolkodik buzog bámul bánt bántalmaz
bérel bújik búslakodik búsul bűnhődik csapong cselekszik csepereg
csudál csudálkozik csúfkodik csúfolkodik csúfoskodik csügg czirógat cziterázik
czivódik dagaszt dalolgat dicsér dolgoztat duzzad dúslakodik düledezik
dől dőzsöl elavul elbolondít elborzad elenyészik elfeledkezik elfelejt
elfáraszt elhagy elhurczoltatik elijed elindúl ellankad elmul elnyeletik
elnyújtózkodik elolvad eloszlik elprédáltatik elrémül elszakasztatik elsötétedik elsüllyed
elsülyed eltaszít eltaszíttatik eltikkad eltiltatik eltávolodik eltünik elveszíttetik
elvégeződik elárasztatik elégít előtörtet emlittetik emésztetik engedelmeskedik enyészik
epekedik epeszt ered ereszkedik erőszakoskodik erősítget eseng esik
eszik evez ezerszeresedik fajtalankodik fegyverkezik fehérlik felbomlik feldúl
felejtkezik felfakad felháborít feljegyeztetik feljön felkerekedik fellobban felocsudik
feloldódik felriad felsarjaz felvidul felzúdul feszít figyel fogadtatik
fogdos foglalatoskodik foglalkozik folydogál fonódik fosztogat fut futkos
fuvolázik félreáll fénylik fészkel fúj fülel fütyöl fő
főz gerjedezik gerjeszt gyakoroltatik gyaláz gyarapodik gyujt gyújt
gyümölcsözik gyűlik gúnyolódik hadakozik hagy hajlik hajlong hajtatik
halad hall halmoz hamvad hangicsál hanyatlik harczol hatalmaskodik
hazaoszlik helyes hemzseg hinteget hizeleg hiúsul hordatik hordoztatik
hurczol háborog hág hárít hátraszorul házasodik hívogat hízeleg
hízelkedik hömpölyög hörpenget húz húzatik igazgattatik illatozik illik
imádkozik int irattatik irányul iszik javítgattatik jegyez járkál
játszadozik jön jövendölget kalmárkodik kap kapkod kapál kenegetőzik
keresztülszúr kesereg kezeskedik kidől kifoszt kiindul kijelöltetik kijődögél
kiköt kimul kipusztít kirekeszt kirekesztetik kisértetik kitelel kitárul
kiált kiűzetik kohol károg káromkodik káromol kéjeleg kérkedik
kérődzik késik késlekedik készít kíván kóstol kóvályog költ
költetik könnyít könyörög környékez körűláll köszönt követel következik
közeleg küldözget különbözik különszakad lakik lakmározik lankad leborúl
legelészik legyőzetik leirattatik lejön lel lelövöldöz leomlik lep
letelepszik letelik levágattatik leöl liheg lop lovagol lövöldöz
makacskodik mardos megapad megbolondul megborzad megbotlik megdermed megelőz
megerőtlenül megfehéredik megfelejtkezik megfojtatik megfoszt megfélemlik meghanyatlik megharczol
meghasonlik meghiusul megijed megiratik megiszonyodik megittasodik megkedvel megkínoz
meglankad meglapul megmelegszik megmível megnépesít megoldódik megpecsétel megrázatik
megrövidíttetik megrövidül megsegíttetik megsiketül megszerződik megszomorodik megszünik megtompul
megtámadtatik megtántorodik megtér megundorodik megutál megutáltatik megzavarodik megállapodik
megóv megöröködik melegszik melegül mellőztetik menekedik merészkedik merít
metszetik mosakodik mosódik mulat mulatozik mázol múlik működik
nemz nevel nyal nyaral nyargal nyer nyerekedik nyilatkozik
nyiratkozik nyomorgattatik nyomul nyughatatlankodik nyujt nyujtózkodik nyúlik nyű
nélkülöz némul nézeget oktat omlik ordítozik országol ostoroztatik
oszt osztozkodik paskoltatik pezsdűl pillog pironkodik piszkolódik pusztít
pártol példáz ragaszt rajtakap rakodik rejteget rejtőzik rejtőzködik
rendez rendül repdes rimánkodik robog rágalmaz rángatózik rázogat
rémítget rémül részegül rövidíttetik sajdít sajnálkozik sajtol seregel
serken setétül siettet sirattatik sokasul sorakozik szaggattatik szagol
szedetik szegdel szegődik szemlélődik szendereg szeret szikrázik szolgál
szomjazik szomjuhozik szunnyadozik száguldozik számláltatik százszorosodik szédül szétfő
szétmorzsoltatik szétmállik szétporlik szétriad szétromboltatik szétszakadozik szóratik szökdel
szökdös születik szünik szürcsöl sínlődik sír sóhajt sötétül
sülyed tajtékozik tanusít tanúskodik tapint tapogatózik telel telik
teljesedik terpeszkedik terít tetszik tikkad tilt tipor tisztul
tolvajkodik tánczol táplál tátog távozik tör törekszik túlárad
tündököl tünik tüzel udvarol utolér vadászik vagdal varrogat
vegyül verseng vesződik vetődik vidámít vigasztal világít virrad
virraszt virágzik visszatartóztat vitézkedik vonatkozik vág vágatik vágyakozik
válik vállalkozik vásárol védelmez vétkezik vígad vív zajong
zaklat záratik zároltatik zöldül áldozik általgázol árad áradozik
áraszt árt árul ás átal átfúródik ébred ég
él élősködik énekel étkezik ír óhajt öldököl öletik
öltön-ölettetik ömleszt ömlik öregbül öröl örül összetapad összevagdal
összezsugorodik övezkedik özönlik útál üvölt őrizkedik őrködik
""".split())
_OT_NEV = tuple("""
Aczmon Ahirám Ard Arod Aréli Aróer Asera Atróth-Adár
Baala Barnea Bathsua Baál-Gád Baál-Peor Baálzebub Beerseba Bela
Beth-Hajjesimóth Betlehem Beér-Seba Bál-Peór Béth-Horon Béth-Seán Béthfágé Egla
Eláth Emáth Epafróditus Gerson Gérson Haggi Havila Heczron
Heldai Helef Hetlón Hohám Hufám Husim Hámul Hánok
Hélám India Isten-tűzhely Jahleél Jakhczeél Janoáh Jedaja Jezer
Jimna Jogbeha Jupiter Jábes-Gileádbeli Jásub Jéczer Jériót Khéber
Kibrot-thaava Kinneret Kinnerót Knidus Kádes-Barnea Lebona Mahanáim Malkiél
Manoáh Maonita Mikhmethat Mnáson Mákhli Mákir Nemuél Nobah
Ozni Pamfilia Pathrosz Pireám Puva Páltiel Réhuel Réka
Sefon Sefufám Sefám Semida Sikhór Sinár Sittim Soár
Sua Suhám Suthelákh Szárid Sébna Séláh Tahán Tappuah
Temán Thifsa Thirsa Thóla Ákis Ászáf Éczjon-Geber Éngedi
Érán
""".split())
_OT_KOZ = tuple("""
agyonütött ajtófél ajándék alattvaló alexandriabeli alj alkonyat alma
alsó alábbvaló anyaszentegyház arcz asszir asszonyember asszonytárs aszszony
bajtárs baromféle barompásztor barázda bdelliom beszéd beszédű bevétel
bibor bilincs boglár bojtorján boldog borjú borulat ború
bosszútétel bármelyik békeáldozat bűbájos bűnbocsánat csatorna csecs csel
cserépláb csont csuda csudatétel csésze csészeedény csípő csúcs
czirénebeli czitera czédrusfa dal diadalmas doktor domb duda
dögvész dölyfös eb ebéd egybegyűjtött egyedülvaló egyvalamelyik eke
elhívó ellenség elvétel embergyilkos emberszem emlék emlő enmagam
enyészet eperfa erdő erkölcs erőszaktétel esküvő ezeredes ezred
ezüst-kincs ezüstpénz fakadékos falu fejedelemasszony fekély felebarát felekezet
feleség feljövetel felmenetel felvigyázó fenyíték fiútestvér fogház fogságravitel
fonadék fonaték forgócsont frigyláda féltörzs férfitest férfitárs fészek
földszín fölkent fölséges függő főzelék fűszer galagonyabokor galambfi
galambárús garmada gazdaember gazdasszony gerlicze gondoló gyalom gyámoszlop
gyásztor gyáva gyönyör gyötrődő gyümölcsfa gázabeli gúny hadnagy
hadsereg hajlék hajnalhasadta hajótulajdonos hal-kapu halmocska halottidéző hangszer
hangya harcz harczos harmincz has határozat határozó határszél
hegyoldal hetvenhárom hivatalnok holló hágó házacska házas háztető
hívó hörcsög húg idegenkedő időszak igazság innep istenasszony
ivadék juhoknyája jászol játék jóakarat jókedv jószág jóvolt
kalapács kanczellár kapufél karika katona kebel kegyelt kemencze
kenet-olaj kereset kereszt keresztfa kert kettős kihalt kimenetel
kincstár királynő kisded kiválasztatott kocsi kocsis koporsó kor
kormányosmester kormányzó korsó krónika kár késedelem kétségbeesett kíméletes
kín kívülvaló köpeny körülmetélt következő közbeszéd középső küszöb
kőbánya kőmíves kőműves kőpadolat lakó-város lantos lapoczka lapály
lehelet lejtő leviathán leány lisztláng lágyék láncz lángliszt
látnok lépcső macedón madarász magzat malom malomkő mammon
marha megbecsült megfeszített megrabló megtartó menedékváros mese mező
munkatárs mártír másodszülött méreg nadály nagy-tenger nagylelkű nagyranő
nagyszájú napsugár negyednap ninivebeli nyak nyakláncz nyolcz nyomorgató
nyomorodott nyoszolya nyugta nyugágy nyíró nyírő nádas nárdus
nőstényszamár oldalépület orcza orr padlózat pallér paradicsom parancsolat
paripa parittya part paréj pata patikárius piacz pikkely
platán plánta polgár pomagránát pontocska posztó pálcza pálya
pánczél párducz pátriárka reteszrúd rettenetes rokonság ruhatárnok ruta
részestárs rézedény rézrostély róka sajtó sarjadék sidoni skorpió
struczmadár szabados szakasz szakács szakácsné szakáll szarvasmarha szederinda
szegelet szemét-kapu szemöldök szenthajlék szeny szerecsen szerencse sziklabarlang
szivű szoba szolgatárs szombat-esztendő szombatnap szomszéd szomszédasszony szorongató
szálló számkivetett számú szándék szándékos század székhely szérű
szín szó szóródott szövet szülött szőlő szőlőgerézd szőlőhegy
sátor sípos tanácsos tanítványtárs tanító tekintet telek temető
templompersely tengernyelv terpentinfa terv teréh tetem tető tiszt
tizedszedő tojásfehér tornácz tárház téj tömeg tömlöcz törvényismerő
tútor udvarmester undor unoka utcza utód vadkecske vadászat
vakondok varázsló vaskapu vasszerszám velő vendég vendégszeretet venyige
vese vetemedett villám vinczellér viselős vitel váll vállkötő
véghatár vígasság vő zavar zsenge zsinagóga zsír zápor-eső
zúgolyfa ábrázolat ácsmester ágazat ágyas ágyék álnokság árbóczfa
árpaliszt árús áspiskígyó égyiptomi égés ékes ékszer él
élőfa ércz érdemes érettkorú étvágy év ígéző íjjász
ítéletnap íz öcs ölnyi öltöző öntest ösztöke új
újj úrnő útitárs üdv üveg őr ős
""".split())

_OT_NEV_JEL = tuple(sorted(set(_R_NEV_JEL) | {'k', 'itok', 'itek', 'aitok', 'eitek', 'jaitok', 'jeitek'}, key=lambda s: (-len(s), s)))
_OT_IGE_VEG = set(_MAI_VEG) | set(IGEI_ATTEST) | {'a', 'e', 'á', 'é', 'ék', 'ának', 'ének', 'anának', 'enének', 'anak', 'enek', 'onak', 'önnek', 'ik', 'ánk', 'énk'}
_OT_NEV_VEG = set(_HAS_NEV_MAS_VEG) | set(BIRT) | set(RAG) | {'k', 'knak', 'knek', 'kat', 'ket', 'khoz', 'któl', 'ktől'}
_OT_NEV_VEG |= {b+r for b in _OT_NEV_JEL for r in RAG}
_OT_NEV_VEG.discard('i')  # A képzős melléknév nem másik ragozott alak.
_OT_CSALAD = {'nak': 'nak', 'nek': 'nak', 'tól': 'tol', 'től': 'tol', 'hoz': 'hoz', 'hez': 'hoz', 'höz': 'hoz', 'ról': 'rol', 'ről': 'rol'}
_OT_AKTIV = {'nak', 'tol', 'hoz', 'rol'}
_OT_NEV_LEX = {k.lower(): v for k, v in NAGY_BELUL.items()}


def _ot_bizonyitek(lemma, tipus, alak):
    """Önálló lexikonalak vagy két különböző másik ragozott szóalak; input nélkül."""
    c = lemma.lower()
    lex = KIS if tipus != 'nev' else _OT_NEV_LEX
    if lex.get(c, 0):
        return True
    gyok = c[:-2] if tipus == 'ige' and c.endswith('ik') else c
    magok = {gyok}
    if tipus != 'ige':
        if c.endswith('a'):
            magok.add(c[:-1] + 'á')
        if c.endswith('e'):
            magok.add(c[:-1] + 'é')
    veg = _OT_IGE_VEG if tipus == 'ige' else _OT_NEV_VEG
    sajat = _helyesiras_csendes(alak.lower().removesuffix('-é'))
    masok = {t+v for t in magok for v in veg if lex.get(t+v, 0) and t+v != c and _helyesiras_csendes(t+v) != sajat}
    return len(masok) >= 2


def _ot_igealakok(lemma):
    t = lemma[:-2] if lemma.endswith('ik') else lemma
    magok = {t+j for j in _R_IGE_VEG}
    magok |= {t+'j'+v for v in ('a', 'e')}
    # Felszólító mód: t -> ss/s, szt -> ssz/szsz, sz -> ssz/szsz, s -> ss, z -> zz.
    if t.endswith('szt'):
        magok |= {t[:-3]+d+v for d in ('ssz', 'szsz') for v in ('a', 'e')}
    elif t.endswith('t'):
        magok |= {t[:-1]+d+v for d in ('ss', 's') for v in ('a', 'e')}
    elif t.endswith('sz'):
        magok |= {t[:-2]+d+v for d in ('ssz', 'szsz') for v in ('a', 'e')}
    elif t.endswith(('s', 'z')):
        magok |= {t+t[-1]+v for v in ('a', 'e')}
    return {m+r for m in magok for r in ('nak', 'nek')}


# Előre képzett morfológiai index; a lemmák elfogadását a futásidejű korpuszkapu végzi.
_OT_IGE_ALAK = {}
for _ot_l in _OT_IGE:
    for _ot_a in _ot_igealakok(_ot_l):
        _OT_IGE_ALAK.setdefault(_ot_a, set()).add((_ot_l, 'ige'))
_OT_NEV_MAG = {}
for _ot_tip, _ot_ls in (('koz', _OT_KOZ), ('nev', _OT_NEV)):
    for _ot_l in _ot_ls:
        _ot_c = _ot_l.lower()
        _ot_ms = {_ot_c}
        if _ot_c.endswith('a'):
            _ot_ms.add(_ot_c[:-1]+'á')
        if _ot_c.endswith('e'):
            _ot_ms.add(_ot_c[:-1]+'é')
        for _ot_m in _ot_ms:
            for _ot_j in ('',)+_OT_NEV_JEL:
                _OT_NEV_MAG.setdefault(_ot_m+_ot_j, set()).add((_ot_l, _ot_tip))


def _ot_hoz_illeszkedik(mag, rag):
    # Az i/í/é semleges; a legutolsó nem semleges magánhangzó dönt.
    maganhangzok = [c for c in mag if c in 'aáeöőoóuúüű']
    utolso = maganhangzok[-1] if maganhangzok else 'e'
    vegso = next((c for c in reversed(mag) if c in _MGH), 'e')
    vart = 'hoz' if utolso in 'aáoóuú' else 'höz' if vegso in 'öőüű' else 'hez'
    return rag == vart


def _ot_ragos(alak):
    w = alak.lower().removesuffix('-é')
    rag = w[-3:]
    if _OT_CSALAD.get(rag) not in _OT_AKTIV:
        return None
    if rag in ('hoz', 'hez', 'höz') and not _ot_hoz_illeszkedik(w[:-3], rag):
        return None
    parok = set(_OT_NEV_MAG.get(w[:-3], ()))
    if rag in ('nak', 'nek'):
        parok.update(_OT_IGE_ALAK.get(w, ()))
    jeloltek = {(lemma, tipus) for lemma, tipus in parok if
                (tipus != 'nev' or alak[:1].isupper()) and _ot_bizonyitek(lemma, tipus, alak)}
    if len(jeloltek) != 1:
        return None
    return next(iter(jeloltek))


# KU16: névszói tövek, a szótári alak (nem ragozott bemenet) szintjén.
# A birtokos és többes toldalékot az esetrag előtt is felismerjük. A névi
# tő jelölése külön történik, hogy a mondatkezdő nagybetű ne legyen elég.
_KU16_NEVSZOK = frozenset("""
adomány ajtófél atyafi beszéd bízó bűbáj cselekvő dadogó edény ebéd
elbizakodottság elme elsőszülött erősség erőszakoskodó favágó felebarát
felsőruha fügefa gondviselés gonoszság gyűlölő gyümölcs gyülekezet
hajlék hallgató harczoló határ hely helység hirdető hó hullám hódító
idő igazság ismerős istenfélő jegyző jóltévő jószág keresmény kicsiny
kincs köntös követő kívánság kürtölő látó lépés marha megtartó mód
mulató nagyanya nagybátya nap nyoszolya olajfa orcza ország pálcza
palota paráználkodás pitvar pusztító rabló saru sátor szerzemény
szenvedő szarvasmarha szorongató szövő sütő szövevény tanya teve
tiszt tisztátalanság tombolás tornácz trón tömlöcz tömlöcztartó
udvar unoka utcza út útálatosság ünneplés vádoló verő vese vélemény
vígasság zsinagóga zsákmányoló álnokság éhező év ív öl ösvény öv
őrző ősidő űlő öcs szék atyafi szombat szolga láncz czédrusfa
ötvenedes vessző aggastyán alamizsna aczéltűz békó csuda czirénebeli
czitera czédrus-deszka doktor elhívatás erdő fösvény gyepű gyászruha
harcz hintó istálló kedvencz kemencze kemenczehamu koporsó kormánypálcza
körtáncz kérkedő szabados szarvas mindkettő bármelyik egyik mindenik
kilenczedik nyolczadik ötvenedes név negyednap bdelliom lapály méreg
ólálkodó bátya próféczia mérőpálcza szappan szigony szin sörény
szoba szóharcz sövény valóláncz zsír zsinagóga érczfazék élő veszsző üst""".split())
_KU16_NEV = frozenset("""
Abija Amók Benjámin Bilga Eczer Hilkija Hárim Iddó Jedaja Jójárib Lévi
Meliku Merajóth Móadia Perecz Sebania Szallai István Kelemen Araba
Baana Drusilla Rélája Safira Béth-Horon Béth-Seán Jakhczeél Jupiter Khéber""".split())
_KU16_JEL = frozenset(_OT_NEV_JEL) | {
    'é', 'éi', 'éit', 'nk', 'ink', 'im', 'id', 'tok', 'tek', 'tök', 'i',
    'áitok', 'éitek', 'jáitok', 'jéitek', 'uk', 'ük',
    'áid', 'éid', 'áim', 'éim', 'aké', 'eké', 'oké', 'öké', 'áké', 'éké',
    'akéi', 'ekéi', 'okéi', 'ökéi', 'ákéi', 'ékéi',
}
_KU16_ESETRAG = ('nak', 'nek', 'ban', 'ben', 'tól', 'től', 'hoz', 'hez',
                 'höz', 'ról', 'ről', 'ból', 'ből', 'nál', 'nél', 'ra', 're',
                 'vá', 'vé', 'kká', 'kké', 'val', 'vel', 'at', 'et', 'ot', 'öt', 't', 'al', 'el')


def _ku16_nevszoi_magok(lemma):
    t = lemma.lower()
    magok = {t}
    if t.endswith(('a', 'e')):
        # A toldalék előtt a szóvégi a/e megnyúlik. A puszta rövid
        # tő + k nem többes számú alak, hanem külön szó is lehet.
        magok = {t[:-1] + ('á' if t.endswith('a') else 'é')}
    eredm = {t} | {m + j for m in magok for j in ('',) + tuple(_KU16_JEL)}
    if t.endswith('ő'):
        # A birtokos tőváltásban az ő/e váltakozás (a j-s személyjel
        # előtt) más toldalékot nem enged meg a rövidült tövön.
        eredm.update(t[:-1] + 'e' + j for j in ('je', 'jé', 'jei', 'jéig'))
    return eredm


_KU16_MAG = {}
for _ku_tip, _ku_tovek in (('koz', _KU16_NEVSZOK), ('nev', _KU16_NEV)):
    for _ku_lemma in _ku_tovek:
        for _ku_mag in _ku16_nevszoi_magok(_ku_lemma):
            _KU16_MAG.setdefault(_ku_mag, set()).add((_ku_lemma, _ku_tip))


_KU16_UJ_ESET_MAG = {}
for _ku_tip, _ku_tovek in (('koz', set(_OT_KOZ) | set(_BV_KOZ) | set(_R_KOZNEVEK)),
                           ('nev', set(_OT_NEV) | set(_BV_NEV.values()))):
    for _ku_lemma in _ku_tovek:
        for _ku_mag in _ku16_nevszoi_magok(_ku_lemma):
            _KU16_UJ_ESET_MAG.setdefault(_ku_mag, set()).add((_ku_lemma, _ku_tip))


def _ku16_tanuk(lemma, tipus, alak):
    """Különböző korpuszalakok, a teljes hasonulás tanúival együtt."""
    p = lemma.lower()
    lex = KIS if tipus != 'nev' else _OT_NEV_LEX
    if tipus == 'ige':
        magok = {p[:-2] if p.endswith('ik') else p}
        veg = _OT_IGE_VEG
    else:
        magok = {p}
        if p.endswith(('a', 'e')):
            magok.add(p[:-1] + ('á' if p.endswith('a') else 'é'))
        eset = set(_KU16_ESETRAG) - {'al', 'el'}
        veg = _OT_NEV_VEG | eset | {j + r for j in _KU16_JEL for r in eset}
    sajat = _helyesiras_csendes(alak.lower().removesuffix('-é'))
    tanuk = {m + v for m in magok for v in veg
             if m + v in lex and m + v != p and _helyesiras_csendes(m + v) != sajat}
    if tipus == 'ige':
        tanuk.update(a for a in _ku16_igei_alakok(lemma)
                     if a in lex and _helyesiras_csendes(a) != sajat)
    else:
        for m in magok:
            for d, b in _HAS_NEV_BETU.items():
                if m.endswith(b):
                    for r in ('al', 'el', 'á', 'é'):
                        a = m[:-len(b)] + d + r
                        if a in lex and _helyesiras_csendes(a) != sajat:
                            tanuk.add(a)
    return tuple({_helyesiras_csendes(a): a for a in sorted(tanuk)}.values())


def _ku16_bizonyitek(lemma, tipus, alak):
    lex = KIS if tipus != 'nev' else _OT_NEV_LEX
    return bool(lex.get(lemma.lower(), 0)) or len(_ku16_tanuk(lemma, tipus, alak)) >= 2


def _ku16_nevszoi(alak, maradek=None):
    """Esetrag + opcionális jel. Egynél több igazolt tőnél nincs javítás."""
    w = alak.lower().removesuffix('-é')
    # A korábban elkülönített önálló határozószók és hibás hasonulási
    # tőjelöltek továbbra sem kerülhetnek a névszói ágba.
    if w in _HATAROZOSZO_VAL or w in _HASONULT_TEVES:
        return None
    if re.fullmatch(r'(?:huszon|harminc?z?|negyven|ötven|hatvan|hetven|nyolcz?van|kilencz?ven)(?:egy|kettő|három|négy|öt|hat|hét|nyolcz?|kilencz?)', w):
        return None
    parok = set()
    for rag in _KU16_ESETRAG:
        if not w.endswith(rag):
            continue
        mag = w[:-len(rag)]
        if rag in ('kká', 'kké'):
            mag += 'k'
        if rag in ('al', 'el'):
            mag = _hasonult_nevszo_mag(w)
            if not mag:
                continue
        if rag in ('val', 'vel') and mag[-1:] not in _MGH:
            continue
        if rag == 't' and mag.endswith(('d', 'm', 'k')):
            continue  # birtokos személyjel vagy többesjel után kötőhangzó kell
        if rag in ('vá', 'vé') and mag[-1:] not in _MGH:
            continue
        if rag in ('hoz', 'hez', 'höz') and not _ot_hoz_illeszkedik(mag, rag):
            continue
        if maradek is not None:
            m = maradek.lower()
            if m not in (w, _helyesiras_csendes(w), mag, _helyesiras_csendes(mag)):
                # Régies többes birtokos -im/-id/-imat: a korábban -i-n
                # megállt elemzés csak a birtokos szerkezetben nyitható meg.
                if rag not in ('at', 'et', 'ot', 'öt', 't') or not re.fullmatch(
                        re.escape(m) + r'(?:m|d|nk|tok|tek)', mag):
                    continue
        # A birtokos névmást ne elemezzük köznévi tő birtokaként.
        if any(mag == t + j for t in ('övé', 'enyém', 'tiéd', 'miénk', 'tiétek', 'övék')
               for j in ('', 'i', 'ik', 'itok', 'itek', 'im', 'id')):
            continue
        parok.update(_KU16_MAG.get(mag, ()))
        # A régi tőjegyzékeknek a korábban nem kezelt esetragok a
        # termékeny folytatásai, nem új, egyenként felvett alakok.
        if rag in ('ban', 'ben', 'val', 'vel', 'ból', 'ből', 'nál', 'nél',
                   'ra', 're', 'vá', 'vé', 'kká', 'kké', 'at', 'et', 'ot', 'öt', 't'):
            parok.update((t, k) for t, k in _KU16_UJ_ESET_MAG.get(mag, ())
                         if k != 'koz' or len(t) > 4 or mag != t or t in KIS)
    jeloltek = {(t, k) for t, k in parok
                if (k != 'nev' or alak[:1].isupper()) and _ku16_bizonyitek(t, k, alak)}
    # Egy önálló, további saját ragozott alakokkal bíró név t-vége
    # lehet a név része; a hosszabb név nem olvasztható be egy másikba.
    if alak[:1].isupper() and w.endswith('t') and alak in NAGY_BELUL and len(_ku16_tanuk(alak, 'nev', alak)) >= 2:
        jeloltek = {(t, k) for t, k in jeloltek if k != 'nev'}
    # A csak mondatkezdetben előforduló -ra/-re határozószó névszói
    # elemzéséhez a nagybetűtől független használat is szükséges.
    if alak[:1].isupper() and w.endswith(('ra', 're')) and w not in KIS:
        jeloltek = {(t, k) for t, k in jeloltek if k != 'koz'}
    return next(iter(jeloltek)) if len(jeloltek) == 1 else None


# KU16 igei tőjegyzék: szótári alakok, köztük az ikes igék teljes
# címszava. Csak két külön másik igealak vagy önálló címszó igazolhatja.
_KU16_IGEK = frozenset("""
bánt beborít botlik dicsér elégít elfeled futkos hall harczol imádkozik
kipusztít kiált készít könyörög közeleg kényszerít káromol leomlik
megtér merít nemz nyúlik nyujt tilt omlik pusztít születik tanusít
terít udvarol üldöz vétkezik vásárol űz árt örököl öldököl ömlik
gúnyolódik mosódik bedug bir dolgoztat elnyeletik felháborít kapál
kirekesztetik lejön megutál működik némul robog sorakozik vitézkedik
reszket hunyorgat számíttatik tévelyeg fő
""".split())
_KU16_IGE_RAGOK = ('nak', 'nek', 'anak', 'enek', 'ának', 'ének', 'tanak',
                   'tenek', 'ottanak', 'ettenek', 'öttenek', 'anának',
                   'enének', 'nának', 'nének', 'andanak', 'endenek',
                   'ándanak', 'éndenek', 'ték', 'ták', 'ék', 'ák')
_KU16_FELSZ_RAGOK = ('anak', 'enek', 'ák', 'ék', 'am', 'em', 'ad', 'ed',
                     'atok', 'etek', 'on', 'en')


def _ku16_igei_alakok(t):
    mag = t[:-2] if t.endswith('ik') else t
    alakok = {mag + r for r in _KU16_IGE_RAGOK}
    if mag.endswith('t'):
        # A mássalhangzó utáni és az -ít végű t felszólítása: ts.
        alakok.update(mag + 's' + r for r in _KU16_FELSZ_RAGOK)
        if mag[-2:-1] in _MGH:
            alakok.update(mag[:-1] + 'ss' + r for r in _KU16_FELSZ_RAGOK)
    if mag.endswith(('z', 's')):
        alakok.update(mag + mag[-1] + r for r in _KU16_FELSZ_RAGOK)
    alakok.update(mag + 'j' + r for r in _KU16_FELSZ_RAGOK)
    if mag.endswith(('ol', 'el', 'öl', 'og', 'eg', 'ög')):
        rovid = mag[:-2] + mag[-1]
        alakok.update(rovid + r for r in _KU16_IGE_RAGOK)
        alakok.update(rovid + 'j' + r for r in _KU16_FELSZ_RAGOK)
    if t.endswith('mlik'):
        for v in ('o', 'ö'):
            alakok.update(mag[:-1] + v + 'l' + r for r in _KU16_IGE_RAGOK)
    if mag[-1:] in _MGH:
        alakok.update(mag + 'jj' + r for r in _KU16_FELSZ_RAGOK)
    return alakok


_KU16_IGE_ALAK = {}
for _ku_ige in _KU16_IGEK:
    for _ku_al in _ku16_igei_alakok(_ku_ige):
        _KU16_IGE_ALAK.setdefault(_ku_al, set()).add(_ku_ige)
# A -szik-es igék régies v/sz tövű osztálya. A tőosztály tagja csak
# ténylegesen önálló lexikonalak lehet, az ingadozó tőhangzó szabályos.
for _ku_ige in (t for t in KIS if t.endswith('szik') and len(t) > 5):
    _ku_mag = _ku_ige[:-4]
    for _ku_v in ('', 'e', 'o', 'u', 'ü', 'ö'):
        for _ku_r in ('sznak', 'sznek', 'vának', 'vének'):
            _KU16_IGE_ALAK.setdefault(_ku_mag + _ku_v + _ku_r, set()).add(_ku_ige)


# A tárgyas múlt (-ták/-ték) és a régies elbeszélő múlt (-íták/-íték)
# ellenőrzött igei tőosztálya. A többértelmű rövid tövek (pl. mérték,
# elvették) nem tartoznak ide; a tőbizonyíték ellenőrzése változatlan.
_KU16_TARGYAS_IGEK = frozenset("""
elhatároz elhoz elkezd felcserél felvon hoz kivon lát megaláz
megkérdez meglát megtagad megtalál zsákmányol akar alkot aláz
befogad befog bejár beszél beteljesít betölt bezár borít csinál
csúfol dicsőít dob dícsér egybehív ejt elad elbeszél elborít elfoglal
elfog elfordít elhagy elhurczol elkerül elkészít ellep ellop ellát
elmond elnevez elolvas elpusztít elrendel eltemet elveszít elváltoztat
elvégez elzár elámít elítél előhoz elűz emel emleget enged erősít
fedez fed felbérel feldúl felel felemel felindít felszed felállít
feléget fertőztet feszít fizet fogad fog győz gyűjt gyűlöl hagy
hallgat helyez helyreállít hint hirdet hordoz hord háborgat hány
hív húz igazgat imád indít ingerel ismer jelent jár kap kedvel
ken keres kerget kezd kiad kihoz kihány kiszed kivág kérdez kér
készít kímél körülfog körüljár köszönt kötelez követ küld
lecsendesít legeltet legyőz lehúz lerombol letép letör lever
levezet levág leöl magasztal megcsal megcsókol megerősít megfenyít
megfertéztet megfertőztet megfeszít megfog megfőz meggyaláz
megháborít meghív megismer megitat megizen megkérdez megkészít
megkötöz megkövez megmond megmos megmutat megnyer megnéz
megparancsol megragad megsegít megsemmisít megszabadít megszeg
megszentel megszeplősít megszámlál megszólít megtapod megtisztít
megtud megtámad megtölt megtör megver megvizsgál megáldoz
megéget megépít megír megízlel megöl megútál megüresít megőriz
metél mond mos mível művel nevel nevez nyomorgat nyír prédikál
rabol remél rendel sanyargat segít sirat szaggat szentel szenved
szeret szerez szidalmaz szolgál szorongat számlál szétszór széttör
szólít tagad talál tartóztat tekint teljesít temet tisztel tud
tép tölt tör tűz utólér ver vezet visszahoz visszanyer von vág
változtat vár végez vél vív zár zúz áldoz állít átad éget ékesít
énekel épít ítél öltöztet önt összegyűjt összeszed összetör
övez üldöz ültet őriz
""".split())
for _ku_ige in _KU16_TARGYAS_IGEK:
    for _ku_al in _ku16_igei_alakok(_ku_ige):
        if _ku_al.endswith(('ták', 'ték', 'tsék', 'íták', 'íték')):
            _KU16_IGE_ALAK.setdefault(_ku_al, set()).add(_ku_ige)


def _ku16_igei(alak, maradek):
    w = alak.lower().removesuffix('-é')
    m = maradek.lower()
    if m not in (w, _helyesiras_csendes(w)) and not (w.startswith(m) and m.endswith(('zza', 'zze'))):
        return None
    tovek = set(_KU16_IGE_ALAK.get(w, ()))
    # A lehetőségi képző a szótári alak része marad, az alapige külön.
    m = re.fullmatch(r'(.{2,})(hat|het)(?:nak|nek|ának|ének|nának|nének)', w)
    if m:
        tovek.add(m.group(1) + m.group(2))
    m = re.fullmatch(r'(.{2,})(has|hes)s(?:anak|enek)', w)
    if m:
        tovek.add(m.group(1) + m.group(2)[:-1] + 't')
    jeloltek = {t for t in tovek if _ku16_bizonyitek(t, 'ige', alak)}
    return next(iter(jeloltek)) if len(jeloltek) == 1 else None


def to(alak):
    """A korábbi elemzés után az igazolt ragos tőcsaládokat is vizsgálja."""
    t = _to_alap(alak)
    if (_VALTOZAT in ('C', 'CK') and not any(n[0] in ('K', 'X') for n in _NYOM)):
        valtozatlan = t.lower() == alak.lower()
        if valtozatlan:
            uj = _ragos_nak_nek(alak)
            if uj:
                ertek, tipus = uj
                _NYOM.append(('N' if tipus == 'nev' else 'M', 'ragos -nak/-nek', None))
                return ertek
        # A puszta helyesírási normalizálás még nem tövezés (kőedénynyel → kőedénnyel).
        csak_normalizalt_hasonulas = (alak.lower().endswith(('al', 'el')) and
                                     _hasonult_nevszo_mag(alak.lower()) is not None and
                                     t.lower() == _helyesiras_csendes(alak.lower()))
        if valtozatlan or csak_normalizalt_hasonulas:
            uj = _ragos_ban_val(alak)
            if uj:
                ertek, tipus = uj
                _NYOM.append(('N' if tipus == 'nev' else 'M', 'ragos -ban/-ben, -val/-vel', None))
                return ertek
    # A csak helyesírásilag változott ragos alak még nem kapott szótári tövet.
    if (_VALTOZAT in ('C', 'CK') and not any(n[0] in ('K', 'X') for n in _NYOM)
            and t.lower() in (alak.lower().removesuffix('-é'), _helyesiras_csendes(alak.lower().removesuffix('-é')))):
        uj = _ot_ragos(alak)
        if uj:
            ertek, tipus = uj
            _NYOM.append(('N' if tipus == 'nev' else 'M', 'ragos ötödik kör', None))
            return ertek
    if (_VALTOZAT in ('C', 'CK') and len(alak) > 5 and not any(n[0] in ('K', 'X') for n in _NYOM)):
        uj = _ku16_nevszoi(alak, t)
        ige = _ku16_igei(alak, t)
        if uj and not ige and uj[0].lower() != t.lower():
            ertek, tipus = uj
            _NYOM.append(('N' if tipus == 'nev' else 'M', 'ragos KU16 névszó', None))
            return ertek
        if ige and not uj and ige.lower() != t.lower():
            alap = _alapige(ige)
            if alap and alap != ige:
                _NYOM.append(('A', alap, None))
            _NYOM.append(('M', 'ragos KU16 ige', None))
            return ige
    return t



# KU16 folytatás: lexikális tövek, a teljes inflexiós paradigma
# (nem a bemeneti alakok és a lemmák megfeleltetése).
_KU16B_PL_KOZ = frozenset("""
hála háló kígyó pálmaág szikla ajtófélfa ajtó ajtónálló akadály akol juhakol mandragóra-bogyó hamvvevő bél
anya apró aranyeszköz aranyszerszám aróma asszonyka asszonynép atya
bakkecske barátságos berek beteges bojt bojtorján borzbőr bujdosó
bánkódó békefeltétel béles búzaszem bűvszer csecsszopó cseléd
csodajel csonkabonka csonka csudadolog cséplőszerszám csóva
csúszómászó czerimónia czédrus darázs deszka dárda efféle
ellenszegülő előkelőbb előkelő előljáró ereklye erő esztendő ész eső
falka faág felhő felkelő felügyelő fenyőfa fitestvér folyó fátyol
fürj füstoszlop főhely fűszerszám fű fűzgaly gabonakalangya galy
gyerkőcz gyertyatartó gyolcsing gyámol gyászének gyönge gépezet
gödölye gúzs hajó hegedű hitszegő holdacska holdkóros holttetem
horgocska horog hurok hártya hívő ifjabb igazgyöngy igazszívű ige
illatszer ilyenféle ivótárs java jövendölő jövendő jövő kacs
kalács kamara kancsó kapu kapa karláncz karperecz kastély kecske
kehely kopja kormány korona korál kosbőr kovács kút kád kézíjjas
kötelék kötény kőhalom kőisten kőszikla kőtábla lakatos lap lapát
legelőhely legelő lepény leselkedő levő lévő leánytestvér lomb
lábláncz lábravaló lámpa lárma lázadó medencze megmaradó
mosdómedencze munka mécs nap-oszlop napocska nazir néma néző
nőtestvér odajáruló olajfakert olajpatak olló orrperecz ostromtorony
parázna perecz pogácsa próféta pálmafa pálmalomb párta páva rab
rabszolga ragaszkodó rejtekhely rekeszték rendetlen robotmester
robotos romladék roskadozó ruhadarab ruha rézműves rézoszlop
rézpaizs rókafi seregvezér serleg skárlátczikk szabadító szemes
szemérem szolgáló szóró szökevény szőlőfürt szőlőmíves szőlőműves
szőlőskalács szőlőszem szűkölködő sánta sütemény takaró tamariskusfa
tanácsadó teherhordó temjénező tenyér teráf testű tiszttartó tiszta
trombita tudó tájék tárna tömlő törvénytevő tükör ujj vadfügefa
vadállat való vas-zár vasedény vasmacska vasszarv vaszár versengő
veszte vezető vigasztaló vigyázó vizelet vád vágó-juh védőeszköz
vétkező vígasztaló vízcsepp zöldségféle ágacska árok árva ébenfa
észak íge írástudó ördöngös útonjáró ülő ülőszék ünősajt üst
csengettyű drágakő elefántcsont-szaru tanu tanú válú árú ércz-kapu in
""".split())
_KU16B_PL_NEV = frozenset("""
Anák-fi Avveus Béth-Réhóbbeli Gessureus Hittheus Kadmoneus Keréteus
Kerúb Maonita Refeus Sídoni Zsidó Zuzeus Lévita Sadduczeus
Girzeus
""".split())

# A hangzóvesztő/nyúló tőosztályok tőváltozatai. Összetett szóra
# ugyanez az utótagi minta érvényes; nem teljes ragozott bemenetek.
_KU16B_TOVALTO = dict(TOVALTO, **{
    'akl':'akol', 'berk':'berek', 'kelyh':'kehely', 'kut':'kút',
    'halm':'halom', 'majm':'majom', 'hurk':'hurok', 'horg':'horog',
    'bel':'bél', 'műv':'mű', 'szemérm':'szemérem', 'tükr':'tükör', 'borj':'borjú', 'szobr':'szobor', 'fi':'fiú', 'szav':'szó', 'lelk':'lélek', 'szeker':'szekér', 'esz':'ész', 'ifj':'ifjú', 'magv':'mag', 'kötel':'kötél', 'nev':'név', 'közepi':'közép', 'öcsé':'öcs', 'gyomr':'gyomor', 'mez':'mező', 'vize':'víz',
    'árk':'árok', 'tenyer':'tenyér', 'hamv':'hamu', 'bels':'belső', 'bens':'benső',
    'jav':'java', 'veszt':'veszte', 'fűv':'fű',
    'közep':'közép', 'sepr':'seprő', 'bátyj':'bátya', 'birá':'biró', 'fogly':'fogoly', 'körm':'köröm',
})
_KU16B_NEVEK = set()
_KU16B_SZAVAK = set()
if os.path.exists(_LEX):
    with open(_LEX,encoding='utf-8') as _ku16b_f:
        for _ku16b_l in _ku16b_f:
            if _ku16b_l.startswith('#') or _ku16b_l.startswith('alak\tkisbetus'):
                continue
            _ku16b_a,_ku16b_k,_ku16b_b,_ku16b_n = _ku16b_l.rstrip('\n').split('\t')
            if _ku16b_a[:1].isupper():
                _KU16B_NEVEK.add(_ku16b_a.lower())
            if int(_ku16b_k) or (int(_ku16b_n) and not int(_ku16b_b)):
                _KU16B_SZAVAK.add(_ku16b_a.lower())

_KU16B_ES = ('nak','nek','ban','ben','ból','ből','ra','re','nál','nél','hoz','hez','höz',
              'ról','ről','tól','től','ba','be','on','en','ön','ig','ért','val','vel','vá','vé',
              't','at','et','ot','öt')
_KU16B_JE = ('a','e','ja','je','am','em','om','öm','ad','ed','od','öd','m','d',
             'unk','ünk','nk','atok','etek','otok','ötök','tok','tek','tök',
             'uk','ük','ok','ök','jok','jök','juk','jük','é','éi')

def _ku16b_fold(t):
    return _helyesiras_csendes(t.lower()).translate(str.maketrans('óíú','oiu'))

_KU16B_FOLD_SZAVAK={}
_KU16B_FOLD_NEVEK={}
for _ku16b_d,_ku16b_lex in ((_KU16B_FOLD_SZAVAK,_KU16B_SZAVAK),(_KU16B_FOLD_NEVEK,_KU16B_NEVEK)):
    for _ku16b_x in sorted(_ku16b_lex):
        _ku16b_d.setdefault(_ku16b_fold(_ku16b_x),[]).append(_ku16b_x)

def _ku16b_tomagok(t):
    t=t.lower()
    magok={t}
    if t.endswith(('a','e')):
        magok.add(t[:-1]+('á' if t.endswith('a') else 'é'))
    for g,l in _KU16B_TOVALTO.items():
        if t.endswith(l):
            magok.add(t[:-len(l)]+g)
    return magok

def _ku16b_maghossz(t):
    return t[:-1]+('á' if t.endswith('a') else 'é') if t.endswith(('a','e')) else t

def _ku16b_nev_magok(t):
    """A tő, a többes jel, a birtokos személyjel, a többes birtokjel."""
    gy=_ku16b_tomagok(t)
    pl=set(); poss=set(); ppos=set()
    for m in gy:
        n=_ku16b_maghossz(m)
        if m[-1:] in _MGH:
            pl.add(n+'k')
            if m.endswith(('i','ű','ú')): pl.update(n+j for j in ('ak','ek'))
            ppos.update(n+j+v for j in ('i','ji') for v in ('','m','d','k','nk','tok','tek'))
            if m.endswith(('fi','fiú')):
                ppos.update(n+j+v for j in ('ai','ei') for v in ('','m','d','k','nk','tok','tek'))
        else:
            pl.update(m+j for j in ('ak','ek','ok','ök'))
            ppos.update(m+j+v for j in ('ai','ei','jai','jei','i') for v in ('','m','d','k','nk','tok','tek'))
        poss.update(n+j for j in _KU16B_JE if not (t.lower()=='mag' and m==t.lower() and j in ('uk','unk','atok','ok','otok')) and (n[-1:] in _MGH or j not in ('m','d','nk')) and not (m.endswith('v') and t.lower().endswith(('u','ú','ó')) and j in ('ad','ed','am','em')))
    # A szóvégi birtokos a/e az esetrag előtt is megnyúlik.
    poss |= {_ku16b_maghossz(m) for m in poss}
    if t.lower().endswith('ő'):
        poss |= {t.lower()[:-1]+'e'+j for j in ('je','jé','jei')}
    if t.lower().endswith(('a','e')):
        poss |= {t.lower()+j for j in ('é','éi','éik','éit')}
    poss |= {m+'é' for m in pl}
    return gy,pl,poss,ppos

def _ku16b_esetalak(m,r):
    if r in ('val','vel','vá','vé') and m[-1:] not in _MGH:
        # A többjegyű mássalhangzós tővégen a teljes és rövid kettőzés.
        return {m[:-len(k)]+d+r[1:] for d,k in _HAS_NEV_BETU.items() if m.endswith(k)}
    if len(m)>1 and r and m[-2:]==r[0]*2:
        return {m+r[1:]}
    return {m+r}

def _ku16b_nev_tanuk(t,tipus,a):
    lex=_KU16B_NEVEK if tipus=='nev' else _KU16B_SZAVAK
    gy,pl,ps,pp=_ku16b_nev_magok(t)
    magok=gy|pl|ps|pp
    al=magok|{b for m in magok for r in _KU16B_ES for b in _ku16b_esetalak(m,r)}
    sajat=_ku16b_fold(a.removesuffix('-é'))
    # Rövid-hosszú i/o/u váltás külön alakot nem igazol, de más ragozást igen.
    foldlex=_KU16B_FOLD_NEVEK if tipus=='nev' else _KU16B_FOLD_SZAVAK
    result={x for y in al for x in foldlex.get(_ku16b_fold(y),()) if _ku16b_fold(y) not in (sajat,_ku16b_fold(t))}
    if t.lower().endswith(('ó','ő')):
        mag=t.lower()
        result={x for x in result if (_ku16b_fold(x[:len(mag)])==_ku16b_fold(mag) and x[len(mag)-1:len(mag)]==mag[-1:]) or any(x.startswith(y+'e') for y in gy if y!=mag)}
    return tuple({_ku16b_fold(x):x for x in sorted(result)}.values())

def _ku16b_bizonyitek(t,tipus,a):
    lex=_KU16B_NEVEK if tipus=='nev' else _KU16B_SZAVAK
    return t.lower() in lex or (tipus=='koz' and t.lower() in globals().get('_KU16B_REGEN_NAGY_KOZ',()) and t.lower() in _KU16B_NEVEK) or len(_ku16b_nev_tanuk(t,tipus,a))>=2

# Családi szótőjegyzékek: minden alakot a szokásos toldalékok szorzata
# generál; nincs az eredeti hibajegyzékből átvett alak→lemma-kulcs.
_KU16B_PP_KOZ = frozenset("""
ajak beszéd csont ellenség erősség eszköz feleség fiú harag ház kéz kicsiny lélek leány mű nap nagy nemzetség panasz szabadítás szekér szem szó szolga sereg tag tanács testvér út végzés öröm áldozat víz bél erős attyafi felsőruha figefa fog folyás folyó folyóvíz férj fül halott holttest homlokszíjj ifjú iga imádság in italáldozat juh kiáltás kép kötél lakhely lakóhely lámpás mag maradék mező mivolt mondás név nyomorúság nyáj néne nővér olajkert pap prédáló reménység seb segítség szolgálat szomorúság szárny szőlő tanu teendő támadó térd tűzifa undokság utócsapat vég zsák zár árú ének öcs öltözék örökség újj üdvözlet üldöző őrtorony ész halál szárazföld
 derék oltár java vetemény ajtó atya baj barázda betegség bizonyság borjú
bálvány bűn cselekedet erszény erő eskü fegyver fogadás fogoly
férfi főember gondolat gyermek gyöngy hal háló hárfa ház háznép
ige isten jel kapu karika kar kecske kenyér király kárpit könyhullatás
könyv köröm ló láb magaslat marha meny munka nőtestvér
oszlop paizs patak per próféta pénz robotos ruha sereg sor szarvasmarha
szem szenthely szolgáló szántóföld szántóvas szív sír takaró tanítvány
teher test teve tized törvény ujj város égőáldozat újhold ünnep áldozat
árva ékesség ételáldozat íge ítélet öltözet övé özvegy előljáró
bajusz fogyatkozás idvesség készség kivánkozás mell leánytestvér
temjénező vigasztalás vizelet zúgolódás öcs szorongató falu
ezüst kard akarat bűn csemete drágaság dárda emlő fej
ajtófélfa biró berek drágakő szaru szarv halom bánat búsulás cziprus
""".split())
_KU16B_REGEN_NAGY_KOZ=frozenset('bdelliom'.split())
_KU16B_ES_KOZ = frozenset("""
ajak beszéd csont ellenség erősség eszköz feleség fiú harag ház kéz kicsiny lélek leány mű nap nagy nemzetség panasz szabadítás szekér szem szó szolga sereg tag tanács testvér út végzés öröm áldozat cziprus bálványáldozat előmenetel pőröly magyarázat megtartás rejtek összeg kilencz borjú víz bánat búsulás gondolat hal látszat felsőruha figefa fog folyás folyó folyóvíz férj fül halott holttest homlokszíjj ifjú iga imádság in italáldozat juh kiáltás kép kötél lakhely lakóhely lámpás mag maradék mező mivolt mondás név nyomorúság nyáj néne nővér olajkert pap prédáló reménység seb segítség szolgálat szomorúság szárny szőlő tanu teendő támadó térd tűzifa undokság utócsapat vég zsák zár árú ének öcs öltözék örökség újj üdvözlet üldöző őrtorony halál szárazföld vigasztaló iszap orvosság szín jövendő kosbőr medencze igazszívű gondoló hívó sarczoltató készítő felavatás bajtárs csináló szivű folyam némelyik
könny java kisértet negyednap ajtófél ajtó atya baromféle belső betegség bibor biró
boldogság bosszú béketűrés börtön bűn cselekedet csúf deszka
drágagyöngy ebéd első elvétel ész falu fegyver felhő folyó férfi
fősütőmester gyermek gyertyatartó gyomor gyógyítás gyűlölő görbe gúny
hallgatás halom hamu hulla hálaáldozat ház hívság imádkozás kapu kar
kecske közösség kőtábla lapály legelő láb lévő martalék mell munka
mészárszék nemzedék nyoszolya okoskodás palota perem próféta
pártütés ruha ruházat szidalmazás szikla szólás szülés sír tett
tudatlanság való veszte vetemény választás vár város vékony áldozat
égőáldozat énekszó észak íge írástudó üst üstök
czirénebeli doktor bdelliom bátya képtelen menthetetlen mértékletlen
teve törő ólálkodó hónapos aggastyán nagynéne nagybátya közép
seprő benső aczéltűz hintó kemenczehamu kormánypálcza czédrus-deszka
kedvencz szóharcz szövevény sörény varsalék varsa érczfazék
baj ezüst isten fej berek borzbőr drágakő felsőruha dárda
atyafi attyafi bálvány fogoly hárfa olajfa gyűlölet reménység szarvasmarha
""".split())
_KU16B_ES_NEV = frozenset('Cziprus Czirénebeli Kibrot-thaava Béth-Seán Jakhczeél Jupiter Khéber Szerelmes Lévi Lévita Zsidó Abija Amók Araba Baana Drusilla Meliku Merajóth Móadia Rélája Safira Sebania Ékeskapu Onó-völgy'.split())
_KU16B_T_KOZ = frozenset("""cziprus bálványáldozat előmenetel pőröly ülőszék hajtás tartózkodás összeg üst szék bél szárazföld iszap orvosság gyászének kénkő malomkő nyolczvan szín üdvözlet bosszú hívság villám belső börtön ebéd falu fősütőmester gyanta gyomor hallgatás hamu hideglelés kemenczehamu kocsi könyhullatás lencse leviathán megütközés máglya perem pálya pártütés szombat-esztendő század szólás temjén tenyér veszte választás érzés összeesküvés ösztöke üstök váltság fiúság eredet üdvözlet teendő forma arcz orcza bajtárs seprő halom""".split())
_KU16B_KKA_KOZ = frozenset("""beszélő bujdosó bújdosó dárda előljáró ezeredes felügyelő gyermektelen halkabb hívő jobbágy keményebb készséges kígyó kőhalom kővágó legelő méltó neves parázna puszta példakép salak sarló szemétdomb szidalmas szálka síma tiszttartó tiszta tizedes társ vigyázó változó vízhordó árva zsidó keserű adófizető örökség""".split())

_KU16B_NOM = {}
def _ku16b_nom_index(t,tipus,csalad):
    g,p,s,b=_ku16b_nev_magok(t)
    if csalad=='pl0':
        parok=((m,'') for m in p)
    elif csalad=='pl':
        parok=((m,r) for m in p for r in ('at','et'))
    elif csalad=='pp':
        parok=((m,r) for m in b|s for r in ('t','at','et','ot','öt'))
    elif csalad=='es':
        parok=((m,r) for m in g|p|s|b for r in _KU16B_ES if r not in ('t','at','et','ot','öt') and not (m in g and r in ('en','on','ön')))
    elif csalad=='kka':
        parok=((m,r) for m in g|p|s|b for r in ('vá','vé'))
    else:
        parok=((m,r) for m in g|s for r in ('t','at','et','ot','öt'))
    for m,r in parok:
        for a in _ku16b_esetalak(m,r):
            if a!=t.lower():
                _KU16B_NOM.setdefault(a,set()).add((t,tipus,csalad,m))

for _ku16b_tip,_ku16b_cs,_ku16b_tov in (
        ('koz','pl0',frozenset('képtelen menthetetlen mértékletlen némelyik'.split())),('koz','pl',_KU16B_PL_KOZ),('nev','pl',_KU16B_PL_NEV),
        ('koz','pp',_KU16B_PP_KOZ), ('koz','es',_KU16B_ES_KOZ),
        ('nev','es',_KU16B_ES_NEV), ('nev','t',_KU16B_ES_NEV), ('koz','t',_KU16B_T_KOZ),
        ('koz','kka',_KU16B_KKA_KOZ)):
    for _ku16b_t in _ku16b_tov: _ku16b_nom_index(_ku16b_t,_ku16b_tip,_ku16b_cs)

def _ku16b_nevszoi(alak,maradek):
    w=alak.lower().removesuffix('-é')
    if w in _HATAROZOSZO_VAL or w in _HASONULT_TEVES: return None
    v=maradek.lower()
    if any(t==v for t,b in _KU16B_IGE_INDEX.get(w,())) or (w in {v+'nak',v+'nek'} and _ige_to_j(v)==v): return None
    if re.fullmatch(r'(?:huszon|harminc?z?|negyven|ötven|hatvan|hetven|nyolcz?van|kilencz?ven)(?:egy|kettő|három|négy|öt|hat|hét|nyolcz?|kilencz?)',w): return None
    jel=set()
    for t,k,cs,m in _KU16B_NOM.get(w,()):
        if k=='koz' and (maradek[:1].isupper() and v!=w or NAGY_BELUL.get(alak,0) and w not in KIS):
            continue
        if k=='nev' and not alak[:1].isupper():
            continue
        if v!=t.lower() and v in (_KU16B_PL_KOZ|_KU16B_PP_KOZ|_KU16B_ES_KOZ|_KU16B_T_KOZ|_KU16B_KKA_KOZ) and v in _KU16B_SZAVAK:
            continue
        if _helyesiras_csendes(t.lower())==_helyesiras_csendes(v):
            # Egy már helyes lemma nem nyitható meg egy másik tőre.
            return None
        if _helyesiras_csendes(v) not in {_helyesiras_csendes(x) for x in (w,m)}:
            # Megállt birtokos jel vagy többes jel: a mai csonk legyen
            # ténylegesen ugyanennek a tőnek a paradigmájában.
            g,p,s,b=_ku16b_nev_magok(t)
            if _helyesiras_csendes(v) not in {_helyesiras_csendes(x) for x in g|p|s|b}:
                if not (w.startswith(v) and any(_helyesiras_csendes(v)==_helyesiras_csendes(m+'t') for m in b|s)):
                    continue
        if _ku16b_bizonyitek(t,k,alak):
            jel.add((t,k))
    # Mondatbelseji nagybetű és saját névi paradigma esetén a névi
    # jelölt elsőbbséget élvez az azonos betűs köznévvel szemben.
    nevek={j for j in jel if j[1]=='nev'}
    if NAGY_BELUL.get(alak,0) and len(nevek)==1: return next(iter(nevek))
    return next(iter(jel)) if len(jel)==1 else None


# A felszólító és régies múlt igei tőosztályai. Az ikes alak a
# szótári alakban megmarad; a megfelelő tőmaghoz mód- és személyrag jár.
_KU16B_IGEK_ZZ = frozenset("""
bízik emlékezik igyekezik tanácskozik tudakozik távozik ajándékoz
befedez bevégez csodálkozik dolgozik ellenkezik elrejtőzik eltávozik
elvégez esedezik fedez gyülekezik hadakozik hordoz húz kihoz
kötelez lakozik lekötelez megemlékezik megjelent megkérdez megnéz
megért megőriz osztozik szidalmaz szomjúhozik tartozik tűz
vigadozik várakozik öltözik ért ölettetik öntöz
""".split())
_KU16B_IGEK_NAK = frozenset("""gúnyolódik mosódik alhat elnyeletik eszik fekszik iszik kirekesztetik megnyugszik működik nyugszik sorakozik vágattatik bir hisz kapál lejön megutál némul tesz él hamvad elrémül buzgolkodik buzgólkodik elindúl ellankad fogadtatik hizeleg hívogat hízelkedik irattatik leborúl letelik lovagol megharczol pártol szedetik telel tünik utolér hazamegy rekesztetik összetöretik vonatik""".split())
_KU16B_IGEK_MULT = frozenset("""bemárt elront elborít eltévelyít felgyújt hall megtart ont betölt bocsát borít bosszant dicsőít ejt elcsábít elfordít elkezd elküld elkülönít elmond elpusztít elveszt elvet előszólít felakaszt felnyit felállít fentart feszít fordít függeszt gyujt gyűjt hajt bevesz bujdostat bír bíz cselekszik megcselekszik elrejt elvesz elámít előhoz emészt felvesz felvet fél fölkelt hisz hoz ihat illet indít jelent kedvel kihoz kísért levesz levet megemészt megint megjelent megkap megkezd megért mondhat munkál mível művel nemz nevel rak szabadíthat tekint tesz vesz vihet visszahoz állat ért elhoz kerít kezd kiirt kiküld kiált kiönt kényszerít készít köszönt köt leköt leront megerősít megfeszít meghall megkeményít megment megmond megold megront megszabadít megszeplősít megszáll megtanít megtisztít megvakít megvet megvidámít megvilágosít megépít metsz mond nyujt oszt pusztít ront segít szaporít szorít száll szól tanít tart teljesít terít tettet tölt veszt vet választ áll állít ékesít épít önt dúl feldúl körülfog lerombol felháborít""".split())
_KU16B_IGEK_T = frozenset("""hazamegy megútál elfoglal fölnevel gerjed meghasad megijed szalad érlel elszárad becsül bérel búsul egybegyűl harczol hasad kohol kürtöl lankad meghátrál megken megszólal nevel olvad szakad trombitál táplál örököl összegyűl elfog elszéled lesujt meggörnyed titkol kifoszt gyötretik ad""".split())
_KU16B_IGEK = _KU16B_IGEK_ZZ | _KU16B_IGEK_NAK | _KU16B_IGEK_MULT | _KU16B_IGEK_T
# Rendhagyó igetőosztályok tőmagjai (nem teljes ragozott bemenetek).
_KU16B_IGE_TOVALTO = {
    'fekszik':('feksz','feküsz','feküv'), 'nyugszik':('nyugsz','nyugosz','nyugov','nyugv'),
    'alszik':('alsz','alusz','alv'), 'eszik':('esz','ev','egy','en','et'),
    'iszik':('isz','iv','igy','it'), 'vesz':('vesz','vev','vegy','vet'),
    'tesz':('tesz','tev','tegy','tet','teénd'), 'hisz':('hisz','hiv','hí','hit','hiend'),
    'visz':('visz','viv','vigy','vit'), 'megy':('megy','men','mén'),
    'jön':('jön','jő','jöv'), 'cselekszik':('cseleksz','cseleked','cselekv'),
}
def _ku16b_ige_magok(t):
    m=t[:-2] if t.endswith('ik') else t
    g={m}
    for l,ms in _KU16B_IGE_TOVALTO.items():
        if t.endswith(l):
            g.update(t[:-len(l)]+x for x in ms)
    return g

_KU16B_FELSZ=('am','em','ad','ed','on','en','ön','anak','enek','atok','etek','átok','étek','ák','ék','ak','ek','nak','nek','unk','ünk','uk','ük','a','e')
_KU16B_NAK=('nak','nek','anak','enek','ának','ének','nának','nének','anának','enének',
             'tanak','tenek','ottanak','ettenek','öttenek','andanak','endenek','ándanak','éndenek')
_KU16B_MULT=('ták','ték','ották','ették','ötték','ák','ék')
_KU16B_T=('t','tt','ott','ett','ött')
def _ku16b_felsz_magok(m):
    fel={m+'j'}
    if m.endswith('t'):
        fel.add(m+'s')
        if m[-2:-1] in _MGH: fel.add(m[:-1]+'ss')
    if m.endswith(('z','s')):
        fel.add(m+m[-1])
    if m.endswith(('sz','dz')):
        fel.add(m[:-1]+m)
    # A felszólító j nélküli, rendhagyó gy-tövű alak.
    if m.endswith('gy'):
        fel.add(m)
    return fel

def _ku16b_ige_tanuk(t,a):
    gy=_ku16b_ige_magok(t)
    veg=set(_OT_IGE_VEG)|set(_KU16B_NAK)|set(_KU16B_MULT)|set(_KU16B_T)|{
        'ták','ték','tunk','tünk','tak','tek','tatok','tetek','tátok','tétek',
        'tam','tem','tad','ted','ta','te','tuk','tük','tatott','tetett','tattak','tettek',
        'ni','ani','eni','va','ve','ván','vén','ik','ék','ák'}
    forms={m+r for m in gy for r in veg}
    if t.endswith('megy'):
        # A mén tő elbeszélő múltú egyes számú alakja.
        forms.add(t[:-4]+'mén'+'e')
    forms.update(m+r for g in gy for m in _ku16b_felsz_magok(g) for r in _KU16B_FELSZ)
    # Régies alanyi és tárgyas ragozás, az összetett tő alakja is
    # a tényleges korpuszban keresendő.
    sajat=_ku16b_fold(a.removesuffix('-é'))
    result={x for y in forms for x in _KU16B_FOLD_SZAVAK.get(_ku16b_fold(y),())
            if _ku16b_fold(y) not in (sajat,_ku16b_fold(t))}
    return tuple({_ku16b_fold(x):x for x in sorted(result)}.values())

def _ku16b_ige_biz(t,a):
    return t in _KU16B_SZAVAK or len(_ku16b_ige_tanuk(t,a))>=2

_KU16B_IGE_INDEX={}
def _ku16b_ige_index(t,cs):
    gy=_ku16b_ige_magok(t)
    result=set()
    if cs=='zz':
        result={(m+r,'') for g in gy for m in _ku16b_felsz_magok(g) for r in _KU16B_FELSZ}
    if cs=='nak':
        eredeti=t[:-2] if t.endswith('ik') else t
        magok={m for m in gy if m==eredeti or not m.endswith(('t','gy'))}
        result={(m+r,'') for m in magok for r in _KU16B_NAK}
        result.update((m+r,'') for g in gy for m in _ku16b_felsz_magok(g) for r in ('anak','enek'))
        # A feltételes n jele és a régies elbeszélő múlt.
        result.update((m+r,'') for m in magok for r in ('nának','nének','ának','ének'))
        if t.endswith('megy'):
            result.add((t[:-4]+'mén'+'e',''))
    if cs=='mult':
        result={(m+r,'') for m in gy for r in _KU16B_MULT if not (m==t and m.endswith('vet') and m[:-3]+'vesz' in _KU16B_IGEK_MULT and r in ('ták','ték')) and not (m!=t and m.endswith('t') and r in ('ották','ették','ötték'))}
    if cs=='t':
        for m in gy:
            for r in _KU16B_T:
                b=m+r
                result.add((b,b))
                result.update((b+j+e,b) for j in ('ak','ek','ok','ök') for e in ('at','et','ká','ké'))
    for a,b in result:
        if a!=t: _KU16B_IGE_INDEX.setdefault(a,set()).add((t,b))

for _ku16b_cs,_ku16b_tov in (('zz',_KU16B_IGEK_ZZ),('nak',_KU16B_IGEK_NAK),
                              ('mult',_KU16B_IGEK_MULT),('t',_KU16B_IGEK_T)):
    for _ku16b_t in _ku16b_tov: _ku16b_ige_index(_ku16b_t,_ku16b_cs)

def _ku16b_igei(alak,maradek):
    w=alak.lower().removesuffix('-é')
    v=maradek.lower()
    jel=set()
    for t,b in _KU16B_IGE_INDEX.get(w,()):
        if t==v: return None
        if t==v+'ik' and v in _KU16B_SZAVAK and _ige_to(v)==v: continue
        if not (v in (w,_helyesiras_csendes(w)) or w.startswith(v) and
                (v in _ku16b_ige_magok(t) or v==b or (len(v)>2 and t.startswith(v)) or any(v==f+r for m in _ku16b_ige_magok(t) for f in _ku16b_felsz_magok(m) for r in ('a','e','á','é')))):
            continue
        if _ku16b_ige_biz(t,alak): jel.add((t,b))
    return next(iter(jel)) if len(jel)==1 else None


# K1–K3: a névutói és névmási személyjel, illetve a középfok utáni
# ragozás külön paradigma. A jel teljes egészében, nem betűszámra válik le.
_KU16B_NEVUTOK=frozenset('alatt fölött felett mellett előtt mögött között közül körül felől fölül helyett nélkül ellen után által iránt alól alul belül közt'.split())
_KU16B_NEVUTOSZEM=('am','em','om','ad','ed','od','a','e','unk','ünk','atok','etek','otok','ötök','uk','ük','ok','ök')
_KU16B_PRON={}
def _ku16b_pron_jelol(t,magok):
    for m in magok:
        for r in ('',)+_KU16B_ES:
            for a in _ku16b_esetalak(m,r):
                if a!=t: _KU16B_PRON.setdefault(a,set()).add(t)
for _ku16b_n in _KU16B_NEVUTOK:
    _ku16b_g={_ku16b_n}
    if _ku16b_n.endswith('ül'): _ku16b_g.add(_ku16b_n+'ött')
    _ku16b_pron_jelol(_ku16b_n,{g+j for g in _ku16b_g for j in _KU16B_NEVUTOSZEM})
for _ku16b_t in ('mindenik','mindegyik','egyik','bármelyik','négy','három','kettő','öt','hat','hét','nyolcz','kilencz'):
    _ku16b_pron_jelol(_ku16b_t,{_ku16b_t+j+r for j in ('ő','őj','ej') for r in ('m','d','ök','ük','ok','uk','nk','tök','tek','tok','ünk','unk')})
for _ku16b_t,_ku16b_g in (('önmaga',('önmag',)),('mindnyájan',('mindnyáj','mindnyájó')),('mindkettő',('mindkettő','mindkettej')),('maga',tuple(_ku16b_maghossz('maga')+'é'+j for j in ('i',''))),('övé',('övéi',))):
    _ku16b_pron_jelol(_ku16b_t,{m+j for m in _ku16b_g for j in ('','am','em','ad','ed','a','e','om','od','ok','uk','ök','ük','unk','ünk','ónk','nk','otok','etek','atok','k','im','id','nk','tok','tek')})
_ku16b_pron_jelol('maga',{'mag'+j for j in ('am','ad','unk','atok','uk')})
# A mutató névmás a rag első mássalhangzójához hasonul; az összetett
# előtag megtartásával rekonstruálható az ez/az.
_KU16B_MUT_RAG=('ban','ben','ba','be','ból','ből','nak','nek','nál','nél','ra','re','ról','ről','tól','től','hoz','hez','höz')
for _ku16b_p in ('ugyan','mind','ama'):
    for _ku16b_h in ('a','e'):
        _ku16b_lemm=(_ku16b_p+_ku16b_h+'z') if _ku16b_p!='ama' else 'amaz'
        if _ku16b_p=='ama' and _ku16b_h!='a':continue
        for _ku16b_r in _KU16B_MUT_RAG:
            if (_ku16b_h=='a' and any(v in _ku16b_r for v in 'aáoó')) or (_ku16b_h=='e' and any(v in _ku16b_r for v in 'eéöő')):
                _ku16b_a=(_ku16b_p+_ku16b_h if _ku16b_p!='ama' else _ku16b_p)+_ku16b_r[0]+_ku16b_r
                _KU16B_PRON.setdefault(_ku16b_a,set()).add(_ku16b_lemm)
for _ku16b_t in ('semmi','valaki','valami','ilyesmi'):
    _ku16b_pron_jelol(_ku16b_t,{_ku16b_t+'k'})
for _ku16b_t in ('ugyanez','ugyanaz','mindaz','mindez','amaz'):
    _ku16b_pron_jelol(_ku16b_t,{_ku16b_t+j for j in ('','ok','ek')})
for _ku16b_r in ('nek','hez','től','re','ben','ből','vel','t'):
    _KU16B_PRON.setdefault('ki'+_ku16b_r+'-ki'+_ku16b_r,set()).add('ki-ki')
for _ku16b_p,_ku16b_j in (('mi',('ünk','önk')),('ti',('etek',))):
    _ku16b_pron_jelol(_ku16b_p,{_ku16b_p+'vel'+j for j in _ku16b_j})
_KU16B_HATAROZOSZO=frozenset('utóljára korábban gyakrabban szerencsére'.split())
_KU16B_KOZEP_RAG=re.compile(r'(.+bb)(?:an|en|aknak|eknek|nak|nek|akat|eket|akká|ekké|akról|ekről|at|et|t|al|el|ra|re|ről|ról|hoz|hez|höz|nál|nél|ban|ben|ból|ből|tól|től)$')
def _ku16b_pron(alak):
    w=alak.lower().removesuffix('-é')
    if w in _KU16B_HATAROZOSZO and w in _KU16B_SZAVAK: return w
    jel=set(_KU16B_PRON.get(w,()))
    # K2: a rögzült határozószó nem fokozott melléknévi alak.
    m=_KU16B_KOZEP_RAG.fullmatch(w)
    if m and len(m[1])>=4 and not jel and w not in _KU16B_HATAROZOSZO:
        jel.add(m[1])
    bizonyitott={t for t in jel if _ku16b_bizonyitek(t,'koz',alak)}
    return next(iter(bizonyitott)) if len(bizonyitott)==1 else None

# A folytatás a korábbi teljes elemzést használja, és csak igazolt
# toldalékos csonkot nyit meg újra.
_ku16a_to=to
def to(alak):
    t=_ku16a_to(alak)
    if _VALTOZAT in ('C','CK') and not any(n[0]=='K' for n in _NYOM):
        p=_ku16b_pron(alak)
        if p and p!=t and not t[:1].isupper() and not (t=='minden' and p=='mindez'):
            _NYOM[:] = [n for n in _NYOM if n[0] not in ('X','A')]
            _NYOM.append(('M','ragos KU16 folytatás névmás',None))
            return p
    if _VALTOZAT in ('C','CK') and len(alak)>5 and not any(n[0] in ('K','X') for n in _NYOM):
        # A vesz tő ettől eltérő, rendhagyó múltú; a -szt végű,
        # önálló és más igei alakokkal is igazolt pár nem múltjel.
        w=alak.lower().removesuffix('-é')
        if t.endswith('vesz') and w==t+'t' and w in _KU16B_SZAVAK and len(_ku16b_ige_tanuk(w,alak))>=2:
            _NYOM[:]=[n for n in _NYOM if n[0] not in ('A','P')]
            _NYOM.append(('M','ragos KU16 folytatás ige',None))
            return w
        uj=_ku16b_nevszoi(alak,t)
        ige=_ku16b_igei(alak,t)
        if ige and not uj:
            ertek,igen=ige
            alap=_alapige(ertek)
            if alap and alap!=ertek: _NYOM.append(('A',alap,None))
            if igen: _NYOM.append(('P',igen,None))
            _NYOM.append(('M','ragos KU16 folytatás ige',None))
            return ertek
        if uj and not ige:
            ertek,tip=uj
            _NYOM.append(('N' if tip=='nev' else 'M','ragos KU16 folytatás névszó',None))
            return ertek
    return t


def _to_koznev(w):
    _ONMAGA[0] = _helyesiras_csendes(w)
    k = _kivetel(w)
    if k:
        return k
    w2 = _helyesiras(w)
    k = _kivetel(w2)
    if k:
        return k
    # névmási/birtokos személyrag, régies -ök -> -ük (közülök, előttök, erejök, legelőjök)
    if w2.endswith('ök') and not _ismert(w2) and (_ismert(w2[:-2] + 'ük') or (w2[:-2] + 'ük') in KIS):
        w2 = w2[:-2] + 'ük'
    r = _kepzett(w2)
    if r:
        if r[1] and r[1] != r[0]:
            _NYOM.append(('A', r[1], None))
        return r[0]
    t = _regies_ige(w2)
    if t:
        return t
    if _VALTOZAT in ('C', 'CK'):
        r = _mai_ige(w2)
        if r:
            ap = r[1] or _alapige(r[0])
            if ap and ap != r[0]:
                _NYOM.append(('A', ap, None))
            return r[0]
    t = _koznev_lem(w2)
    if t == w2 and _VALTOZAT == 'A':
        mentes = list(_NYOM)
        r = _mai_ige(w2)
        if r:
            ap = r[1] or _alapige(r[0])
            if ap and ap != r[0]:
                _NYOM.append(('A', ap, None))
            return r[0]
        _NYOM[:] = mentes
    if t == w2:
        # igekötő + ismeretlen ige (meggyarapodnak, feloldja): a maradék tövezése, ha igeként igazolt
        for ik in IGEKOTO:
            if w2.startswith(ik) and len(w2) - len(ik) >= 4:
                mentes = list(_NYOM)
                r = _to_koznev(w2[len(ik):])
                if r != w2[len(ik):] and (r.endswith('ik') or _igei(r) or (_ismert(r) and _VALTOZAT == 'A' and _igei(r))):
                    _NYOM.append(('A', r, None))
                    return ik + r
                _NYOM[:] = mentes
                break
    return t


def _koznev_lem(w2):
    lem = _lem(w2)
    elotag = lem[:-2] if lem.endswith('ik') else lem
    for kepzo in ('ság', 'ség', 'ás', 'és'):
        maradek = w2[len(elotag + kepzo):]
        if lem != w2 and w2.startswith(elotag + kepzo) and (
                not maradek or maradek[0] in _MGH or any(maradek.startswith(r) for r in RAG)):  # bíráskodik ↛ bírás
            # -ás/-és, -ság/-ség képzős főnév: a főnév a szótári alak, nem az alapszó (kijavítása -> kijavítás,
            # megkeményedés, hamissága -> hamisság)
            _NYOM.append(('S', None, None))
            return elotag + kepzo
    if lem == w2 and _ismert(w2):
        # a simplemma szótári alaknak tartja (föld, mert, istenem): csak szigorú birtokosjel-leválasztás
        return _nevszo_to(w2, szigoru=True) or w2
    if lem == w2 or not _ismert(lem):
        # a simplemma nem ismeri: névszói leválasztás
        return _nevszo_to(w2, laza=True) or lem
    # a simplemma túl rövid tövet adott (gyalázatot -> gyaláz): a névszói leválasztás hosszabb, attesztált töve nyer
    t = _nevszo_to(w2)
    if t and len(t) > len(lem):
        return t
    _NYOM.append(('S', None, None))
    if re.search(r'(a|e|ja|je)$', lem):
        # a simplemma birtokos alakon megállt (háza, igaza): második menet
        lem2 = _lem(lem)
        if lem2 != lem and len(lem2) >= 3 and _ismert(lem2):
            return lem2
    return _nevszo_to(lem, szigoru=True) or lem


_SULY = {'modell_ellenorizetlen': 2, 'manual': 1, 'korpusz_strong': 0}
# a to() szójegyzékes ragos ágainak nyom-azonosítói (Károli-írásmódú lemmát adnak)
_SZOJEGYZEKES_AGAK = {'ragos -nak/-nek', 'ragos -ban/-ben, -val/-vel', 'ragos ötödik kör', 'ragos KU16 névszó', 'ragos KU16 ige', 'ragos KU16 folytatás névszó', 'ragos KU16 folytatás ige'}


# Külön oszlop: az igekötő és az alapige elválasztása csak igazolt
# igecímszónál és az igekötő nélküli ige önálló paradigmájával.
def _ku16b_alapige_tanuk(b):
    magok=_ku16b_ige_magok(b)
    veg=('ni','ani','eni','va','ve','ván','vén','sz','tam','tem','tad','ted','ta','te','tuk','tük','tak','tek','ták','ték','tt','ott','ett','ött','ottam','ettem','ották','ették','ötték','ottak','ettek','á','é','t')
    al={m+r for m in magok for r in veg}
    al.update(m+r for g in magok for m in _ku16b_felsz_magok(g) for r in ('','am','em','ad','ed','on','en','anak','enek','atok','etek','ák','ék','uk','ük','unk','ünk','a','e'))
    return tuple(sorted({x for y in al for x in _KU16B_FOLD_SZAVAK.get(_ku16b_fold(y),()) if _ku16b_fold(x)!=_ku16b_fold(b)}))

def _ku16b_alapige(t, nyom):
    ismert=_KU16B_IGEK | _KU16_IGEK | _KU16_TARGYAS_IGEK
    # Egy puszta lexikoni homonima nem igazolja, hogy ez az előfordulás
    # ige (pl. határozószó és igekötős ige egybeeshet).
    if not nyom or not (t in ismert or any(n[0] in ('R','C') or n[0]=='M' and 'ige' in n[1] for n in nyom)):
        return ''
    for pre in sorted(set(IGEKOTO)|{'körül','fenn','fen','haza'},key=len,reverse=True):
        if t.startswith(pre) and len(t)-len(pre)>=2:
            b=t[len(pre):]
            # Az igekötő nélküli rendhagyó magot is címszóként adjuk.
            if b not in _KU16B_SZAVAK:
                valto={l for l,ms in _KU16B_IGE_TOVALTO.items() if b in ms}
                if len(valto)==1: b=next(iter(valto))
                else:
                    r=_ige_to_j(b)
                    if r and r!=b and r.endswith('ik'): b=r
                    elif b+'ik' in ismert: b=b+'ik'
                    elif b.endswith('ik') and b[:-2] in _KU16B_SZAVAK: b=b[:-2]
            # A t-végű csonk és a múlt idő alakja nem önálló
            # képzett igető, ha ugyanaz a két paradigma fedi a tanúkat.
            if b.endswith('t') and b not in _KU16B_SZAVAK and b[:-1] in (_KU16B_SZAVAK|ismert):
                continue
            # A puszta tő és az -ik alak egybeeső paradigmájánál csak
            # ismert igei címszó vagy egyértelmű tőosztály dönthet.
            if b+'ik' in _KU16B_SZAVAK and b not in ismert and b+'ik' not in ismert:
                continue
            tanuk=_ku16b_alapige_tanuk(b)
            if len(tanuk)>=2 or (b in _KU16B_SZAVAK and tanuk):
                return b
    return ''


def _ku16b_orca(lemma,alak):
    gy,pl,ps,pp=_ku16b_nev_magok('orcza')
    magok=gy|pl|ps|pp
    # A szócsalád Károli-féle címszava orca, mai alakja arc; az
    # összetételek és a képzett melléknevek nem esetragos névszók.
    w=alak.lower()
    return lemma in ('orcza','orca') or w in magok or any(w in _ku16b_esetalak(m,r) for m in magok if w.startswith(m[:4]) for r in _KU16B_ES+('n',))


def elemez(alak):
    """A szóalak teljes elemzése a szótárialak-táblához (SEMA 2.27): szotari_alak (Károli-írásmód), szotari_alak_mai,
    alapige, tovabbi_elfogadhato, modszer (k_tabla | kivetel | nev | szabaly | simplemma | lexikon), szabaly_forras,
    regies_jegy."""
    t = to(alak)
    nyom = list(_NYOM)
    tipusok = {n[0] for n in nyom}
    if 'K' in tipusok:
        global _VALTOZAT
        sz, mai, ap, tov = K[next(n[1] for n in nyom if n[0] == 'K')]
        # a régies jegy a K-sorra is: a szabályág (C) elemzéséből, ha az ugyanarra a szótári alakra jut
        _VALTOZAT = 'C'
        try:
            belso = elemez(alak)
        finally:
            _VALTOZAT = 'CK'
        jegy = belso['regies_jegy'] if {belso['szotari_alak'], belso['szotari_alak_mai']} & {sz, mai} else ''
        if sz in ('orcza','orca') or alak.lower().startswith('orcz') and _ku16b_orca(sz,alak): sz,mai='orca','arc'
        return dict(szotari_alak=sz, szotari_alak_mai=mai, alapige=ap, tovabbi_elfogadhato=tov, modszer='k_tabla',
                    szabaly_forras='', regies_jegy=jegy)
    mai = MAI.get(t, t)
    if any(n[0] == 'M' and n[1] in _SZOJEGYZEKES_AGAK for n in nyom):
        # F241: a szójegyzékes ragos ágak Károli-írásmódú lemmát adnak (arczának → arcz); a mai alak a helyesírási
        # réteg után áll, mint a régi úton (arcz → arc)
        m = _helyesiras_csendes(t)
        mai = MAI.get(m, m)
    sz = t
    forrasok = []
    for n in nyom:
        if n[0] == 'H':
            forrasok.append(szabaly_forras(n[1]))
            if n[1] in _VISSZA:
                minta, csere = _VISSZA[n[1]]
                sz = re.sub(minta, csere, sz, count=1)
        elif n[0] == 'T':
            forrasok.append(szabaly_forras(n[1]))
        elif n[0] in ('R', 'C', 'M'):
            forrasok.append('modell_ellenorizetlen')
    jegy = ''
    for n in nyom:
        if n[0] == 'R' and n[2]:
            jegy = n[2]
            # N-F94e: az -ik-es igék régies múlt E/3-a is -ék (tartózkodék, uralkodék, esék); a nem -ik-es igéknél az -ék E/1
            # (láték = láttam). A szabályág (R) jegyére; a kivételtábla saját jegyét nem írja felül.
            if jegy == 'mult.E1' and t.endswith('ik'):
                jegy = 'mult.E3'
        elif n[0] == 'X' and n[2]:
            jegy = n[2]
    alapige = next((n[1] for n in nyom if n[0] == 'A'), '')
    if alapige == t:
        alapige = ''
    if not alapige:
        alapige=_ku16b_alapige(t,nyom)
    if sz in ('orcza','orca') or alak.lower().startswith('orcz') and _ku16b_orca(sz,alak):
        sz,mai='orca','arc'
    if 'X' in tipusok:
        modszer = 'kivetel'
    elif 'N' in tipusok:
        modszer = 'nev'
    elif tipusok & {'H', 'T', 'R', 'C', 'M'}:
        modszer = 'szabaly'
    elif 'S' in tipusok:
        modszer = 'simplemma'
    else:
        modszer = 'lexikon'
    return dict(szotari_alak=sz, szotari_alak_mai=mai, alapige=alapige,
                tovabbi_elfogadhato=next((n[1] for n in nyom if n[0]=='P'),TOVABBI.get(alak.lower(), '')), modszer=modszer,
                szabaly_forras=max(forrasok, key=lambda f: _SULY[f]) if forrasok else '', regies_jegy=jegy)
