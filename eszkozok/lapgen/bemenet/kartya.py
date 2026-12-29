"""lapgen.bemenet.kartya — a 4.2 kártya szövegeinek feldolgozása (S3b): a szótári szöveg szegmentált idézetként.

A régi generátor a kártya szövegét (a szakasz magyar fordítását) szövegcserék láncán vitte át: kiemelés, forrásjavítás,
irányjel, rövidítés-feloldás, Károli-számozás, majd a kész lapon írásjel-takarítás, a BDB belső számlálóinak törlése,
kiejtés-pótlás és a digitalizálás jeleinek törlése. Itt ugyanezek a szabályok futnak, ugyanabban a sorrendben, de a
szöveg `Jelolt` (szegmentált idézet): a jelölés típusos darab, a forrásjavítás az idézet betűit cseréli, és egyik
művelet sem nyúlhat a jelölés vagy a keret belsejébe (kimondott hiba).

A bekezdés (`Bekezdes`) a régi generátor egy bekezdése: keret-darabok (a régi Markdown-keret belső alakja, a lapra nem
kerül, csak a minták látják) és `Jelolt` sorok. A minták a régi bekezdés teljes szövegén futnak, ezért a döntésük a régivel
azonos; a változtatás csak a `Jelolt` idézet-darabjait érheti.

A régi lánc olvasói átírásának tartalmi cseréi (zsargon, fájlnév, belső szavak) az idézeten nem futnak: idézetet nem
írunk át (DT-F212e); a két mintalapon nem fordulnak elő (a regresszió méri).
"""
import dataclasses
import functools
import re
import unicodedata

import bdb_rovidites
import bdb_vj_szabaly

from lapgen import konfig
from lapgen.bemenet import bdb_jelek as bdb_jelek_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.ertekek import PontKetesseg
from lapgen.szoveg import Kulcs
from lapgen.bemenet.jelolt import Feloldas, FeloldasFajta, JelFajta, Jeloles, Jelolt, JeloltHiba, KaroliSzam

# --- hivatkozások a szövegben (a régi `hivatkozasok_a_szovegben`, a kiemelés mércéje) --------------------------------
# a könyvnév számelőtagja 1–5 (5Móz; Z13, O66): a számjegy utáni betűtől nem kezdődhet könyvnév
_KONYV_RE = re.compile(r'((?<!\d)(?:[1-5])?[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüűÁÉÍÓÖŐÚÜŰ]*)\s+$')
_FV_RE = re.compile(r'(?<![\w:^])(\d+):(\d+)(?![\d])')
_FOLYT_RE = re.compile(r'(?:\s*[-–]\s*\d+(?![\d:]))?\s*,\s*(\d+)(?![\d:\w])(?!\s+[A-ZÁÉÍÓÖŐÚÜŰ])')


def hivatkozasok(szoveg):
    """[(kezdet, vég, könyv, fejezet, vers)]: a szöveg fejezet:vers hivatkozásai és vers-folytatásai; a könyv a közvetlenül
    előtte álló könyvnévből, ennek híján a legutóbbi kiírt könyvből (a szótár folytatásos írásmódja)."""
    out, aktualis = [], None
    for m in _FV_RE.finditer(szoveg):
        elotte = szoveg[max(0, m.start() - 12):m.start()]
        km = _KONYV_RE.search(elotte)
        kezdet = m.start()
        if km:
            aktualis = km.group(1)
            kezdet = m.start() - len(elotte) + km.start()
        out.append((kezdet, m.end(), aktualis, m.group(1), m.group(2)))
        q = m.end()
        while True:
            f = _FOLYT_RE.match(szoveg, q)
            if not f:
                break
            out.append((f.start(1), f.end(1), aktualis, m.group(1), f.group(1)))
            q = f.end()
    return out


# --- a Károli-számozás hivatkozásai (a régi `szotari_hivatkozasok`) -----------------------------------------------------
# F241-KI23.7 (D80): a szám után álló kettőspont („Hós 2:25: …”) nem zárja ki a hivatkozást, csak a „:szám” folytatás; a könyvneves
# alakban a fejezet után egy fölös szóköz állhat („Náh 2 :14”). A „JSir” (Siralmak) könyvnév: nélküle a száma az előző könyvé lenne
# („Zak 9:9; JSir 2:13”). A vessző utáni nyelvtani személy („2Sám 19:20, 1. egyes szám”) nem vers.
_HIV_TOK = re.compile(r'(?P<k>(?<![\w])(?:JSir|(?:[1-5])?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6}))\s(?P<c>\d{1,3})\s?:(?P<v>\d{1,3})(?!\d|:\d)'
                      r'|(?<![\w:.])(?P<c2>\d{1,3}):(?P<v2>\d{1,3})(?!\d|:\d)'
                      r'|(?<=, )(?P<v3>\d{1,3})(?!\d|:\d)(?!\.? (?:egyes|többes|kettes|hímnemű|nőnemű|közös) )')
# a már átváltott szám („Préd 5:1 (héber számozás: 4:17)”) és a zárójeles eredetije: újra nem váltható
_ATVALTOTT_UTAN = re.compile(r'\s*\(héber számozás:')
_ATVALTOTT_ELOTT = re.compile(r'\(héber számozás:\s*$')
# F241-KI23.26 (D94): a szerkesztői helyesbítő megjegyzés („[helyesen 32:28; a héber számozásban 32:29]”) maga mondja ki a Károli- és a
# héber számot; csak ez a teljes, zárt alak védett, más szögletes zárójel száma átváltódik
_HELYESBITO = re.compile(r'\[helyesen \d{1,3}:\d{1,3}; a héber számozásban \d{1,3}:\d{1,3}\]')
# más bibliakiadás száma („van d. H. 12:36”, „Baer 32:15”): a teljes verstábla nem írhatja át
_MAS_KONYV_ELOTT = re.compile(r'(?:[A-ZÁÉÍÓÖŐÚÜŰ][\w.]*|\^)\s*$')      # „Ecclus 12:8”, „Hal 3:1”: nem az előző könyv száma
_MAS_KIADAS_ELOTT = re.compile(r'(?:\b[Vv](?:an|\.) ?d\. ?H|\b(?:Baer|Bear|Gi|Ginsb|Ginsburg))[\s.,;]*(?:v\.)?\s*$')


def atvaltott(szoveg, m):
    """Igaz, ha a hivatkozás már a Károli-számozás kimenete (a szám vagy a zárójeles héber eredetije), vagy a helyesbítő megjegyzés
    (`_HELYESBITO`) száma."""
    if _ATVALTOTT_UTAN.match(szoveg, m.end()) or _ATVALTOTT_ELOTT.search(szoveg[max(0, m.start() - 20):m.start()]):
        return True
    h = _HELYESBITO.match(szoveg, max(szoveg.rfind('[', 0, m.start()), 0))
    return bool(h and m.end() < h.end())


def nem_tartalek(szoveg, m, elozo):
    """Igaz, ha a számot a teljes verstábla nem válthatja át: más bibliakiadásé, vagy könyvnév nélkül áll egy más mű neve után; a
    vesszős folytatás (`elozo`: az előző hivatkozás ítélete) örökli."""
    if m.group('k'):
        return False
    if m.group('v3'):
        return elozo
    elotte = szoveg[max(0, m.start() - 40):m.start()]
    return bool(_MAS_KIADAS_ELOTT.search(elotte) or _MAS_KONYV_ELOTT.search(elotte))


def szotari_hivatkozasok(szoveg):
    """[(match, könyv, fejezet, vers)] a könyv és a fejezet öröklésével („5Móz 29:11, 13; 30:1”)."""
    ki, konyv, fej, elozo_veg = [], None, None, -10
    for m in _HIV_TOK.finditer(szoveg):
        if m.group('k'):
            konyv, fej, vers = m.group('k'), m.group('c'), m.group('v')
        elif m.group('c2'):
            if konyv is None:
                elozo_veg = m.end()
                fej = m.group('c2')
                continue
            fej, vers = m.group('c2'), m.group('v2')
        else:
            if konyv is None or fej is None or m.start() - elozo_veg != 2:
                continue
            vers = m.group('v3')
        elozo_veg = m.end()
        # F241-KI23.7: a szótár szövegében a „Sir” a Sirák fia (Ecclus.), nem a Siralmak (azt a forrás „Lam”, a fordítás „JSir”
        # alakban írja): a száma és a folytatása nem vizsgált hivatkozás (sem átváltás, sem „nincs ilyen vers” jel)
        if konyv != 'Sir':
            ki.append((m, konyv, fej, vers))
    return ki


# --- a vázlatsor: az első tagmondat (a régi `_elso_tagmondat`) ------------------------------------------------------
CSONK_SZOKOZZEL, CSONK_TAPADT = ' …', '…'       # árnyék: s4.p2.jel.csonk, s4.p2.jel.csonk.tapadt, s4.p2.glossza.csonk


# A csonkolt vázlatsor lógó vége (F241-KI23.26): magában álló jel, névelő, kötőszó vagy utalószó („vö.”, „l.”, „mint”);
# számnév, ha a teljes szövegben főnév követi (különben maga a jelentés: „hímnemű és nőnemű hét”); alak nélkül maradt
# nyelvtani fej („1. egyes szám”, „status constructus”); fejezetszám nélkül maradt könyvnév; a „=” és a „+” a saját,
# vesszővel nyíló tagjával (a tag a levágott tárgy feje: „abszolút használatban =”, „alanya megnev. +”).
_LOGO_JEL = re.compile(r'(?:^|\s)[=+|<>&/*?!–—-]+$')
_LOGO_SZO = re.compile(r'(?:^|\s)(?:a|az|és|vagy)$|(?:^|[\s(])(?:vö\.|l\.|mint)$')
_LOGO_SZAM = re.compile(r'(?:^|\s)(?:két|kettő|három|négy|öt|hat|hét|nyolc|kilenc|tíz|egy)$')
# a számnév utáni szöveg főnévvel (kisbetűs magyar szóval, nem kötő- vagy utalószóval) folytatódik
_FONEV_KOVET = re.compile(r'\s+(?!(?:és|vagy|illetve|vö|mint|is|a|az|stb)(?![^\W\d_]))[a-záéíóöőúüű]{2}')
_LOGO_NYELVTAN = re.compile(
    r'(?<!\+)(?:(?:^|\s+)(?:[1-3]\.|egyes|többes|kettes|szám|hímnemű|nőnemű|közös|perfectum|imperfectum|participium|'
    r'infinitivus|imperativus|jussivus|cohortativus|status|constructus|absolutus|suffixummal))+$')
