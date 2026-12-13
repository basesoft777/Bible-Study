"""szotari_glossza.py — a szótári szakasz olvasói meghatározása (glossza), közös szabály (F187, egy szabály, egy hely).

A lexikonlap 4.2-es kétrétegű kártyája (`lexikon_general.bdb_olvasoi_reteg`, `gerinc_szakasz_lista`) és az olvasó-szerver
szó-lapjának Thayer-része (`olvaso_szerver/blokkok.py`, `_r_magyar_gorog`) ugyanezt használja:

- `olvasoi_glossza`: a jóváhagyott címke (`adat/szotar_szakasz_cimke.tsv`), ennek híján a magyar szöveg első tagmondata;
- `thayer_glossza`: ugyanez a görög szó előtt elvágva; `thayer_fej_glossza`: a Thayer-fej meghatározása;
- `thayer_csak_alak`: a meghatározás nélküli Thayer-szakasz kimondott ténye.

Csak standard könyvtár; a lexikon_general.py innen importálja (a nevei ott is elérhetők).
"""
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _torzs_norm(s):
    return re.sub(r"[\s'`’ʼ]", '', s or '').lower()


def vegyes_cim_nelkul(jel, szoveg):
    """„Hithpa'el — Hithpael — perfectum …”: a szöveg elején a jel törzsnevének másik írásmódja elmarad (egy alak)."""
    torzs = (jel or '').split(' ')[0]
    if not torzs or not torzs[0].isalpha() or len(torzs) < 3:
        return szoveg or ''
    m = re.match(r'\s*([^\s—–,;:]+)[\s—–,;:]*', szoveg or '')
    if m and _torzs_norm(re.sub(r'_\d+$', '', m.group(1))) == _torzs_norm(torzs):
        return (szoveg or '')[m.end():]
    return szoveg or ''


_GLOSSZA_VAG = re.compile(r'[(\[;:=^]|\s[—–]\s|(?:(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+|[֐-׿יִ-ﭏ](?![֐-׿יִ-ﭏ]*\s*\+)|\s(?:l\.|vö\.|ld\.|stb\.)(?:\s|$)|\s(?:J|E|P|D)\b')

_ELSO_ZAROJEL = re.compile(r'\([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű ]{1,20}\)\s*(?=[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2})')


# F csoport (DT-F241tmj): „a. בַּמָּה_9, בַּמֶּה_19 miben ?”, „a. ׳ע בְ: a vétek …”: a héber előtagban `_9` jelű változat,
# vessző vagy kettőspont is áll; csak akkor él, ha a szokásos előtag-levágás után nem marad meghatározás.
_HEBER_ELOTAG_BOVITETT = re.compile(r'^\s*(?:(?:[֐-׿יִ-ﭏ()\u200e\u200f־]|_\d+|[,:|](?=\s))+\s*)+')


def _heber_elotag_bovitve(s):
    m = _HEBER_ELOTAG_BOVITETT.match(s)
    if m and re.search('[֐-׿יִ-ﭏ]', m.group(0)) and re.match(r'[a-záéíóöőúüű]{2}', s[m.end():]):
        return _igehely_elotag_nelkul(s[m.end():])
    return None


def _glossza_nyers(jel, szoveg):
    """A címke nélküli glossza előkészített forrása: (a szöveg a jel, a sorszám és az előtag nélkül, a vágás helye vagy
    None). A vágás előtti rész a glossza nyers alakja; a `bdb_olvasoi_glossza` is ebből dönt (egy szabály, egy hely)."""
    s = vegyes_cim_nelkul(jel, jelolo_levag(szoveg or '', jel))
    s = re.sub(r'_\d+', '', re.sub(r'^\s*(?:(?:\d+|[a-z])\.\s*)+', '', s)).lstrip(' =—–-')
    s2 = _glossza_elotag_nelkul(s)
    # DT-F241tmj, E csoport: „בֶּןבִּֿנְךָ = unokád 2Móz 10:2”: a héber előtag levágása után az egyenlőségjel is előtag
    # (a vágás különben a szöveg elején üresre vág)
    s = s2.lstrip(' =') if s2 != s and s2.lstrip().startswith('=') else s2
    # a meghatározás elején álló rövid zárójeles pontosítás („(mély) tenger, amely …”) a meghatározás része: a vágás
    # utána kezdődik, különben a pont üres maradna (F241.Z16, O39/O77: a címke nélküli BDB-pont)
    eleje = _ELSO_ZAROJEL.match(s)
    m = _GLOSSZA_VAG.search(s, eleje.end() if eleje else 0)
    if m and not re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', s[:m.start()]):
        b = _heber_elotag_bovitve(s)
        if b is not None:
            return _glossza_nyers_vag(b)
    return s, (m.start() if m else None)


def _glossza_nyers_vag(s):
    eleje = _ELSO_ZAROJEL.match(s)
    m = _GLOSSZA_VAG.search(s, eleje.end() if eleje else 0)
    return s, (m.start() if m else None)