_LOGO_KONYV = re.compile(r'(?:^|\s)(?:JSir|[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6})$')


def _utolso_vesszo(s):
    """Az utolsó, zárójelen kívüli vessző helye, vagy -1."""
    melyseg = 0
    for i in range(len(s) - 1, -1, -1):
        melyseg += (s[i] in ')]') - (s[i] in '([')
        if s[i] == ',' and melyseg <= 0:
            return i
    return -1


def _logo_veg_le(s, teljes):  # ok: DT1333
    """A csonkolt `s` (a `teljes` szöveg eleje) visszalép, amíg a vége lógó elem. Üres vagy betű nélküli maradék
    helyett az előző alak marad."""
    while True:
        uj = s.rstrip(' ,;:=+|([{„«')
        jel = _LOGO_JEL.search(uj)
        if jel or s[len(uj):].strip(' ,;:|([{„«'):          # a lekerült vég „=” vagy „+” volt
            kotes = jel.group(0).strip() if jel else s[len(uj):].strip(' ,;:|([{„«')
            if jel:
                uj = uj[:jel.start()].rstrip(' ,;:')
            vesszo = _utolso_vesszo(uj)
            if kotes in ('=', '+') and vesszo > 0:
                uj = uj[:vesszo]
        for rx in (_LOGO_SZO, _LOGO_NYELVTAN):
            m = rx.search(uj)
            if m:
                uj = uj[:m.start()]
        m = _LOGO_SZAM.search(uj)
        if m and _FONEV_KOVET.match(teljes[len(uj):]):
            uj = uj[:m.start()]
        m = _LOGO_KONYV.search(uj)
        if m and re.match(r'\s*\d', teljes[len(uj):]):
            uj = uj[:m.start()]
        while uj.count('(') > uj.count(')') and uj.rfind('(') > 0:
            uj = uj[:uj.rfind('(')]
        if uj == s or not re.search(r'[^\W\d_]{2}', uj):
            return s
        s = uj


def elso_tagmondat(szoveg, hatar=90, csonkit_jel=False):
    """(a szöveg első tagmondata a forrás részleteként, a csonkítás jele vagy None). A jel a generátoré (sablon)."""
    s = re.sub(r'^\s*(?:(?:\d+|[a-z]|T:\S+)\.?\s+){1,2}', '', szoveg or '').strip()
    csonk, teljes = None, s
    m = next((m for m in re.finditer(r'(?<!\d):|:(?!\d)|;', s)
              if s[:m.start()].count('(') <= s[:m.start()].count(')')), None)
    if m and m.start() <= hatar:
        folytatodik = bool(s[m.end():].strip(' .;:'))
        s = s[:m.start()]
        if csonkit_jel and folytatodik:
            s, csonk = s.rstrip(' ,;:'), CSONK_SZOKOZZEL
    elif len(s) > hatar:
        # szó közben nem vág: az utolsó szóközig megy vissza (F241-KI23.26: a csonka „נִקְרֵאת” átírása „nikrét” lett)
        s = (s[:hatar] if s[hatar].isspace() or ' ' not in s[:hatar] else s[:s.rindex(' ', 0, hatar)]).rstrip(' ,;')
        if s.count('(') > s.count(')'):
            s = s[:s.rfind('(')].rstrip(' ,;')
        csonk = CSONK_TAPADT
    while s.count('(') > s.count(')') and s.rfind('(') > 0:
        s, csonk = s[:s.rfind('(')].rstrip(' ,;'), CSONK_TAPADT
    if csonk == CSONK_TAPADT:
        s = _logo_veg_le(s, teljes)
    s = s.lstrip() if csonk else s.strip()
    if not s:
        raise JeloltHiba('a vázlatsor üres maradna (a régi lap itt gondolatjelet írt): %r' % (szoveg or '')[:60])
    return s, csonk


# --- glosszák (a régi `alak_utani_glossza`, `gondolatjel_utani_glossza`, `fej_glossza`) ------------------------------
_ALAK_UTAN = re.compile(r'[\u0590-\ufb4f][^\s]*\s*(?:\([^)]*\)\s*)?\u200e?\s*'
                        r'([a-záéíóöőúüű][a-záéíóöőúüű ,]*?)(?=\s*(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+'
                        r'|\s*[;(.:]|[\s,]*[\u0590-\ufb4f]|$)')
_ALAKTANI_KEZDET = re.compile(r'(?i)(?:perfectum|imperfectum|participium|infinitivus|imperativus|status|suffixum|többes '
                              r'szám|egyes szám|hímnemű|nőnemű|jussivus|cohortativus)\b')


def alak_utani_glossza(szoveg):
    """Az alakjegyzékkel nyíló szakasz magyar meghatározása az alak után, vagy None."""
    for m in _ALAK_UTAN.finditer(szoveg or ''):
        g = m.group(1).strip(' ,')
        if len(g) >= 3 and not _ALAKTANI_KEZDET.match(g) and not re.fullmatch(r'(?:és|vagy|mind|stb)', g):
            return g
    return None


# A gondolatjel vagy a kettőspontos fej után álló szó, amely nem jelentés: a szakasz végi „— csak” csonk (a szöveg a
# következő szakaszban folytatódik), a szövegkritikai „olv.”, az utaló „vö.”, „l.”, „így”, „stb.” (F241-D20 K47:
# a 4 376 tartaléksor mintájában 9/51 a gondolatjeles ágon).
_NEM_JELENTES = frozenset(('csak', 'olv', 'így', 'stb', 'vö', 'l', 'legvalószínűbben'))


# A gondolatjel utáni szöveg, amely nyelvtani alakot ír le vagy törzsnevet említ („a Qal szenvedő alakja”, „szenvedő
# alakban”, „az alak esetleg Pi`el”): utalás az alakra, nem a szakasz jelentése (F241-D20, DT-F241tmk).
_GJ_NEM_JELENTES = re.compile(
    r"(?i)\b(?:qal|niph\W?al|pi\W?el|pu\W?al|hiph\W?il|hoph\W?al|hithpa\W?el|hithpo\W?el|po\W?el|pe\W?al|pa\W?el|"
    r"aph\W?el|haph\W?el|pilpel|polel)\b|\balak(?:ja|ban|ot|ok)?\b|\bpassz[ií]v|\baktív\b|\bszenved[őo]\b|"
    r"\b(?:perfectum|imperfectum|participium|infinitivus|imperativus|jussivus|cohortativus|absolutus|constructus)\b")


def _zarojelben_van(szoveg, poz):
    """Igaz, ha a `poz` zárójelben áll: lezárt „( … )” vagy „[ … ]” páron belül, vagy egy be nem zárt nyitó után. A
    héber betű közvetlenül előtti, be nem zárt nyitó (OCR-zaj: „לוֺ(בּוֺׅ”, H7378/4) nem zár körbe semmit."""
    for nyito, zaro in (('(', ')'), ('[', ']')):
        verem = []
        for n, c in enumerate(szoveg):
            if c == nyito:
                verem.append(n)
            elif c == zaro and verem and verem.pop() < poz < n:
                return True
        for n in verem:
            if n < poz and not (n and re.match(r'[\u0590-\ufb4f]', szoveg[n - 1])):
                return True
    return False


# A gondolatjel utáni jelölt kivágása: a gondolatjel utáni szakaszszám-jel („1 ”, „1. a. ”) ugorható; a jelölt az első
# olyan elemnél ér véget, amely már nem a magyar meghatározás: írásjel (`; ( . : [`), kettős csillag, ` = `, újabb
# gondolatjel, `+`, héber betű, számjegy vagy igehely (könyvrövidítés + szám). A kivágott jelölt záró csonka tagja
# (vonatkozó névmás, „rendszerint …”, „abszolút használatban”, „a személy tárgyesetét +”) vesszőnél elmarad.
_GJ_KEZDET = re.compile(r'\s—\s+(?:(?:\d+\.?|(?!l\.)[a-z]\.)\s+)*(?=[a-záéíóöőúüű]|-[a-záéíóöőúüű])')   # az „l.” (lásd) utalás, nem szakaszbetű (code-review 2.: „— l. még …” → „még”)
_GJ_VEG = re.compile(r'[;(.:\[]|\*\*(?!=)|\s\*{0,2}=(?=\s+[A-ZÁÉÍÓÖŐÚÜŰ\d\u0590-\ufb4f])|\s[—–]\s|\s\+|[\u0590-\ufb4f]|\d|'
                     r'(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+\d')
_GJ_CSONK_TAG = frozenset(('amelyet', 'amely', 'amelynek', 'rendszerint', 'abszolút', 'utána', 'tárgya',
                           'követ', 'így', 'vö', 'l', 'olv', 'stb', 'pl', 'szó', 'néha'))   # a „mindig …”, „gyakran …”, „többnyire …”, „főleg …” megszorítás marad (lapi mérés: H5545, H5137, H4784,
                                    # H4185; a független ellenőr 2. köre)
_GJ_ZARO_SZO = re.compile(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de|mind|mindkettő)|,\s*(?:mindig|gyakran|többnyire|főleg|főként))+$')
_GJ_KULSO_SZO = frozenset(('mint', 'így', 'szó', 'és', 'vagy', 'egy', 'is', 'de', 'mind', 'utána', 'némileg',
                           'mindig', 'gyakran', 'néha', 'főleg', 'többnyire', 'nagyon', 'kissé', 'mai'))   # „mai Beit …”: helynév-azonosítás (H1032/5)