def olvasoi_glossza(jel, cimke, szoveg):
    """A jelentés rövid magyar meghatározása az olvasói réteghez: a jóváhagyott címke, ennek híján a magyar szöveg
    első tagmondata az első zárójel, igehely, héber szó, rövidítés vagy hivatkozó szó előtt; None, ha nem marad szó."""
    if cimke:
        return vegyes_cim_nelkul(jel, cimke).strip(' ,;—–-') or None
    s, vag = _glossza_nyers(jel, szoveg)
    if vag is not None:
        s = s[:vag]
    s = re.sub(r'\s+', ' ', s).strip(' ,.;—–-')
    s = re.sub(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de|mind|mindkettő))+$', '', s).rstrip(' ,;—–-')
    s = re.sub(r',\s+így$', '', s)    # „akárki, akármi, így 3:6”: az „így” az igehelyet vezeti be (DT-F241tmj)
    if len(s) > 70:
        s = s[:70].rsplit(' ', 1)[0].rstrip(' ,;') + '…'
    # az alakjegyzékkel nyíló szakasz („perfectum …”, „participium …”) első szava nyelvtani alak, nem jelentés
    if _ALAKTANI_KEZDET.match(s):
        return None
    if s.lower() in ('stb', 'vö', 'l', 'olv', 'ld'):       # a vágás előtt csak rövidítés maradt (DT-F241tmj)
        return None
    return s if re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', s) else None


# F182 (N139, F29/F34): a szakasz elején álló, meghatározás előtti elem (a forrás-besorolás, a „+ <héber> <nyelvtani>:”
# szerkezet, a héber kifejezés) nem a glossza; utána áll a meghatározás. Csak az elejéről vág; ha utána nem marad szó, a
# szöveg változatlan.
_FORRAS_ELOTAG = re.compile(r'^\s*(?:a|az)\s+(?:[JEPDHR]|JE)(?:\s*\((?:[JEPDHR]|JE)\))?\s+szerint\s+')
_PLUSZ_ELOTAG = re.compile(r'^\s*\+\s*[֐-׿יִ-ﭏ][^:]{0,40}:\s*')
_HEBER_ELOTAG = re.compile(r'^\s*(?:[֐-׿יִ-ﭏ()\u200e\u200f־]+\s*)+')


def _glossza_elotag_nelkul(s):
    for rx in (_FORRAS_ELOTAG, _PLUSZ_ELOTAG):
        m = rx.match(s)
        if m and re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', s[m.end():]):
            return s[m.end():]
    m = _HEBER_ELOTAG.match(s)
    # A héber elöljáró a „+ személy/dolog” szerkezetben a jelentés része (pl. ל + személy,
    # אֶל + személy); ne dobjuk el úgy, mint a héber címszót a magyar glossza elől.
    if m and not s[m.end():].lstrip().startswith('+') and re.search('[֐-׿יִ-ﭏ]', m.group(0)) and \
            re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', s[m.end():]):
        # a héber kifejezés utáni magyar meghatározás; a benne álló zárójeles magyarázat elmarad („gonosz (ártalmas) tervet”)
        return _igehely_elotag_nelkul(re.sub(r'\s*\([^()]*\)', '', s[m.end():], count=1))
    return s


# DT-F241tmj, D csoport: „c. עַלאַֿחֲרֵי Ez 41:15 mellett, valaminek a hátánál”: a héber kifejezés után közvetlenül az igehely
# áll, és csak utána a meghatározás; az igehely a héber előtag része (a vágás különben a szöveg elején üresre vág).
_IGEHELY_ELOTAG = re.compile(r'^\s*(?:(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+(?:[-–,;]\s*\d+(?::\d+)?)*[,;]?\s+'
                             r'(?=[a-záéíóöőúüű]{2})')


def _igehely_elotag_nelkul(s):
    m = _IGEHELY_ELOTAG.match(s)
    if not m:
        return s
    # „azt jelenti: azon felül, ami …”: a kettőspont a magyarázat bevezetője, a vágás előtti rész nem a jelentés
    if re.match(r'[^;:.(]*:', s[m.end():]):
        return s
    # az igehely utáni meghatározás az első mondatvégig tart: a „Jób 41:13 lehelete szenet gyújt (a krokodilusról). A rész
    # a könyv …” a zárójel elhagyása után különben a következő mondatot is a glosszába húzná (H5315/39, ANTROP-001)
    v = _MONDATVEG.search(s, m.end())
    return s[m.end():v.start()] if v else s[m.end():]


_MONDATVEG = re.compile(r'(?<=[a-záéíóöőúüű]{3})\.\s+(?=[A-ZÁÉÍÓÖŐÚÜŰ])')   # rövidítés („l.”, „vö.”, „d.”) nem mondatvég


_ALAKTANI_KEZDET = re.compile(r'(?i)(?:perfectum|imperfectum|participium|infinitivus|imperativus|status|suffixum|többes '
                              r'szám|egyes szám|hímnemű|nőnemű|jussivus|cohortativus)\b')


def jelolo_levag(szoveg, jel):
    """A szótári szöveg elejéről a saját tagolási jelét (`3`, `2. a.`, `c.`) levágja, ha az a címke
    `jel`-ének része: a kibontott szakaszon a jel a címkében már áll, az idézetben nem ismétlődik.
    A betűjelet csak ponttal vágja (a névelő `a` így nem jel); más kezdet változatlan marad."""
    jelek = set(t for t in re.split(r'[.\s]+', jel or '') if re.fullmatch(r'\d+|[a-z]', t))
    s = szoveg or ''
    while True:
        m = re.match(r'\s*(\d+)\.?\s+|\s*([a-z])\.\s+', s)
        if not m or (m.group(1) or m.group(2)) not in jelek or not s[m.end():].strip():
            return s
        s = s[m.end():]


_GOROG_BETU_RX = re.compile('[Ͱ-Ͽἀ-῿]')
_KLASSZIKUS = re.compile(r'(?i)\b(?:Plat[óo]n|Xenoph[óo]n|Arisztotel[ée]sz|Aristotle|Aeschylus|Aiszkh[üu]losz|Euripid[ée]sz?|'
                         r'H[ée]rodotosz|Herodotus|Hom[ée]rosz|Plutarkhosz|Plutarch|Pol[üy]bi(?:osz|us)|Josephus|Phil[óo]n?|'
                         r'Thuk[üy]did[ée]sz|Thucydides|Diodorus|Lukianosz|Lucian|Szophokl[ée]sz|Sophocles|Pindarosz|'
                         r'D[ée]mosthen[ée]sz|Isokrat[ée]sz|Aelian|Dionysius|mások)\b')


def _zarojel_nelkul(s):
    """A (beágyazott) zárójeles részek elhagyása."""
    ki, mely = [], 0
    for c in s or '':
        if c == '(':
            mely += 1
        elif c == ')':
            mely = max(0, mely - 1)
        elif not mely:
            ki.append(c)
    return ''.join(ki)


_THAYER_META = re.compile(r'(?i)Septuaginta|használ|\bidő\b|aoriszt|alakban|szenvedő|melléknévi igenév|rokon|óta\b|kezdve|'
                          r'írásokban|\bvö\.|\bl\.\s|nőnemű|hímnemű|semlegesnemű|főnév|ige\b|^\s*csak\b')


def _nyers(hu):
    """A Thayer-szöveg normalizálás előtti alakja (DT-F241ab, DT-F241tmb): a lapgen normalizálója
    (`lapgen.bemenet.thayer_normalizalo.NormalizaltSzoveg`) `nyers` mezőben hordozza; más szövegnél maga a szöveg."""
    return getattr(hu, 'nyers', hu)


def _normalizalt(hu, g):
    """A nyersből kinyert glossza a normalizált szöveg alakjában (a kiválasztás nem változik, csak a normalizáló saját
    cseréi látszanak); nem normalizált szövegnél változatlan."""
    return hu.reszlet(g) if g and hasattr(hu, 'reszlet') else g


def thayer_fej_glossza(hu):
    """A normalizált Thayer-szövegnél a kiválasztás a nyers alakból történik (`_nyers`, `_normalizalt`). """
    return _normalizalt(hu, _thayer_fej_glossza(_nyers(hu)))


def _thayer_fej_glossza(hu):
    """A Thayer-szócikk fejének magyar meghatározása: a zárójelek nélküli szöveg „:” és „;” határolta első olyan része, amelyben
    nincs görög vagy héber betű, igehely és nyelvtani/forrásmegjegyzés („átkozott, utálatos, … Isten átka alatt álló”). None,
    ha a fej csak alakot és forrást közöl."""
    for resz in re.split(r'[:;]', _zarojel_nelkul(hu)):
        r = resz.strip(' ,.—–-')
        if (not r or _GOROG_BETU_RX.search(r) or re.search('[֐-׿]', r) or re.search(r'\d+:\d+|\d', r)
                or _THAYER_META.search(r) or _KLASSZIKUS.search(r)):
            continue
        g = olvasoi_glossza('', '', r)
        if g:
            return g
    return None


def thayer_glossza(jel, cimke, hu):
    """A normalizált Thayer-szövegnél a kiválasztás a nyers alakból történik (`_nyers`, `_normalizalt`); a jóváhagyott
    címke változatlan."""
    g = _thayer_glossza(jel, cimke, _nyers(hu))
    return g if cimke else _normalizalt(hu, g)


def _thayer_glossza(jel, cimke, hu):
    """A Thayer-szakasz olvasói meghatározása: a jóváhagyott címke, ennek híján a magyar szöveg első tagmondata (mint a
    BDB-nél), a görög szó előtt elvágva."""
    g = olvasoi_glossza(jel, cimke, hu)
    if g and not cimke:
        m = _GOROG_BETU_RX.search(g)
        if m:
            g = g[:m.start()].strip(' ,;:—–-') or None
            g = re.sub(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de))+$', '', g) if g else None
    if not g and not cimke:
        g = _idezett_jelentes(hu)   # F270.B-2 (HF31): a szakasz a görög kifejezéssel nyílik, a jelentés az idézőjelben áll
    return g if g and re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', g) else None