# „a csecsemő tagjainak vak mozgásairól, kirúg”: a névelővel nyíló -ról/-ről használati előtag után további tag áll (a
# régi lapon helyes glossza; `pontcim` 3. kör, A2) — nem a névelős igehely-fordítás
# A névelővel nyíló gondolatjeles jelölt („— a szövetség ládája”, „— a közönséges és legősibb áldozat”) glossza lehet (külső
# bírálat 4.); nem az, ha használati vonzat („az egyiptomiakról”), rövidítés („az értelemről vö”), feltételes („a fentiekkel
# talán …”) vagy ragozott ige („az ellenség szorongatja”: versfordítás).
_GJ_NEVELOS_NEM = re.compile(r'(?:ról|ről)\b|\b(?:vö|l|talán)\b|(?:atja|etje|ják|jük)$')
_GJ_ROL_ELOTAG = re.compile(r'^(?:a|az) [^,;]+(?:ról|ről), [a-záéíóöőúüű]')
# A gondolatjel jelöltje szerkezeti okból nem meghatározás (F241-D20, H1931|7, H2015|22; Strong-független):
# (a) a „ — ” előtt közvetlenül igehely + legfeljebb 3 szó áll („Hós 10:2 ő — gondolataik és tetteik láthatatlan
# szemlélője”): az igehely fordítása/magyarázata, nem a szakasz meghatározása;
# (b) minden szava a zárt igenem-szókincsből való („visszaható és nem átható”, „műveltető”): igenem-jellemzés.
# a pontosvessző az igehely után új tagot nyit („2Krón 24:12; anyag — …”: a fejszó meghatározása, H5178/3; a független ellenőr)
_GJ_IGEHELY_ELOTT = re.compile(r'\d+:\d+[a-c]?,?(?:\s+[^\W\d_]+){1,3}$')
def _gj_igenem_jellemzes(g):
    import szotari_glossza                      # egy szabály, egy hely (a tartalék-ágak közös szűrője is ezt hívja)
    return szotari_glossza.igenem_jellemzes(g)


_GJ_LEIRO = re.compile(r'(?:^[^\W\d_]+(?:ról|ről)$|^szó szerint$|(?:értelemben|használatban)$)')


def _gj_jelolt(hu, m):
    """A `_GJ_KEZDET` találat utáni jelölt a végjelig, a csonka záró tagok nélkül. Ha a jelöltet kettőspont zárja, és az
    csak használati leírás („emberről:”, „szó szerint:”, „átvitt értelemben:”), a meghatározás a kettőspont után áll."""
    r = hu[m.end():]
    if re.match(r'[^;(.:\[]*?\s\*{0,2}=\s+[A-ZÁÉÍÓÖŐÚÜŰ]', r) and not re.search(r'[\u0590-\ufb4f]', r[:r.find('=')]):
        return ''                              # „zúgolódik = Niph`al”: utalás törzsnévre, nem meghatározás
    for _ in range(2):
        v = _GJ_VEG.search(r)
        g = r[:v.start()] if v else r
        g = re.sub(r'\s+', ' ', g.replace('**=', '=')).strip(' ,=')
        if v and r[v.start()] == ':' and _GJ_LEIRO.search(g) and len(g.split()) <= 3:
            r = r[v.end():].lstrip()
            continue
        break
    tagok = [t.strip() for t in g.split(',')]
    for n, t in enumerate(tagok):
        if n == 1 and ' ' not in tagok[0] and re.fullmatch(r'amelynek [^\W\d_]+ [^\W\d_]+', t):
            continue          # „nép, amelynek nyelve dadogó”: a jelzői tagmondat határozza meg a főnevet (külső bírálat 2.)
        if n and (t.split(' ')[0].lower() in _GJ_CSONK_TAG or not t or _GJ_NEM_JELENTES.search(t)):
            tagok = tagok[:n]
            break
    if v and r[v.start():].lstrip().startswith('+') and len(tagok) > 1:
        tagok = tagok[:-1]                      # „a személy tárgyesetét + בְּ”: a „+” előtti tag csonka
    while len(tagok) > 1 and re.search(r'^(?:a |az )?(?:személy |dolog )?tárgy', tagok[-1]):
        tagok.pop()                             # a záró szintaktikai megjegyzés („, tárgyesettel”) nem a jelentés
    g = ', '.join(tagok)
    g = _GJ_ZARO_SZO.sub('', g).strip(' ,')
    if _GJ_LEIRO.search(g) and len(g.split()) <= 3 and ',' not in g:
        return ''                              # a használati leírás („titokról”, „szó szerint”) nem jelentés
    return g


def gondolatjel_utani_glossza(hu):
    """A törzs-szakasz glosszája a gondolatjel után (a régi F182 A17 szabálya), vagy None. Alak-utáni tartalék
    nincs: a kapu nélküli `alak_utani_glossza` a K47-mérésben a sorok 88%-át adta, 5/89 helyes értékkel
    (F241-D20, DT-F241tmg); a nem jelentés (`_NEM_JELENTES`) None. A jelölt kivágása: `_gj_jelolt`."""
    def jo(g):
        return (g and 3 <= len(g) <= 80 and not re.search(r'[\u0590-\ufb4f\d]', g) and not _ALAKTANI_KEZDET.match(g)
                and g.lower() not in _NEM_JELENTES and (g.split(' ')[0].lower() not in _GJ_KULSO_SZO or _GJ_ROL_ELOTAG.match(g))
                and not (re.match(r'(?:a|az) ', g) and not _GJ_ROL_ELOTAG.match(g) and _GJ_NEVELOS_NEM.search(g))
                and not _GJ_NEM_JELENTES.search(g)
                and not _gj_igenem_jellemzes(g)
                # „— 1 alany a föld, …”: az alany-megjegyzés nem jelentés (a régi, számjegynél megálló jelölő ezt kiejtette;
                # a szakaszszám-jel ugrása óta átjutott: H7430/3+4, F241-D20 pontcim lapi mérés)
                and not re.match(r'(?:másutt\s+)?alanya?\b', g)
                and g.count('(') == g.count(')') and g.count('[') == g.count(']') and not re.search(r'[\])^]', g))
    for m in _GJ_KEZDET.finditer(hu or ''):
        # a zárójelben vagy szögletes zárójelben álló gondolatjel („[vö. a francia en — en honnête homme]”) nem a
        # szakasz jelentését vezeti be (F241-D20, DT-F241tmk)
        # csak a lezárt pár számít: a soha be nem zárt nyitó zárójel (OCR-zaj: „לוֺ(בּוֺׅ”) nem zár körbe semmit (H7378/4)
        if _zarojelben_van(hu or '', m.start()):
            continue
        if re.search(r'\b(?:és|vagy)\s*$', (hu or '')[:m.start()]):
            continue                              # „és — uralkodott helyette”: a mondatközi gondolatjel idézett fordítás része
        if _GJ_IGEHELY_ELOTT.search(hu[:m.start()]):
            continue                              # „Hós 10:2 ő — …”: az igehely fordítása, nem a szakasz jelentése
        g = _gj_jelolt(hu, m)
        if jo(g):
            return g
    m = re.search(r'^\S+:\s+([a-záéíóöőúüű][^;(.:]*?)(?=,\s*(?:perfectum|imperfectum|participium|infinitivus)|[;(.:]|$)',
                  hu or '')
    g = m.group(1).strip(' ,') if m else ''
    return g if jo(g) else None


def alakkal_nyilik(szoveg):
    """Igaz, ha a szakasz (a szám-jelei után) nyelvtani alakkal nyílik (a régi `_ALAKTANI_KEZDET` próba)."""
    return bool(_ALAKTANI_KEZDET.match(re.sub(r'^\s*(?:\d+\.\s*)+', '', szoveg).strip(' —–-')))


# --- a bekezdés: keret és szegmentált sorok -----------------------------------------------------------------------
class Bekezdes:
    """A régi generátor egy bekezdése: keret-szövegek (str: a régi Markdown-keret belső alakja) és `Jelolt` sorok
    sorrendben. A minták a teljes szövegen futnak; a változás csak `Jelolt` idézet-darabot érhet."""

    def __init__(self, darabok):
        self.darabok = list(darabok)
        self.kesz = False

    def _t(self, d):
        if isinstance(d, Jelolt):
            return d.szoveg()
        if isinstance(d, Keret):
            return d.kesz if self.kesz else d.regi
        return d

    def szoveg(self):
        return ''.join(self._t(d) for d in self.darabok)

    def jeloltek(self):
        return [d for d in self.darabok if isinstance(d, Jelolt)]

    def jeloles_tartomanyok(self):
        """[(kezdet, vég)] a `szoveg()` pozícióival: a sorok jelölés-darabjai (`Jelolt.jeloles_tartomanyok`)."""
        ki, kezd = [], 0
        for d in self.darabok:
            if isinstance(d, Jelolt):
                ki += [(kezd + a, kezd + z) for a, z in d.jeloles_tartomanyok()]
            kezd += len(self._t(d))
        return ki

    def _hol(self, poz, vege=False):
        """(a darab indexe, helyi pozíció). Határon a `Jelolt` darab az elsőbb (a keret nem változhat); `vege`:
        a tartomány vége (a határon az előző darabhoz tartozik)."""
        kezd = 0
        jelolt_hatar = None
        for i, d in enumerate(self.darabok):
            hossz = len(self._t(d))
            if kezd < poz < kezd + hossz:
                return i, poz - kezd
            if poz == kezd or poz == kezd + hossz:
                if isinstance(d, Jelolt):
                    if vege and poz == kezd + hossz:
                        return i, poz - kezd
                    if not vege and poz == kezd:
                        return i, 0
                    if jelolt_hatar is None:
                        jelolt_hatar = (i, poz - kezd)
            kezd += hossz
        if jelolt_hatar is not None:
            return jelolt_hatar
        raise JeloltHiba('a pozíció (%d) a keretbe esik' % poz)

    def _jelolt(self, kezd, veg):  # ok: NINCS
        i, k = self._hol(kezd, vege=False)
        j, v = self._hol(veg, vege=True) if veg > kezd else (i, k)
        if i != j or not isinstance(self.darabok[i], Jelolt):
            raise JeloltHiba('a módosítás keretbe vagy sorhatáron át nyúlna: %r'
                             % self.szoveg()[max(0, kezd - 20):veg + 20])
        return self.darabok[i], k, v

    def beszur(self, poz, jeloles):
        d, k, _v = self._jelolt(poz, poz)
        d.beszur(k, jeloles)

    def javit(self, kezd, veg, uj):
        d, k, v = self._jelolt(kezd, veg)
        d.javit(k, v, uj)

    def cserel_jelolesre(self, kezd, veg, jeloles):
        d, k, v = self._jelolt(kezd, veg)
        d.cserel_jelolesre(k, v, jeloles)

    def burkol(self, kezd, veg, nyito, zaro):
        d, k, v = self._jelolt(kezd, veg)
        d.burkol(k, v, nyito, zaro)

    def torol_lrm_is(self, kezd, veg):
        d, k, v = self._jelolt(kezd, veg)
        d.torol_lrm_is(k, v)

    def futamonkent(self, f):  # ok: NINCS
        """Forrásjavítás idézet-futamonként (a futam a jelölések közti idézet); a keret nem változhat."""
        for d in self.darabok:
            if isinstance(d, Jelolt):
                d.futamonkent(f)
            elif f(self._t(d)) != self._t(d):
                raise JeloltHiba('a forrásjavítás a keretet változtatná: %r' % self._t(d)[:60])

    def sub(self, rx, uj, vedett=None, soronkent=False):
        """A minta találatai (a `vedett` minta által védett részeken és — `soronkent` — sorhatáron át nem) az idézetben
        cserélődnek; a csere szövege a találatból (`m.expand`). Jobbról balra, egy menetben (mint a `re.sub`)."""
        szoveg = self.szoveg()
        reszek = _vedetlen_reszek(szoveg, vedett, soronkent)
        talalatok = []
        for kezd, veg in reszek:
            for m in rx.finditer(szoveg[kezd:veg]):
                talalatok.append((kezd + m.start(), kezd + m.end(), m.expand(uj) if isinstance(uj, str) else uj(m)))
        for kezd, veg, csere in sorted(talalatok, reverse=True):
            if szoveg[kezd:veg] != csere:
                self.javit(kezd, veg, csere)