_IDEZET_RX = re.compile('„([^„”]{3,400})”')
_MAGYAR_SZO_RX = re.compile(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2,}')


def _idezett_jelentes(hu):
    """A görög kifejezéssel nyíló Thayer-szakasz tartaléka: az első „…” idézet, amelyben nincs görög vagy héber betű és
    legalább két magyar szó áll; a meglévő vágás- és hosszszabály (`olvasoi_glossza`) szerint. None, ha nincs ilyen
    (a tisztán alakot közlő szakasz marad „csak alak”)."""
    for m in _IDEZET_RX.finditer(hu or ''):
        t = m.group(1)
        if _GOROG_BETU_RX.search(t) or re.search('[֐-׿יִ-ﭏ]', t) or len(_MAGYAR_SZO_RX.findall(t)) < 2:
            continue
        g = olvasoi_glossza('', '', t)
        if g and re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{3}', g):   # a 2 betűs maradék („az”, „én”) még nem meghatározás
            return g
    return None


def thayer_csak_alak(hu):
    """A meghatározás nélküli Thayer-szakasz kimondott ténye (F187, T5): párhuzamot vagy alakot közöl."""
    return 'a szótár csak párhuzamot közöl' if _KLASSZIKUS.search(_nyers(hu) or '') else 'a szótár csak alakot közöl'


# --- a BDB-glossza első tagmondata példaleírás (F270.B-3, HF-K4; az F269 HF01 szabálya a forrás ismeretében) -------
_PELDA_MELLEKMONDAT_RX = re.compile(
    r',\s*(?:amely|amelyet|amelyben|amelynek|amelyek|aki|akit|akinek|akik|ami|amit|aminek|ahol|amikor)\b[^,]*$')
_ROL_SZO_RX = re.compile(r'^\S+r[óő]l$')
_ELOREMUTATO_RX = re.compile(r'\b(?:azok(?:nak|at|ra|ban|ból|tól|hoz)?|azon|annak|azt|azzal|attól|ahhoz|abban|arra|abból|'
                             r'az\s+az?)\b', re.IGNORECASE)
_IGEHELY_KEZDET_RX = re.compile(r'(?:(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+')
_BIRTOKOS_TETEL_RX = re.compile(r'(?<![\w])([^\W\d_]{2,}é)\s+(?:(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+)')
_BIRTOKOS_ABLAK = 300
_MELLEKMONDAT_MIN_SZO = 3
_SZAM_GLOSSZA_ELOTAG = re.compile(r'^(?:egyes|többes)\s+szám\s*:\s*', re.IGNORECASE)
_ZARO_ALAKTANI_ADAT = re.compile(r'\s*,?\s+status\s+(?:constructus|absolutus)\s*$', re.IGNORECASE)
_ALAK_ES_JELENTES = re.compile(
    r'^\s*(?:(?:perfectum|imperfectum|participium|infinitivus|imperativus|'
    r'\d+\.|hímnemű|nőnemű|egyes|többes|szám|suffixummal|absolutus|constructus)\s+)+'
    r'[\u0590-\u05ff\ufb1d-\ufb4f]+\s+'
    r'(?P<gl>[a-záéíóöőúüű][a-záéíóöőúüű, ]{2,85}?)\s+'
    r'(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6}\s+)?\d+:\d+')
_ALAKTANI_MEGJEGYZES = re.compile(r'(?i)^(?:consecutivummal|suffixummal)$')


def mellekmondat_le(glossza):
    """A glossza a záró vonatkozó mellékmondat nélkül (F269, HF01); ha nincs ilyen, változatlan; ha a maradék nem
    tartalmaz legalább 2 betűs szót, vagy egyetlen `-ról`/`-ről` végű szó, None."""
    m = _PELDA_MELLEKMONDAT_RX.search(glossza)
    if not m:
        return glossza
    maradek = glossza[:m.start()].strip(' ,;—–-')
    if not re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', maradek) or _ROL_SZO_RX.match(maradek):
        return None
    return maradek


# DT-F241tmg: a szófaj-előtagos BDB-fej („[גָּלַשׁ] ige ülni, felülni …”, „I. סִיר főnév hímnemű^Jer 1:13 fazék (…”):
# a lemma (héber alak, szögletes zárójelben is), utána a szófaj, a nem, a törzs és a nyelvtani igehely; a jelentés ezek
# után áll. Csak a lemma + legalább egy szófaj után, és csak akkor, ha a meglévő szabályok nem adtak glosszát.
_FEJ_LEMMA_RX = re.compile(r'^[\[(]?[\u0591-\u05F4\uFB1D-\uFB4F]+[\]),]*$')
_FEJ_ROMAI_RX = re.compile(r'^(?:I{1,3}|IV|VI{0,3}|IX|X)\.$')
_FEJ_TORZS_RX = re.compile(r"^(?:Qal|Niph`?al|Pi`?el|Pu`?al|Hiph`?il|Hoph`?al|Hithpa`?el|Hithpo`?el|Hithpolel|Hithpalpel|"
                           r"Pilpel|Pilel|Polel|Pol`?al|Po`?el|Pe`?al|Pa`?el|Aph`?el|Haph`?el|Hithpe`?el|Ithpe`?el|"
                           r"Ithpa`?al|Hishtaphel)(?:_\d+)?$")