def _vedetlen_reszek(szoveg, vedett, soronkent):
    hatarok = []
    poz = 0
    if vedett is not None:
        for m in vedett.finditer(szoveg):
            hatarok.append((poz, m.start()))
            poz = m.end()
    hatarok.append((poz, len(szoveg)))
    if not soronkent:
        return hatarok
    ki = []
    for kezd, veg in hatarok:
        s = kezd
        for i in range(kezd, veg):
            if szoveg[i] == '\n':
                ki.append((s, i))
                s = i + 1
        ki.append((s, veg))
    return ki


# --- a jelölések belső (mintaillesztési) alakja: a régi lap jelölésével egyenértékű -----------------------------------
def mark_nyit(vers):
    return Jeloles(JelFajta.MARK_NYIT, vers, '<mark title="%s">' % vers.kod)


MARK_ZAR = Jeloles(JelFajta.MARK_ZAR, None, '</mark>')
ABBR_ZAR = Jeloles(JelFajta.ABBR_ZAR, None, '</abbr>')
LRM = Jeloles(JelFajta.LRM, None, bdb_rovidites.LRM)
# árnyékmondatok (az 5. ellenőrzés E1 tétele; összevetés a sablontáblával: `teszt_kartya.Arnyekmondat`):
NINCS_KAROLI_BELSO = ' *(a Károli-fordításban nincs ilyen vers; a hivatkozás a szótárból származik)*'   # s4.p2.jel.nincs_karoli
KAROLI_BELSO = ' (héber számozás: %s)'                                             # s4.p2.jel.karoli.*


def csonk(alak):
    return Jeloles(JelFajta.CSONK, alak == CSONK_TAPADT, alak)


def kiejtes_jel(kiejtes):
    """Árnyék: `s4.p2.jel.kiejtes` (a belső alak)."""
    return Jeloles(JelFajta.KIEJTES, kiejtes, ' (%s)' % kiejtes.ertek)


# --- a lánc lépései ---------------------------------------------------------------------------------------------
def kiemel(jelolt, celok, extra, igehely):
    """A célversek (`[(vers, azonosító)]` vagy `[(vers, azonosító, címke)]`) előfordulásait kiemeli; a versenként
    k-adik előfordulás a k-adik azonosítóé; az `extra` versek (a motívum minden verse) minden előfordulása is kiemelt.
    A jelölés a mark-pár, a cím adata `igehely(címke)`. A `vers` a szótár szövegében keresett alak (a BDB a héber
    számozással idéz), a `címke` a motívum Károli-verse; címke nélkül a kettő ugyanaz (F241.Z16, O66). Az `extra`
    halmaz (kereső = címke) vagy {kereső: címke} szótár. Visszaad: (kiemelt azonosítók, meg nem talált azonosítók)."""
    szoveg = jelolt.szoveg()
    poz = {}
    for kezd, veg, konyv, fej, v in hivatkozasok(szoveg):
        if konyv:
            poz.setdefault('%s %s:%s' % (konyv, fej, v), []).append((kezd, veg))
    csoport = {}
    for cel in celok:
        csoport.setdefault((cel[0], cel[2] if len(cel) > 2 else cel[0]), []).append(cel[1])
    talalt, hianyzik, jelolok = [], [], {}
    for (vers, cimke), azonok in csoport.items():
        helyek = poz.get(vers, [])
        for i, azon in enumerate(azonok):
            if i < len(helyek):
                jelolok.setdefault(helyek[i], cimke)
                talalt.append(azon)
            else:
                hianyzik.append(azon)
    extra = extra or {}
    for vers, cimke in (extra.items() if isinstance(extra, dict) else ((v, v) for v in extra)):
        for hely in poz.get(vers, []):
            jelolok.setdefault(hely, cimke)
    for (kezd, veg), vers in sorted(jelolok.items(), reverse=True):
        jelolt.burkol(kezd, veg, mark_nyit(igehely(vers)), MARK_ZAR)
    return talalt, hianyzik


_IZOLAL_RE = re.compile(r'(?<=[%s%s׳״])(?=(?:[\s,;:()\[\].*_=–—-]|<[^>]*>)*\d)'
                        % (bdb_rovidites.HEB_BETU, bdb_rovidites.HEB_JEL))


def izolal(bek):
    """Irányjel a héber futam után, ha utána (semleges jelek és jelölések után) szám áll."""
    for m in reversed(list(_IZOLAL_RE.finditer(bek.szoveg()))):
        bek.beszur(m.start(), LRM)


def rovidites(bek, cimszo_szoveg, kezdo, sajat=None):
    """Az egybetűs rövidítések („׳י” a forrás alakja, „י׳” a javított) a feloldással; a betű és a geres sorrendje a
    javított alak (forrásjavítás, DT-F131z). `sajat`: a több szócikkes szó al-szócikkének címszava (Jelolt), ha az nem
    a Strong-szintű szó: a címszó-feloldás ezt nevezi (D23 BDB-ROVIDITES-MAGYARAZAT)."""
    for m in reversed(list(bdb_rovidites._EGYUTT_RE.finditer(bek.szoveg()))):
        betu = m.group(1) or m.group(2)
        b = bdb_rovidites.alapbetu(betu)
        if b == 'י':
            fajta = FeloldasFajta.JAHVE_CIMSZO if kezdo == 'י' and cimszo_szoveg else FeloldasFajta.JAHVE
        elif b and b == kezdo and cimszo_szoveg:
            fajta = FeloldasFajta.CIMSZO
        else:
            fajta = FeloldasFajta.ALTALANOS
        belso = '<abbr title="%s">' % bdb_rovidites.feloldas(betu, cimszo_szoveg, kezdo)
        bek.javit(m.start(), m.end(), betu + '׳')
        cimszo = sajat if fajta in (FeloldasFajta.CIMSZO, FeloldasFajta.JAHVE_CIMSZO) else None
        bek.burkol(m.start(), m.start() + len(betu) + 1, Jeloles(JelFajta.ABBR_NYIT, Feloldas(fajta, cimszo), belso),
                   ABBR_ZAR)


# a BDB-fordítás szakszavai, forrásjelei és rövidítései (F241.Z16, O78): (a névtábla `bdb_szakszo` kulcsa, minta);
# a feloldás olvasói szövege a névtábláé
SZAKSZAVAK = (
    ('status_absolutus', re.compile(r'\bstatus absolutus\b')),
    ('status_constructus', re.compile(r'\bstatus constructus\b')),
    ('parhuzam', re.compile(r'\|\|')),
    ('forras_j', re.compile(r'(?<=\ba )J(?=-ben\b)')),
    ('forras_p', re.compile(r'(?<=\()P(?=[;)])')),
    ('zaw', re.compile(r'\bZAW\b')),
    ('kat', re.compile(r'\bKAT³')),
)


def szakszavak(bek):
    """A szakszavak (`SZAKSZAVAK`) a feloldásukkal (abbr). Ahol a szó jelölésbe nyúlna, jelöletlen marad."""
    talalatok = sorted(((m.start(), m.end(), kulcs) for kulcs, minta in SZAKSZAVAK
                        for m in minta.finditer(bek.szoveg())), reverse=True)
    for kezd, veg, kulcs in talalatok:
        try:
            bek.burkol(kezd, veg, Jeloles(JelFajta.ABBR_NYIT, Feloldas(FeloldasFajta.SZAKSZO, Kulcs(kulcs, 'SZAKSZAVAK')),
                                          '<abbr title="%s">' % kulcs), ABBR_ZAR)
        except JeloltHiba:
            continue


def karoli_szamozas(bek, terkep, karoli, b, strong):
    """A hivatkozások Károli-számozással, az eredeti (héber) szám jelölésével; a Károliban nem létező versre mutató
    hivatkozás mellé a hiány jele. `terkep`: {(könyv, fejezet, vers) az MT szerint: (fejezet, vers) a Károliban};
    `karoli`: (versek, könyvek). A jelölés belső alakjában álló vers (a kiemelés címe: a motívum Károli-verse) nem a szótár
    hivatkozása: nem váltódik át (F241-KI23.26)."""
    versek, konyvek = karoli
    if not terkep and not versek:
        return
    muveletek = []
    szoveg, jelolesek = bek.szoveg(), bek.jeloles_tartomanyok()
    tiltott, kiirt = False, None        # `kiirt`: a lapon utoljára kiírt fejezet (a folytatás vers-száma ahhoz tartozna)
    for m, konyv, fej, vers in szotari_hivatkozasok(szoveg):
        if any(a <= m.start() < z for a, z in jelolesek):
            continue
        tiltott = nem_tartalek(szoveg, m, tiltott)
        if not m.group('v3'):
            kiirt = fej
        if atvaltott(szoveg, m):
            continue
        cel = (terkep or {}).get((konyv, fej, vers))
        if cel and tiltott and (konyv, fej, vers) in getattr(terkep, 'tartalek', ()):
            cel = None
        if not cel:
            if versek and konyv in konyvek and '%s %s:%s' % (konyv, fej, vers) not in versek:
                muveletek.append((m.end(), m.end(), None, None, None))
            continue
        eredeti = '%s:%s' % (fej, vers)
        if m.group('k'):
            uj = '%s %s:%s' % (konyv, cel[0], cel[1])
            adat = (konyv, _egesz(cel[0]), _egesz(cel[1]))
        elif m.group('c2') or cel[0] != kiirt:
            uj = '%s:%s' % cel
            adat = (None, _egesz(cel[0]), _egesz(cel[1]))
        else:
            uj = cel[1]
            adat = (None, None, _egesz(cel[1]))
        kiirt = cel[0]
        muveletek.append((m.start(), m.end(), uj, eredeti, adat + (_egesz(fej), _egesz(vers))))
    for kezd, veg, uj, eredeti, adat in sorted(muveletek, key=lambda x: x[0], reverse=True):
        if uj is None:
            bek.beszur(kezd, Jeloles(JelFajta.NINCS_KAROLI, None, NINCS_KAROLI_BELSO))
        else:
            konyv = b.forrasszoveg('B18', 'szoveg_hu', adat[0], strong) if adat[0] else None
            bek.cserel_jelolesre(kezd, veg, Jeloles(JelFajta.KAROLI, KaroliSzam(konyv, *adat[1:]),
                                                    uj + KAROLI_BELSO % eredeti))


def _egesz(szam):  # ok: NINCS
    """A hivatkozás fejezet- vagy versszáma egészként (a jelölés adata szám, nem összerakott szöveg)."""
    if not re.fullmatch(r'\d+', str(szam)):
        raise JeloltHiba('a Károli-számozás nem egész számot kapott: %r' % (szam,))
    return int(szam)


_BDB_AZON_RX = re.compile(r'(?<![\w.])BDB(\d+)\b(?:\s+szócikk)?')


def azonosito_kapu(bek):
    """A régi lap a szövegben álló BDB-azonosítót („BDB9520”) olvasható alakra írta; az idézetben ilyen nem állhat."""
    if any(_BDB_AZON_RX.search(j.idezet_szoveg()) for j in bek.jeloltek()):
        raise JeloltHiba('a szótári szövegben BDB-azonosító áll; az olvasható alak sablonmondatot kér')


# --- a kódba írt forrásjavítások (DT-F218q, N-F218i) ------------------------------------------------------------------
# A felhasználó döntése (DT-F218q): a régi lánc forrásjavításai az átírás végéig kódban maradnak, és az S9 után
# javítótáblába kerülnek. Ez a jegyzék sorolja fel őket; a `teszt_kartya.KodbeliForrasjavitas` szerkezeti teszt
# bukik, ha a bemeneti rétegben (kartya.py, kartya_lap.py) jegyzéken kívüli függvény ír az idézet betűibe.
KODBELI_FORRASJAVITASOK = {
    'rovidites': 'az egybetűs rövidítés „׳א” forrásalakja „א׳”-re (DT445)',
    'takaritas': 'írásjel-takarítás: kódjel, üres zárójel, kettőzött elválasztó, szóköz az írásjel előtt',
    'belso_jelek_torlese': 'a BDB-fej nyers előtagja és a címszó belső számlálója (az irányjellel)',
    'digitalizalas_jelei': 'a rafe, a dupla vessző és a felső index jele',
}


# --- a kész lap lépései (a régi lánc 06., 07. és 12. lépése) ---------------------------------------------------------
_OLV_VEDETT = re.compile(r'<!--.*?-->|\]\([^)]*\)|<[^>]+>|\[\^[^\]]+\]')
_BACKTICK_RX = re.compile('`')      # a régi olvasói átírás a kódjelet törölte (a BDB-szöveg „Hiph`il” alakja)
_TAKARITAS = (
    (re.compile(r'\(\s*[;,·]?\s*\)'), ''),
    (re.compile(r'\(\s*[;,·]\s*'), '('),
    (re.compile(r'\s*[;,·]\s*\)'), ')'),
    (re.compile(r'(?:\s·){2,}\s'), ' · '),
    (re.compile(r';\s*;'), ';'),
    (re.compile(r',\s*,'), ','),
    (re.compile(r'(?<=\S)[ \t]{2,}'), ' '),
    (re.compile(r'(?<=\S)\s+([,.;:)])'), r'\1'),
    # a Thayer-forrás félvers- és hasábjele kapcsos zárójelben („1Kor 3:17{b}”, „1231{b}. o.”): a betű a számhoz tapad
    # (F241 D19, F286 H:1119, H:1148)
    (re.compile(r'(?<=\d)\{([a-d])\}'), r'\1'),
)


# A takarítás nyoma (F241; a szerkesztő, 2026-12-24: „mehet ez a javítás is a kiadás előtt.”): mit törölt, és mire utal.
# A minták csak írásjel- és szóközfutamon belül cserélnek (a kapcsos hasábjel és a kódjel kivételével), ezért futamonként
# mérhető, mi maradt a futamból.
TAKARITAS_KIESES = 'kieses'                 # üres zárójel, magában álló vagy szóközzel elválasztott kettőzés: kiesett elem
TAKARITAS_IRASIRANY = 'irasirany'           # héber szóra tapadó kettőzés: a szavak közti vessző csúszott a szósor végére
TAKARITAS_ELDONTETLEN = 'eldontetlen'       # nem héber szóra tapadó írásjel: alakból nem dönthető el
TAKARITAS_SZOKOZ = 'szokoz'                 # csak szóköz törlődött az írásjel mellől
TAKARITAS_JEL = 'jel'                       # kódjel, kapcsos hasábjel
TAKARITAS_OKOK = (TAKARITAS_KIESES, TAKARITAS_IRASIRANY, TAKARITAS_ELDONTETLEN, TAKARITAS_SZOKOZ, TAKARITAS_JEL)
_TAK_KORNYEZET = 40
_TAK_FUTAM_RX = re.compile(r'[\s;,.:·()]+')
_TAK_HELY_RX = re.compile(r'\(\s*[;,·]?\s*\)|\(\s*[;,·]+|(?:[;,·]\s*)+\)|;(?:\s*;)+|,(?:\s*,)+|·(?:\s*·)+')
_TAK_JEL_RX = re.compile(r'`|(?<=\d)\{[a-d]\}')
_TAK_TAPADT_RX = re.compile(r',,|;;|[,;]\)')
_TAK_HEBER_VEG_RX = re.compile('[\u0590-\u05ff\ufb1d-\ufb4f]$')
_TAK_JELOLES_RX = re.compile('<[^>]*>|[\u200e\u200f]')


@dataclasses.dataclass(frozen=True)
class TakaritasTorles:
    """A takarítás egy törlése: `darab` a `Bekezdes.darabok` indexe, `ok` a `TAKARITAS_OKOK` egyike."""
    kezd: int           # a futam helye a bekezdés takarítás előtti szövegében
    darab: int
    ok: str
    torolt: str         # az írásjelfutam a takarítás előtt
    maradt: str         # ami a futamból a lapon marad
    elotte: str
    utana: str


def _takaritva(resz):
    for _ in range(3):
        for rx, uj in _TAKARITAS:
            resz = rx.sub(uj, resz)
    return resz


def _takaritas_oka(elotte, futam):
    """A törlés oka a futam alakjából. A nyers szótárban a héber szósor végére csúszott vessző után irányjel áll
    („שֵׁם,‎, also”): a táblában ez héber szóra tapadó „,,” vagy „,)”; ahol szó esett ki, ott szóköz vagy üres zárójel maradt."""
    okok = []
    for m in _TAK_HELY_RX.finditer(futam):
        if not _TAK_TAPADT_RX.fullmatch(m.group(0)):
            okok.append(TAKARITAS_KIESES)
        elif _TAK_HEBER_VEG_RX.search(_TAK_JELOLES_RX.sub('', elotte + futam[:m.start()])):
            okok.append(TAKARITAS_IRASIRANY)
        else:
            okok.append(TAKARITAS_ELDONTETLEN)
    for ok in (TAKARITAS_KIESES, TAKARITAS_ELDONTETLEN, TAKARITAS_IRASIRANY):
        if ok in okok:
            return ok
    return TAKARITAS_ELDONTETLEN


def _elso_idezet(bek, kezd, veg):
    """A [kezd, veg) futamot érintő első idézet (`Jelolt`) indexe; a futam a keret szóközével is kezdődhet."""
    poz = 0
    for i, d in enumerate(bek.darabok):
        vege = poz + len(bek._t(d))
        if isinstance(d, Jelolt) and poz < veg and kezd < vege:
            return i
        poz = vege
    raise JeloltHiba('a takarítás futama nem érint idézetet: %r' % bek.szoveg()[kezd:veg])