_FEJ_SZOFAJ = frozenset(('ige', 'főnév', 'melléknév', 'határozószó'))
_FEJ_JEGY = _FEJ_SZOFAJ | frozenset(('hímnemű', 'nőnemű', 'és', 'sorszámnév', 'denominativum'))
_FEJ_HELY_RX = re.compile(r'^\d+:\d+[,;]?$')
_FEJ_NEM_JELENTES_RX = re.compile(
    r'(?i)^(?:tulajdonnév|helynév|személynév|népnév|csak|olv|l|vö|így|stb|ua|denominativum|collectivum|többes|egyes|'
    r'status|suffixummal|consecutivummal|perfectum|imperfectum|participium|infinitivus|imperativus|absolutus|'
    r'constructus|nagyon bizonytalan|bizonytalan|kétes|kétséges|összesen)\b')


def _szofaj_fej_vege(s):
    """A „[lemma] szófaj (nem, törzs, ^igehely)” fej utáni első szó helye az `s`-ben, vagy None (a fejben lemma és
    legalább egy szófaj kell, és utána szöveg)."""
    tok = [(m.group(), m.start()) for m in re.finditer(r'\S+', s)]
    i = 1 if tok and tok[0][0] == "'" else 0                 # a szöveg eleji magányos „'” (a forrás jele)
    i += 1 if i < len(tok) and _FEJ_ROMAI_RX.match(tok[i][0]) else 0
    lemma, zarojel = i, False
    while i < len(tok) and (_FEJ_LEMMA_RX.match(tok[i][0]) or (zarojel and tok[i][0] == 'vagy')):
        zarojel = (zarojel or tok[i][0].startswith('[')) and ']' not in tok[i][0]   # „[לוּעַ, vagy לָעַע]”
        i += 1
    if i == lemma:
        return None
    szofaj = False
    while i < len(tok):
        alap, _jel, hiv = tok[i][0].partition('^')
        alap = alap.strip(',:;').strip('[]')
        if not (alap in _FEJ_JEGY or _FEJ_TORZS_RX.match(alap)):
            break
        szofaj = szofaj or alap in _FEJ_SZOFAJ
        i += 1
        if hiv and i < len(tok) and _FEJ_HELY_RX.match(tok[i][0]):
            i += 1
    return tok[i][1] if szofaj and i < len(tok) else None


def szofaj_fej_glossza(s):
    """A szófaj-előtagos fej utáni jelentés (`olvasoi_glossza` szabályával), vagy None: ha nincs ilyen fej, ha a fej után
    nem jelentés (tulajdonnév, nyelvtani megjegyzés, „csak”, „bizonytalan”), vagy nem marad legalább 3 betűs szó."""
    v = _szofaj_fej_vege(s or '')
    if v is None or not re.match(r'[a-záéíóöőúüű(]', s[v:]):
        return None
    g = olvasoi_glossza('', '', s[v:])
    g = re.sub(r',\s*csak$', '', g) if g else g       # a szakasz végi „, csak” a következő szakasz bevezetője
    if not g or _FEJ_NEM_JELENTES_RX.match(g) or not re.search(r'[a-záéíóöőúüű]{3}', g):
        return None
    return g


def bdb_olvasoi_glossza(jel, cimke, szoveg):
    """A BDB-szakasz olvasói meghatározása: az `olvasoi_glossza` eredménye, címke nélkül két további szabállyal (a
    szakasz első példájának leírása nem a jelentés):
    (b) birtokos példalista („folyóé 1Móz 2:11, állatoké 2:19, városé 26:33”: legalább 2 különböző „X-é <igehely>” tétel,
        az első maga a glossza) → None;
    (a) a záró vonatkozó mellékmondat elmarad, ha a vágást a forrásban közvetlenül utána álló igehely okozta, és a
        maradékban nincs előremutató névmás („(mély) tenger, amely elborítja Tírust Ez 26:19” → „(mély) tenger”);
        üres vagy `-ról/-ről` végű maradéknál None (a `mellekmondat_le` szabálya). Jóváhagyott címkénél, csonkolt (`…`)
        glosszánál és más vágásnál (zárójel, kettőspont, rövidítés) változatlan."""
    g = olvasoi_glossza(jel, cimke, szoveg)
    if not g and not cimke:
        # A magyar BDB-ben a szám megnevezése és a kettőspont után a
        # meghatározás következhet: „egyes szám: úr, gazda”.
        s = vegyes_cim_nelkul(jel, jelolo_levag(szoveg or '', jel)).strip()
        m = _SZAM_GLOSSZA_ELOTAG.match(s)
        if m:
            g = olvasoi_glossza('', '', s[m.end():])
            if g:
                g = _ZARO_ALAKTANI_ADAT.sub('', g).strip(' ,') or None
        if not g:
            m = _ALAK_ES_JELENTES.match(s)
            if m:
                jelolt = m.group('gl').strip(' ,')
                if not _ALAKTANI_MEGJEGYZES.fullmatch(jelolt):
                    g = jelolt
        if not g:
            g = szofaj_fej_glossza(s)   # DT-F241tmg
    if cimke or not g:
        return g
    s, vag = _glossza_nyers(jel, szoveg)
    if vag is None:
        return g
    if re.fullmatch(r'[^\W\d_]{2,}é', s[:vag].strip(' ,;—–-')) and \
            len({m.group(1).lower() for m in _BIRTOKOS_TETEL_RX.finditer(s[:_BIRTOKOS_ABLAK])}) >= 2:
        return None
    if g.endswith('…') or not _IGEHELY_KEZDET_RX.match(s, vag):
        return g
    m = _PELDA_MELLEKMONDAT_RX.search(g)
    # a legalább 3 szavas mellékmondat példaleírás („aki Ezsdrással felment”); az 1–2 szavas kötőszó-, névmás- vagy
    # értelmező szerepű marad („mihelyt, amikor”, „onnan, ahol”, „kiemeli, ami következik”)
    if not m or len(re.findall(r'[^\W\d_]+', g[m.start():])) < _MELLEKMONDAT_MIN_SZO or _ELOREMUTATO_RX.search(g[:m.start()]):
        return g
    return mellekmondat_le(g)