def takaritas_torlesei(bek):
    """A `takaritas` törlései a szöveg rendjében, a takarítás ELŐTTI szövegen; a bekezdést nem módosítja."""
    szoveg = bek.szoveg()
    ki = []

    def jegyez(ok, kezd, veg, maradt):
        ki.append(TakaritasTorles(kezd, _elso_idezet(bek, kezd, veg), ok, szoveg[kezd:veg], maradt,
                                  _TAK_JELOLES_RX.sub('', szoveg[max(0, kezd - 3 * _TAK_KORNYEZET):kezd])[-_TAK_KORNYEZET:],
                                  _TAK_JELOLES_RX.sub('', szoveg[veg:veg + 3 * _TAK_KORNYEZET])[:_TAK_KORNYEZET]))

    for kezd, veg in _vedetlen_reszek(szoveg, _OLV_VEDETT, True):
        resz = szoveg[kezd:veg]
        esemenyek = [(m.start(), m.end(), TAKARITAS_JEL, m.group(0).strip('`{}')) for m in _TAK_JEL_RX.finditer(resz)]
        for m in _TAK_FUTAM_RX.finditer(resz):
            bal = 'x' if m.start() else ''      # a `\\S` előnézet: a szakasz elején nincs előző jel
            maradt = _takaritva(bal + m.group(0))[len(bal):]
            if maradt == m.group(0):
                continue
            nyers = re.sub(r'\s', '', m.group(0)) == re.sub(r'\s', '', maradt)
            esemenyek.append((m.start(), m.end(), TAKARITAS_SZOKOZ if nyers
                              else _takaritas_oka(szoveg[:kezd + m.start()], m.group(0)), maradt))
        for a, z, ok, maradt in sorted(esemenyek):
            jegyez(ok, kezd + a, kezd + z, maradt)
    return tuple(ki)


def takaritas(bek):
    """A régi olvasói átírás írásjel-takarítása (üres zárójel, kettőzött elválasztó, szóköz az írásjel előtt), soronként,
    a jelölésen kívül: a forrás digitalizálásának nyoma, forrásjavításként. Visszaadja a törléseket
    (`TakaritasTorles`): a lap szövegét ez nem érinti, a generálás a lap mellé írja (`<ID>_takaritas.tsv`)."""
    torlesek = takaritas_torlesei(bek)
    bek.sub(_BACKTICK_RX, '', vedett=_OLV_VEDETT, soronkent=True)
    for _ in range(3):
        for rx, uj in _TAKARITAS:
            bek.sub(rx, uj, vedett=_OLV_VEDETT, soronkent=True)
    return torlesek


FEJ_KERET = '**A szócikk nyelvi bevezetője.** '         # árnyék: s4.p2.app.fej.eleje
_FEJ_NYERS_RX = re.compile(r'(\*\*A szócikk (?:nyelvi bevezetője|feje \(nyelvi háttér\))\.\*\* )[HG]\d{1,4}[a-z]?\. [^\u0590-\ufb4f\[\n]*?'
                           r'(?=(?:[IV]+\. )?\[?[\u0590-\ufb4f])')
_SZAMLALO_RX = re.compile(r'(?:(?<=[\u0590-\ufb4f\]‎])‎?|(?<=Qal)|(?<=[`\']al)|(?<=[`\']el)|(?<=[`\']il)|'
                          r'(?<=Hiphil)|(?<=Hophal)|(?<=Niphal))_\d+(?=[\s,;.)\]])')


def belso_jelek_torlese(bek):
    """A BDB-fej nyers előtagja („H7451. ra ' ”) és a címszó belső számlálója („רַע‎_226”) nélkül (a régi
    `kesz_lap_utana`): a digitalizálás nyoma, forrásjavításként. A számláló előtti irányjel is törlődik."""
    szoveg = bek.szoveg()
    for m in reversed(list(_FEJ_NYERS_RX.finditer(szoveg))):
        bek.javit(m.end(1), m.end(), '')
    for m in reversed(list(_SZAMLALO_RX.finditer(bek.szoveg()))):
        bek.torol_lrm_is(m.start(), m.end())


_OU_VEDETT = re.compile(r'<!--.*?-->|<sup class="strong"[^>]*>[^<]*</sup>|<[^>]+>|`[^`]*`|\]\([^)]*\)|https?://\S+|'
                        r'(?:\\?\|\s*)?scope=.*?ts=[\dT:Z.-]+')
# A BDB felső indexe Ézsaiás könyvének részét jelöli (Isa^2: a 40–55., Isa^3: az 56–66. fejezet szerzője), nem fejezetet
# (DT-F241dnm, #33): „Ézs^2” → „a második Ézsaiás”, „Ézs^2, 3-nál” → „a második és a harmadik Ézsaiásnál”.
_EZSAIAS_RESZ = {'1': 'az első', '2': 'a második', '3': 'a harmadik'}
_EZSAIAS_RAG = {'ben': 'ban', 'nél': 'nál', 'nál': 'nál', 'ban': 'ban'}


def _ezsaias_resz(m):
    resz = _EZSAIAS_RESZ[m.group(1)]
    if m.group(2):
        resz += ' és ' + _EZSAIAS_RESZ[m.group(2)]
    return resz + ' Ézsaiás' + (_EZSAIAS_RAG[m.group(3)] if m.group(3) else '')


_BDB_CSERE = (
    (re.compile('ֿ'), ''),
    (re.compile(r'(?:\baz )?\bÉzs\^([123])(?!\d)(?:, ([23])(?![\d:]))?(?: ?-(ben|ban|nál|nél)\b)?'), _ezsaias_resz),
    (re.compile(r'(?<=[^\s,]),,'), ','),
    (re.compile(r' ?(?<!\[)\^ ?'), ' '),
    # a BDB szövegtanúinak gót betűs jelei a digitalizálásban betű+szám alakban (𝔊 = ᵐ5, 𝔖 = ᵑ6, 𝔗 = ᵑ7, 𝔙 = ᵑ9,
    # 𝔐 = ᵑ0; a ᵑ7^Jer a jeruzsálemi targum): olvasói névvel (F241 D19, F286 H:1480, H:1804, I:831; a ᵑ8 két
    # előfordulása bizonytalan, marad)
    (re.compile(r'ᵐ5(?=[^\s,;.)\]])'), 'Septuaginta '),
    (re.compile('ᵐ5'), 'Septuaginta'),
    (re.compile(r'ᵑ6(?=[^\s,;.)\]])'), 'Pesitta '),
    (re.compile('ᵑ6'), 'Pesitta'),
    (re.compile(r'ᵑ7(?=[^\s,;.)\]])'), 'Targum '),
    (re.compile('ᵑ7'), 'Targum'),
    (re.compile(r'ᵑ9(?=[^\s,;.)\]])'), 'Vulgata '),
    (re.compile('ᵑ9'), 'Vulgata'),
    (re.compile(r'ᵑ0(?=[^\s,;.)\]])'), 'maszoréta szöveg '),
    (re.compile('ᵑ0'), 'maszoréta szöveg'),
    # a ketív (írott) és a keré (olvasott) alak rövidítése (F286 H:1573)
    (re.compile(r'(?<![\w])Kt(?![\w])'), 'ketív'),
    (re.compile(r'(?<![\w])Qr(?![\w])'), 'keré'),
)


def digitalizalas_jelei(bek):
    """A BDB-átalakítás maradék jelei (a régi `bdb_sor`): a rafe, a dupla vessző, a felső index jele."""
    for rx, uj in _BDB_CSERE:
        bek.sub(rx, uj, vedett=_OU_VEDETT, soronkent=True)


# --- a BDB jelmagyarázatának jelei a lapon (F241-KI16, D7) ---------------------------------------------------------
# Egy jelmagyarázat két fogyasztóval: a jeleket és a feloldásukat a B84 (`bemenet.bdb_jelek`, az olvasó-szerver
# `konfig/bdb_jelek.tsv`-je) adja, kódbeli másolat nincs. A határ-szabály az olvasóé (`blokkok._HATAR`; a teszt egyezésüket
# őrzi): a jel előtt és után nem állhat betű, számjegy vagy héber karakter. A forrásjelek (J, E, P, D, H, R, JE) csak
# zárójelben jelölők: „(J)”, „(mind P)”, „(mindkettő J E)”.
_BDB_HATAR = r'\w֐-׿יִ-ﭏ'
_FORRAS_SZOKOTO = r'(?:mind|mindkettő|mindhárom)'


def _lapgen_cserelt(jel):
    """Igaz, ha a `_BDB_CSERE` a jelet önmagában is lecseréli (ᵐ5, ᵑ6, ᵑ7, ᵑ9, ᵑ0, Kt, Qr): a lapon már a csere szövege áll."""
    return any(rx.sub(uj, jel) != jel for rx, uj in _BDB_CSERE)


# A héber írás két blokkja (héber, ill. héber megjelenítési alakok): ezekben álló jel a `rovidites` dolga. A ⅏ (U+214F,
# szamaritánus Pentateuchus) nem héber karakter, a jelmagyarázat jele, jelölendő.
_HEBER_BLOKKOK = (('\u0590', '\u05ff'), ('\ufb1d', '\ufb4f'))
# A BDB „Szerző^Mű” hivatkozásában a `^` után a mű neve áll („Dr^Sm” = Driver: Notes on Samuel, „Bu^RS”, „Lag^Symm”,
# „Brock^Syr. Gr.”): ez nem a szerző vagy a szövegtanú jele, szerzőcímet nem kaphat. A `^` a `_BDB_CSERE`-ben szóközzé
# válik, ezért a jelölés a csere előtt fut (`kiejtes_menet`). Mérés: a teljes BDB-táblán 352 ilyen előfordulás.
_MU_JEL = '^'
# A „Ki” a magyar kérdőszó is („Ki a dicsőség királya?”, „Ki olyan, mint Isten?”), nem csak D. Kimhi jele: kérdőszó,
# ha idézőjel után áll, kötőjel követi („Ki-”), a következő szó az/ez/hát/olyan/teszi, vagy ugyanabban a tagmondatban
# (a következő „;” vagy „)” előtt, legfeljebb 60 karakteren belül) kérdőjel áll.
_KI_KERDO = re.compile(r"-|\s+(?:az|ez|hát|olyan|teszi)\b|[^;)\]]{0,60}?\?")
# A „Gr” ponttal („Gr.”) görög vagy grammatika rövidítés („Gr. σεῖστρον”, „Syr. Gr. § 76”), nem H. Graetz („Dy Che Gr”):
# a ponttal írt alak nem jelölődik (téves szerzőcím rosszabb a hiányzónál). Ugyanígy a „Th.” (folyóirat- és névrész:
# „ZWiss. Th.”, „Th. Nöldeke”, nem O. Thenius) és a „Syr.” (mű- és nyelvtancím: „Lex. Syr.”, „Brock^Syr. Gr.”,
# „Syr. Dreschtafel”), kivéve, ha közvetlenül szövegtanú-jel előzi meg („ᵑ7 Syr.”: a szír fordítás). A teljes BDB-táblán
# a 12 „Syr.”-ből 1, a 7 „Th.”-ból 0 jel (az Opus-újraellenőrzés lelete, F241-KI16-J1).
_PONTTAL_NEM_JEL = ('Gr', 'Syr', 'Th')
_SZOVEGTANU_ELOTTE = re.compile(r'(?:[ᵐᵑ]\d|\bAq|\bSymm|\bTheod)\.?[\s,;]*$')


def _nem_jel(jel, szoveg, m):
    """Igaz, ha a szójel-találat a szövegkörnyezete szerint nem a jelmagyarázat jele (l. fent)."""
    if jel == 'Ki':
        return szoveg[max(0, m.start() - 1):m.start()] == "'" or _KI_KERDO.match(szoveg, m.end()) is not None
    if jel in _PONTTAL_NEM_JEL:
        if szoveg[m.end():m.end() + 1] != '.':
            return False
        return not (jel == 'Syr' and _SZOVEGTANU_ELOTTE.search(szoveg[max(0, m.start() - 20):m.start()]))
    return False


@functools.lru_cache(maxsize=4)
def _bdb_jel_mintak(kulcs):
    """(szójel-minta, forrásjel zárójeles mintája, forrásjel-betű minta) a jelmagyarázatból; `kulcs`: ((jel, csoport,
    olvasói alak), …). Csak a minta van gyorsítótárban: a feloldás (a `BdbJel`) hívásonként a mostani jelekből jön (a
    `Forrasszoveg` egyenlősége a festett burkolót nem különbözteti meg). A lapgen más
    szabálya által már kezelt jel kimarad: a héber rövidítés (`rovidites`) és az, amit a `_BDB_CSERE` kicserél. Olyan
    jel, amelynek az olvasói alakja a jeltől eltér, és a `_BDB_CSERE` sem cseréli: BemenetHiba (a lap látható alakja
    nem dönthető el találgatás nélkül)."""
    szojel, forras = [], []
    for jel, csoport, olvasoi in kulcs:
        if csoport == bdb_jelek_be.FORRASJEL:
            forras.append(jel)
            continue
        if _lapgen_cserelt(jel) or any(a <= c <= z for c in jel for a, z in _HEBER_BLOKKOK):
            continue
        if olvasoi and olvasoi != jel:
            raise BemenetHiba('B84: a(z) %r jel olvasói alakja (%r) eltér a jeltől, és a lapgen `_BDB_CSERE`-je sem '
                              'cseréli: a lap látható alakja nincs döntve' % (jel, olvasoi))
        szojel.append(jel)
    szojel.sort(key=len, reverse=True)
    forras.sort(key=len, reverse=True)

    def esc(lista):
        return '|'.join(re.escape(x) for x in lista)
    szojel_rx = (re.compile(r'(?<![%s%s])(%s)(?![%s])' % (_BDB_HATAR, re.escape(_MU_JEL), esc(szojel), _BDB_HATAR))
                 if szojel else None)
    if forras:
        fj = esc(forras)
        zarojel_rx = re.compile(r'\(((?:%s\s+)?(?:%s)(?:\s+(?:%s))*)\)' % (_FORRAS_SZOKOTO, fj, fj))
        betu_rx = re.compile(r'(?<![\w])(%s)(?![\w])' % fj)
    else:
        zarojel_rx = betu_rx = None
    return szojel_rx, zarojel_rx, betu_rx


def bdb_jelek(bek, jelek):
    """A BDB-szöveg jelmagyarázatbeli jelei (tudós, kiadás, szövegtanú; a forrásjelek zárójelben) a feloldásukkal
    (abbr), az olvasó határ-szabályával. A már jelölt rövidítés (abbr) tartalma és a keret nem jelölődik, így a
    meglévő jelölés nem duplázódik. A `^` utáni mű-jel és a kérdőszó „Ki”, ponttal a „Gr” nem jel (l. fent). A lánc utolsó
    lépése a `_BDB_CSERE` (`digitalizalas_jelei`) előtt fut, hogy a „Szerző^Mű” `^` jele még látszódjék; a lapgen cserélte jelek
    (ᵐ5, Kt …) kimaradnak. `jelek`: a B84 (`bdb_jelek.b84_bdb_jelek`)."""
    jelek = tuple(jelek)
    szojel_rx, zarojel_rx, betu_rx = _bdb_jel_mintak(tuple((j.jel, j.csoport, j.olvasoi) for j in jelek))
    tabla = {j.jel: j for j in jelek}
    talalatok = []
    kezd = 0
    for d in bek.darabok:
        if isinstance(d, Jelolt):
            for eltolas, szoveg in d.jeloletlen_idezetek():
                alap = kezd + eltolas
                if szojel_rx is not None:
                    talalatok.extend((alap + m.start(), alap + m.end(), m.group(1)) for m in szojel_rx.finditer(szoveg)
                                     if not _nem_jel(m.group(1), szoveg, m))
                if zarojel_rx is not None:
                    for z in zarojel_rx.finditer(szoveg):
                        talalatok.extend((alap + z.start(1) + b.start(1), alap + z.start(1) + b.end(1), b.group(1))
                                         for b in betu_rx.finditer(z.group(1)))
        kezd += len(bek._t(d))
    for k, v, jel in sorted(talalatok, reverse=True):
        try:
            bek.burkol(k, v, Jeloles(JelFajta.ABBR_NYIT, Feloldas(FeloldasFajta.BDB_JEL, tabla[jel].feloldas),
                                     '<abbr title="%s">' % jel), ABBR_ZAR)
        except JeloltHiba:
            continue


def nfc(s):
    return unicodedata.normalize('NFC', s)


# --- a keret két alakja ------------------------------------------------------------------------------------------
class Keret:
    """A régi bekezdés keret-szövege két alakban: a kártya építésekor (`regi`, a régi Markdown-jelöléssel) és a kész
    lapon (`kesz`, a régi olvasói átírás után). A minták a lánc lépésének megfelelő alakot látják."""
    __slots__ = ('regi', 'kesz')

    def __init__(self, regi, kesz=None):
        self.regi, self.kesz = regi, regi if kesz is None else kesz



# --- a kártya pontjai: melyik vers melyik szótári ponton áll (a régi `gerinc_blokk` első fele) ---------------------
class Pontok:
    """A szó motívumbeli verseinek pontjai a szótárban. A kulcsok szakaszkulcsok ((szócikk, útvonal)); a versek a
    Károli-kulcsok. `gyenge`: {(vers, kulcs): [a bizonytalanság kódjai]}; `celok`: {kulcs: [(a kiemelendő vers alakja,
    sorszám)]}; `fej_celok`: {szócikk: [...]}; `tartomanyban`: [(vers, [Tartomany])]."""

    def __init__(self):
        self.vers_pont, self.gyenge, self.eros = [], {}, set()
        self.celok, self.fej_celok, self.hordozo = {}, {}, set()
        self.nem_idezett, self.tartomanyban, self.pont_nelkul = [], [], []


def bizonytalan_kodok(r, vers_sorai=None):
    """A példahely-sor bizonytalanságának kódjai (a régi `vj_bizonytalan` szabálya); üres: biztos sor.
    `vers_sorai`: a szó minden BDB-példahely-sora erre a versre (a G11 szabályához, `ketes_pont`)."""
    kodok = [o for o in (r.get('okkod') or '').split(',') if o in bdb_vj_szabaly.BIZONYTALAN_OK]
    if r.get('vers_feloldas') in bdb_vj_szabaly.BIZONYTALAN_VERS:
        kodok.append(r['vers_feloldas'])
    if ketes_pont(r, vers_sorai) is not None:
        kodok.append(BIZONYTALAN_PONT)
    return kodok


_TANU_OKOK = ('ketes:jp_tanu_elter', 'ketes:jp_tanu_sefaria')
_NEM_PONT = ('fej', 'cim')


def idezo_pontok(vers_sorai):
    """A pontok ((szócikk, útvonal)), amelyek alatt a BDB a verset maga idézi: a szó példahely-sorai erre a versre, a fej
    és a cím nélkül (G11, mintaív 8.)."""
    return {(s['bdb_id'], s['utvonal']) for s in vers_sorai if s['utvonal'] not in _NEM_PONT}


def ketes_pont(r, vers_sorai=None):
    """A jelentéspont kétessége (SEMA 2.29 `bizonyossag`): egy predikátum minden blokknak (Z13, O36, D55 7.).
    None: biztos; `PontKetesseg.TANU`: független tanú más pontot ad; `PontKetesseg.ILLESZTES`: a hely gépileg nem
    rendelhető biztosan ponthoz (`jp_illesztes`, `jp_hatar`, `jp_tavol`).

    G11 (mintaív 8., F285; mérve: a három lap tanú-kétes soraiból 98-nál a BDB a verset egyetlen pont alatt idézi): ahol
    a BDB a helyet maga idézi az adott pont alatt, és a szó soraiban a vers más pont alatt nem áll (`vers_sorai`), a
    tanú eltérése nem teszi kétessé a pontot: None. Ahol a vers két pont alatt is áll, a tanú-kétesség marad (a 2. tábla
    jegyzete ezt mondja: `e2.jm.ketes.tanu`). A gépi illesztés kétessége marad."""
    b = (r.get('bizonyossag') or '').strip()
    if not b.startswith('ketes'):
        return None
    if b not in _TANU_OKOK:
        return PontKetesseg.ILLESZTES
    if vers_sorai is not None and r['utvonal'] not in _NEM_PONT \
            and idezo_pontok(vers_sorai) == {(r['bdb_id'], r['utvonal'])}:
        return None
    return PontKetesseg.TANU