# DT-F241tmj, C csoport: az alakcímkével nyíló BDB-szakasz („perfectum יִשְׁבֹּר Jer 19:11, stb.; … — megfog”), amelyben a
# jelentés az alaklista végén vagy egy igehely után áll. Szűk, bizonyítékos szabály: a szakasz eleje CSAK alaklista-elemekből
# áll (nyelvtani szó, héber alak, igehely, zárójeles megjegyzés, „stb.”, „összesen N-szer”, „és máshol”, „—”, „;”), és az
# első más szó kisbetűs magyar szó, amely közvetlenül igehely, héber alak, „—” vagy „;” után áll. Bármi más (ismeretlen
# sigla, „így”, „vö.”, „olv.”, „azaz”, nagybetűs szó, számjegyes vagy 70 karakternél hosszabb meghatározás) → None.
_ALAKLISTA_SZO = frozenset((
    'perfectum', 'imperfectum', 'participium', 'infinitivus', 'imperativus', 'jussivus', 'cohortativus', 'absolutus',
    'constructus', 'status', 'suffixummal', 'consecutivummal', 'passzív', 'hímnemű', 'nőnemű', 'egyes', 'többes', 'szám',
    'hímnem', 'nőnem', 'főnév', 'főnévként', 'melléknév', 'melléknévként', 'melléknévként,', 'igenév'))
_ALAKLISTA_NEM_GLOSSZA = frozenset((
    'így', 'vö', 'l', 'ld', 'olv', 'csak', 'azaz', 'de', 'és', 'vagy', 'ua', 'stb', 'amelyet', 'alany', 'tárgyesettel',
    'egy', 'is', 'mint', 'mind', 'mindkettő', 'összesen', 'talán', 'kétséges', 'valószínűleg', 'rendszerint', 'szintén',
    'hasonlóan', 'ugyanígy', 'pl', 'van', 'főnévvel', 'igen', 'gyakran', 'alanya', 'kölcsönös', 'hiányzik', 'törli', 'helyett', 'szerint'))
# az alaklista utáni nyelvtani vagy szintaktikai megjegyzés kezdete: a glossza itt véget ér („gyötrelmet okoz, tárgyesettel”)
_ALAKLISTA_META = frozenset(('így', 'participium', 'perfectum', 'imperfectum', 'infinitivus', 'imperativus', 'amelyet', 'csak', 'tárgyesettel', 'abszolút', 'mindig', 'utána', 'alanya', 'alany', 'pl', 'azaz',
                             'ahol', 'ahonnan', 'valószínűleg', 'olv', 'vö', 'l'))
_ALAKLISTA_LEIRO = re.compile(r'(?i)\b(?:aktív|passzív|szenvedő|alakban|alakja|továbbá|előtt|intranzitív|gyakrabban|'
                              r'előfordul|helyhatározóval|egyszótagú|denominativum|qal|niph`?al|pi`?el|pu`?al|hiph`?il|'
                              r'hoph`?al|hithpa`?el)\b')
# ragozott (személyes, múlt idejű vagy birtokos) alak: idézett mondat fordítása („ágyamat úsztatom”, „beiktattam királyomat”),
# nem a címszó jelentése
_ALAKLISTA_RAGOZOTT = re.compile(r'(?i)\b\w*(?:amat|emet|omat|ömet|ottak|ettek|ottam|ettem|attam|ttam|ttem|ják|jük|tom|töm)\b|'
                                 r'\b\w{4,}ja\b')