BIZONYTALAN_PONT = 'ketes_pont'


def mas_igetorzs(sor_k, kut_k):
    """Igaz, ha a két szakasz ugyanannak a szócikknek két különböző igetörzse alatt áll."""
    # az útvonal eleje az igetörzs neve („Qal”, „Hiph'il.A”), vagy nem törzs („-”, „fej”, „tagolatlan”, szám)
    a, b = (k[1].split('/')[0].split('.')[0] for k in (sor_k, kut_k))
    return sor_k[0] == kut_k[0] and a != b and a[:1].isupper() and b[:1].isupper()


def pelda_ketes_szo(g, vers, strong_kod):  # ok: DT385
    """Igaz, ha a szó a versben többször áll, és a szótár idézete nem mondja meg, melyikre gondol; a kifejezéssel
    azonosított idézet (`konfig.KIFEJEZES_PELDAHELYEK`) nem ilyen. A 2. tábla és a 4.2 kártya közös szabálya."""
    return g.token_szam(vers, strong_kod) >= 2 and (strong_kod, vers) not in konfig.KIFEJEZES_PELDAHELYEK


def bdb_pontok(g, strong_kod, versek, kut_kulcsok, fa, kut_versek=None):
    """A BDB-kártya pontjai a versekre (a motívum versei a szó soraiból, a sorok rendjében) és a szerkesztői
    jelentésszámokra (`kut_kulcsok`). `fa`: a `kartya_fa` eredménye.

    `kut_versek` ({vers kódja: kutatói kulcs}; F270, HF12): a kétszer (vagy többször) álló szónál a kártya ugyanazt
    mondja, mint a 2. tábla (`szotari_gerinc._cimke_token`, `TOBB_TOKEN`): ha a versben a szó legalább kétszer áll,
    a példahely-sor pontja csak akkor kerül a pontokhoz, ha a vers kutatói kulcsa megvan, leképezhető a BDB
    szakaszára, és a sor szakasza ez alá esik (a fej-sornál a fej-kulcs); különben a vers pont nélkül áll.
    Kivétel (a szerkesztő, 2026-12-27, F241-KI23.26): ha a sor pontja a kutatói kulcsétól eltérő igetörzsben áll, a
    szótár a vers másik szavára hivatkozik, ezért ez a pont is kiíródik (1Móz 6:12: Niph'al és Hiph'il 2)."""
    from lapgen.bemenet import gerinc as gerinc_be   # a gerinc a kartya-modult importálja: késői import
    kut_versek = kut_versek or {}
    szocikkek, elnyelt = fa
    teljes_ut = {(k[0], utvonal_vag(k[1])): k for sz in szocikkek for k, _j, _h, _a, _f in sz['szakaszok']}
    p = Pontok()

    def pont(vers, k, r):
        p.vers_pont.append((vers, k))
        okok = bizonytalan_kodok(r, g.vers_sorok(strong_kod, vers))
        if okok:
            p.gyenge.setdefault((vers, k), set()).update(okok)
        else:
            p.eros.add((vers, k))

    def cel(hova, keres, azon, kulcs=None, cimke=None):
        elem = (keres, azon) if cimke is None or cimke == keres else (keres, azon, cimke)
        if hova[1] == 'fej':
            p.fej_celok.setdefault(hova[0], []).append(elem)
        else:
            p.celok.setdefault(hova, []).append(elem)
            p.hordozo.add(hova)
        if kulcs is not None:
            p.hordozo.add(kulcs)

    for vers in dict.fromkeys(versek):
        sorok = g.vers_sorok(strong_kod, vers)
        tobb_token = bool(sorok) and pelda_ketes_szo(g, vers, strong_kod)
        kut_k = None
        if tobb_token and kut_versek.get(vers):
            kut_k = g.kutatoi_szakasz('BDB', strong_kod, kut_versek[vers])
        if not sorok:
            tart = g.tartomanyban(strong_kod, vers)
            if tart:
                p.tartomanyban.append((vers, tart))
            else:
                p.nem_idezett.append(vers)
        for r in sorok:
            b_id, _ok = g.pelda_szocikk(strong_kod, r)
            if b_id is None:
                p.pont_nelkul.append(vers)
                continue
            if tobb_token:
                sor_k = (b_id, 'fej') if r['utvonal'] == 'fej' else teljes_ut.get((b_id, utvonal_vag(r['utvonal'])))
                if kut_k is None or sor_k is None or not (gerinc_be.kulcs_ala_esik(sor_k, kut_k) or mas_igetorzs(sor_k, kut_k)):
                    p.pont_nelkul.append(vers)
                    continue
            if r['utvonal'] == 'fej':
                pont(vers, (b_id, 'fej'), r)
                cel(elnyelt.get((b_id, 'fej'), (b_id, 'fej')), vers, r['sorszam'])
                continue
            k = teljes_ut.get((b_id, utvonal_vag(r['utvonal'])))
            if k is None:
                if r['utvonal'] == 'tagolatlan':
                    pont(vers, (b_id, 'tagolatlan'), r)
                else:
                    p.pont_nelkul.append(vers)
                continue
            pont(vers, k, r)
            keres, cimke = vers, None
            # a forrásjavított sornál a magyar szöveg a gondozott számot hordozza (`mt_vers`), nem a forrás hibásat (HF30)
            if ((r.get('vers_feloldas') or '').startswith('atkulcsolt')
                    or 'forras_javitas' in (r.get('okkod') or '').split(',')) and r.get('mt_vers') \
                    and r['mt_vers'].rsplit(' ', 1)[0] == vers.rsplit(' ', 1)[0]:   # könyvön belüli eltolás
                keres, cimke = r['mt_vers'], vers   # a BDB a héber számozással idéz; a címke a Károli-vers (O66)
            cel(elnyelt.get(k, k), keres, r['sorszam'], k, cimke)
    for kk in kut_kulcsok:
        k = g.kutatoi_szakasz('BDB', strong_kod, kk)
        if k:
            p.hordozo.add(k)
    return p


def utvonal_vag(utvonal):
    while utvonal.endswith('/-'):
        utvonal = utvonal[:-2]
    return utvonal


def hivatkozas_szam(g, strong_kod, fa):
    """A szakaszok hivatkozásszáma a feloldott példahely-sorokból (a régi `bdb_hivatkozas_szam`): {kulcs: szám}."""
    szocikkek, _elnyelt = fa
    teljes_ut = {(k[0], utvonal_vag(k[1])): k for sz in szocikkek for k, _j, _h, _a, _f in sz['szakaszok']}
    db = {}
    for r in g.feloldott_sorok(strong_kod):
        b_id, _ok = g.pelda_szocikk(strong_kod, r)
        if b_id is None:
            continue
        k = (b_id, 'fej') if r['utvonal'] == 'fej' else teljes_ut.get((b_id, utvonal_vag(r['utvonal'])))
        if k is not None:
            db[k] = db.get(k, 0) + 1
    return db


# --- kiejtés-pótlás a kész lapon (a régi lánc 10. lépése; a minta a kiejtés-szolgáltatásé, GK-13) ---------------
def latott_kulcsok(szoveg, latott):
    """A szöveg héber és görög szavainak kulcsai a látott szavak közé (a nyelvrész már kiírt, nem idézet sorai)."""
    szavak_be.latott_kulcsok(szoveg, latott)


def kiejtes_potlas(bek, kovetkezo, latott, kiejto):
    """Egy kész sor (`Bekezdes`, kész keret): a szakaszban először álló szó után a kiejtés, ha nincs mellette (a régi
    szabály). `kiejto(szó)`: Forrasszoveg vagy None. A beszúrás csak a szegmentált idézetbe kerülhet."""
    bek.kesz = True
    for hol, jav in reversed(szavak_be.potlas_helyek(bek.szoveg(), kovetkezo, latott, kiejto)):
        bek.beszur(hol, kiejtes_jel(jav))


def thayer_pontok(g, strong_kod, versek, kut_kulcsok, fa):
    """A Thayer-kártya pontjai (a régi `gerinc_blokk` Thayer-ága): a Thayer saját példahelyei; bizonytalan sor és
    verstartomány itt nincs, a szócikk egyetlen (azonosítója üres)."""
    szocikkek, _elnyelt = fa
    teljes_ut = {(k[0], utvonal_vag(k[1])): k for sz in szocikkek for k, _j, _h, _a, _f in sz['szakaszok']}
    p = Pontok()
    for vers in dict.fromkeys(versek):
        sorok = g.thayer_vers_sorok(strong_kod, vers)
        if not sorok:
            p.nem_idezett.append(vers)
        for r in sorok:
            if r['utvonal'] == 'fej':
                p.vers_pont.append((vers, ('', 'fej')))
                p.eros.add((vers, ('', 'fej')))
                p.fej_celok.setdefault('', []).append((vers, r['sorszam']))
                continue
            k = teljes_ut.get(('', utvonal_vag(r['utvonal'])))
            if k is None:
                if r['utvonal'] == 'tagolatlan':
                    p.vers_pont.append((vers, ('', 'tagolatlan')))
                    p.eros.add((vers, ('', 'tagolatlan')))
                else:
                    p.pont_nelkul.append(vers)
                continue
            p.vers_pont.append((vers, k))
            p.eros.add((vers, k))
            p.celok.setdefault(k, []).append((vers, r['sorszam']))
            p.hordozo.add(k)
    for kk in kut_kulcsok:
        k = g.kutatoi_szakasz('Thayer', strong_kod, kk)
        if k:
            p.hordozo.add(k)
    return p