_ALAKLISTA_TAJEKOZTATO = frozenset(('tárggyal', 'követi', 'talán', 'mindig', 'ugyancsak', 'átvitt', 'főnévi', 'igenév', 'igenévvel', 'számú', 'alannyal', 'személytelen', 'hexateuchban', 'felkiáltás', 'suffixummal', 'suffixum', 'tárgyeset', 'célhatározói', 'helyett', 'stb', 'személyi'))
_ALAKLISTA_MONDAT = frozenset((
    'hogy', 'ha', 'nem', 'én', 'te', 'ő', 'mi', 'ti', 'ők', 'engem', 'téged', 'őt', 'őket', 'minket', 'magam', 'magad',
    'magát', 'rám', 'rád', 'ellenem', 'ellened', 'felettünk', 'néped', 'anyám', 'lelkem', 'szívem', 'hogyan', 'miután',
    'mégpedig', 'mindegyik', 'ne', 'vagyok', 'van', 'volt', 'voltál', 'leszel', 'legyen', 'legyél', 'amikor',
    'azon', 'ez', 'ezt', 'azt', 'akik', 'aki', 'amely', 'ahol'))
_HEBER_TOK = re.compile('[֐-׿יִ-ﭏ]')
_KONYV_TOK = re.compile(r'^[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6}\.?$')
_VERS_TOK = re.compile(r'^\d+(?::\d+)?(?:[-–]\d+(?::\d+)?)?[a-c]?[,;.]?$')
_FEJEZET_TOK = re.compile(r'^\d+:\d+')
_SORSZAM_TOK = re.compile(r'^(?:\d+|1s|2s|3s)\.$')
_MAGYAR_KISBETUS = re.compile(r'^[a-záéíóöőúüű]+')


def _zarojelek_atugrasa(tok, i):
    """A `tok[i]` „(”-vel nyíló zárójeles megjegyzés vége utáni token indexe, vagy None (nem záródik 12 tokenen belül)."""
    mely = 0
    for j in range(i, min(len(tok), i + 12)):
        mely += tok[j].count('(') - tok[j].count(')')
        if mely <= 0:
            return j + 1
    return None


# H csoport: „(a) a folytatódást … kifejezve, …: még, mindig, 1Móz …”, „(1) szenvedő értelemben: felemeltetni, elvitetni, …”:
# a számozott pont zárójeles jelével nyíló, héber nélküli leíró rész („… értelemben”) kettősponttal zárul, és a kettőspont
# után áll a jelentés (az első tagmondata az első zárójel, igehely, héber szó vagy pontosvessző előtt).
_LEIRO_KETTOSPONT = re.compile(
    r'^\((?:[a-zα-ω]|\d+)\)\s+(?P<leiro>[^:;()\d]{3,90}?[a-záéíóöőúüű]):\s+(?P<gl>[a-záéíóöőúüű][^;:()\d]{2,70}?)'
    r'(?=,?\s*(?:(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+|[;(\[.]|[֐-׿]|$)|,\s+(?:utána|\w+\s+\())')


def _jelentes_leiro_kettospont_utan(s):
    m = _LEIRO_KETTOSPONT.match(s)
    if not m or _HEBER_TOK.search(m.group('leiro')) or len(m.group('leiro').split()) > 12:
        return None
    g = m.group('gl').strip(' ,')
    g = re.sub(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de))+$', '', g).strip(' ,')
    if not g or g.split()[0].lower() in _ALAKLISTA_NEM_GLOSSZA or _ALAKLISTA_LEIRO.search(g) or len(g) > 70:
        return None
    return g


def alaklista_utani_glossza(jel, hu):
    """Az alakcímkével nyíló BDB-szakasz meghatározása az alaklista végén vagy egy igehely után (lásd fent), vagy None."""
    s = vegyes_cim_nelkul(jel, jelolo_levag(hu or '', jel)).strip()
    g = _jelentes_leiro_kettospont_utan(s)
    if g:
        return g
    tok = s.split()
    if not tok or tok[0].lower().strip(',:') not in _ALAKLISTA_SZO and not _SORSZAM_TOK.match(tok[0]):
        return None
    elozo = 'alak'        # a legutóbb elfogyasztott elem fajtája: alak | heber | hely | kotojel | pontosvesszo
    i = 0
    while i < len(tok):
        t = tok[i]
        t0 = t.strip(',;:')
        if t0.lower() in _ALAKLISTA_SZO or _SORSZAM_TOK.match(t):
            elozo = 'cimke_kettospont' if t.endswith(':') else 'alak'
        elif _HEBER_TOK.search(t) or t0 in ('+', '־', '׳'):
            elozo = 'heber'
        elif _FEJEZET_TOK.match(t) or (_KONYV_TOK.match(t) and i + 1 < len(tok) and _FEJEZET_TOK.match(tok[i + 1])) or \
                (_VERS_TOK.match(t) and elozo == 'hely') or (_KONYV_TOK.match(t) and elozo in ('hely', 'heber')
                                                              and i + 1 < len(tok) and _VERS_TOK.match(tok[i + 1])):
            elozo = 'hely'
        elif t0 in ('—', '–') or t == '—;':
            elozo = 'kotojel'
        elif t0 in ('stb', 'stb.') or t.startswith('stb.'):
            elozo = 'hely'
        elif t0 == 'összesen' and i + 1 < len(tok) and re.match(r'^\d+-(?:szer|szor|ször)', tok[i + 1]):
            i += 1
            elozo = 'hely'
        elif t0 == 'és' and i + 1 < len(tok) and tok[i + 1].strip(',;') == 'máshol':
            i += 1
            elozo = 'hely'
        elif t.startswith('('):
            j = _zarojelek_atugrasa(tok, i)
            if j is None:
                return None
            i = j
            continue
        elif t.endswith(';') and not _MAGYAR_KISBETUS.match(t):
            elozo = 'pontosvesszo'
        else:
            break
        if t.endswith(';') and elozo in ('alak', 'heber', 'hely'):
            elozo = 'pontosvesszo' if elozo != 'hely' else 'hely'
        i += 1
    if i >= len(tok) or elozo not in ('hely', 'heber', 'kotojel', 'pontosvesszo', 'cimke_kettospont') or \
            not _MAGYAR_KISBETUS.match(tok[i]):
        return None
    ki = []
    for n, t in enumerate(tok[i:], i):
        if t == '.':
            break
        if '(' in t:
            # a zárójel előtti rész csak akkor glossza, ha a zárójel után nem folytatódik a mondat („földet (tárgyeset)
            # magáénak vesz”: a vágás utáni „földet” téves volna)
            j = _zarojelek_atugrasa(tok, n)
            if j is not None and j < len(tok) and _MAGYAR_KISBETUS.match(tok[j]) and tok[j - 1][-1] not in ',;.':
                return None
            if t.startswith('('):
                break
            ki.append(t.split('(')[0].rstrip(',') or t)
            break
        if elozo == 'cimke_kettospont' and t.endswith(':') and not ki and not _HEBER_TOK.search(t):
            ki.append(t.rstrip(':'))      # „perfectum: megerősíttetni: …”: a címke kettőspontja után a glossza maga is kettősponttal zárul
            break
        if t in ('=', '+') and ki:
            return None       # „majdnem = a kánaániták földje”: a glossza az egyenlőségjel után folytatódik
        if _HEBER_TOK.search(t) or _FEJEZET_TOK.match(t) or t in ('—', '–', '+', '=') or ':' in t:
            if ':' in t and not _HEBER_TOK.search(t) and '(' not in t and not _FEJEZET_TOK.match(t):
                return None          # „kölcsönös értelemben: …”: a kettőspont a magyarázat bevezetője, nem glossza
            break
        if ki and (_KONYV_TOK.match(t) or t.rstrip(',;.').lower() in _ALAKLISTA_META):
            break
        ki.append(t.rstrip(';.') if t[-1] in ';.' else t)
        if t[-1] in ';.':
            break
    if ki and ki[-1] == '':
        ki.pop()
    while ki and ki[-1].rstrip(',').lower() in ('a', 'az', 'egy', 'és', 'vagy', 'is', 'mint'):
        ki.pop()
    g = ' '.join(ki).strip(' ,;')
    if not g or g.split()[0].lower() in _ALAKLISTA_NEM_GLOSSZA or re.search(r'[\d^\]\[=+]', g) or len(g) > 70 or \
            re.search(r'\b(?:Kt|Qr|stb)\b', g):
        return None
    if _ALAKTANI_KEZDET.match(g) or _ALAKLISTA_LEIRO.search(g) or g.split()[0].lower() in _ALAKLISTA_SZO:
        return None
    # a „tárgyesetével” jellegű szintaktikai záró taggal a glossza csak a tag előtti része (a „személy tárgyesetével” egyedül nem jelentés)
    reszek = [r.strip() for r in g.split(',')]
    # a záró használati megjegyzés („, országról”, „, dologra vonatkozó”, „, tárgyesettel”) nem része a jelentésnek
    while len(reszek) > 1 and (re.search(r'tárgy|vonatkozó', reszek[-1]) or re.fullmatch(r'[^\W\d_]+(?:ról|ről)', reszek[-1])):
        reszek.pop()
    if re.search(r'tárgy', reszek[-1]):
        reszek.pop()
    g = ', '.join(reszek)
    if not g:
        return None
    # a szakaszt nem a címszó jelentése, hanem egy idézett mondat vagy tagmondat fordítása adja (személyes névmás, kötőszó,
    # tagadás, 6 szónál hosszabb, felkiáltás): ez az igehely-fordítás a kontextusfüggő ítéletű sorok jele, nem lexémaglossza
    szavak = re.findall(r'[^\W\d_]+', g.lower())
    if _ALAKLISTA_RAGOZOTT.search(g) or re.search(r'[()]', g) or _ALAKLISTA_TAJEKOZTATO.intersection(szavak):
        return None
    if len(szavak) <= 3 and any(w.endswith(('ról', 'ről')) for w in szavak) or szavak[0] == 'és':
        return None       # „a tengerről”, „az összes ujjról”: használati megjegyzés vagy idézett kifejezés, nem jelentés
    if len(szavak) > 5 or g[-1] in '!?' or not any(len(w) >= 4 for w in szavak) or _ALAKLISTA_MONDAT.intersection(szavak):
        return None
    return g
