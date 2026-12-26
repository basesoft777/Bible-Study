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


_GLOSSZA_VAG = re.compile(r'[(\[;:=^]|\s[—–]\s|(?:(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+|[\u0590-\ufb4f](?![\u0590-\ufb4f]*\s*\+)|\s(?:l\.|vö\.|ld\.|stb\.)(?:\s|$)|\s(?:J|E|P|D)\b')

_ELSO_ZAROJEL = re.compile(r'\([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű ]{1,20}\)\s*(?=[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2})')


# F csoport (DT-F241tmj): „a. בַּמָּה_9, בַּמֶּה_19 miben ?”, „a. ׳ע בְ: a vétek …”: a héber előtagban `_9` jelű változat,
# vessző vagy kettőspont is áll; csak akkor él, ha a szokásos előtag-levágás után nem marad meghatározás.
_HEBER_ELOTAG_BOVITETT = re.compile(r'^\s*(?:(?:[\u0590-\ufb4f()\u200e\u200f־]|_\d+|[,:|](?=\s))+\s*)+')


def _heber_elotag_bovitve(s):
    m = _HEBER_ELOTAG_BOVITETT.match(s)
    if m and re.search('[\u0590-\ufb4f]', m.group(0)) and re.match(r'[a-záéíóöőúüű]{2}', s[m.end():]):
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
    # a héber szónál történt vágás a mondat közepén (F241, K57 ANTROP-001, H5315 1.b/1.d): a kötőszóra végződő („gyakran
    # kívánják, hogy a נפשׁ …”) vagy a „mind …, mind …” páros kötőszóval nyíló („mind a belső נפשׁ, mind a külső …”) maradék
    # csonka mondat, nem meghatározás
    heber_vagas = vag is not None and re.match('[\u0590-\u05ff\ufb1d-\ufb4f]', s[vag:vag + 1] or '') is not None
    if vag is not None:
        s = s[:vag]
    if heber_vagas:
        tagok = s.rstrip().split(',')
        # a puszta „hogy” tag a főmondat alárendelője („gyakran kívánják, hogy a נפשׁ …”): a maradék mondat, nem meghatározás
        if re.fullmatch(r'\s*hogy(?:\s+(?:a|az|egy))?\s*', tagok[-1]) or re.match(r'\s*mind\s', s):
            return None
        # a záró vonatkozó névmás („…, amelyet <héber> követ”, „…, amely <héber>”) és a kötőszós tag („…, úgy hogy <héber>”) a
        # következő tagmondat kezdete: a tag elmarad, a leírás marad (a független ellenőr: H0834 4.b)
        if len(tagok) > 1 and re.fullmatch(r'\s*(?:(?:amely|aki|ami)\w*|\w+ hogy)(?:\s+(?:a|az|egy))?\s*', tagok[-1]):
            s = ','.join(tagok[:-1])
        elif re.fullmatch(r'\s*(?:amely|aki|ami)\w*\s*', s):
            return None
    s = re.sub(r'\s+', ' ', s).strip(' ,.;—–-')
    s = re.sub(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de|mind|mindkettő))+$', '', s).rstrip(' ,;—–-')
    s = re.sub(r',\s+(?:így|azaz)$', '', s)    # „akárki, akármi, így 3:6”: az „így” az igehelyet vezeti be (DT-F241tmj)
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
_PLUSZ_ELOTAG = re.compile(r'^\s*\+\s*[\u0590-\ufb4f][^:]{0,40}:\s*')
_HEBER_KETTOSPONT = re.compile(r'^\s*:\s*(?:\((?:[a-z]|\d+)\)\s*)?')
_HEBER_ELOTAG = re.compile(r'^\s*(?:[\u0590-\ufb4f()\u200e\u200f־]+\s*)+')


# a forrásszerzők rövidítéseit felsoroló zárójel („(Di Benn Steuern)”: csupa nagybetűvel kezdődő szó) a kifejezés közepén szintén
# elmarad: nem a meghatározás része, és a vágás különben a kifejezés elején történne
_SIGLA_ZAROJEL = (r'\s*\([A-ZÁÉÍÓÖŐÚÜŰ][^\s()]*(?:\s+[A-ZÁÉÍÓÖŐÚÜŰ][^\s()]*){0,5}\)(?=\s+[a-záéíóöőúüű])')


# az ötszavas vagy hosszabb, csupa kisbetűs magyar zárójeles megjegyzés (a rövid „(névelő nélkül)”, „(l. ott)”, a rövidítéses, számos,
# nagybetűs vagy héber szavas zárójel nem): önálló szerkesztői megjegyzés, nem a meghatározás része
_MAGYAR_MEGJEGYZES = re.compile(r'[a-záéíóöőúüű][a-záéíóöőúüű ,-]*')
_HEBER_BETU_RX = re.compile('[\u0590-\ufb4f]')


def _glossza_elotag_nelkul(s):
    for rx in (_FORRAS_ELOTAG, _PLUSZ_ELOTAG):
        m = rx.match(s)
        if m and re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', s[m.end():]):
            return s[m.end():]
    m = _HEBER_ELOTAG.match(s)
    vege = m.end() if m else 0
    # a héber előtag nem nyelheti el a nyitó „(”-t, ha a zárójel belseje magyar szöveg („׳יוֺ (és így az összes következő) egy zsidó …”):
    # a zárójeles megjegyzés egészében elmarad, a meghatározás utána kezdődik
    if m and m.group(0).count('(') > m.group(0).count(')'):
        nyito = m.group(0).rfind('(')
        zaro = s.find(')', m.end())
        if zaro >= 0 and _MAGYAR_MEGJEGYZES.fullmatch(s[m.end():zaro]) and len(s[m.end():zaro].split()) >= 5 and \
                _HEBER_BETU_RX.search(m.group(0)[:nyito]):
            vege = zaro + 1
    # A héber elöljáró a „+ személy/dolog” szerkezetben a jelentés része (pl. ל + személy,
    # אֶל + személy); ne dobjuk el úgy, mint a héber címszót a magyar glossza elől.
    if m and not s[vege:].lstrip().startswith('+') and re.search('[֐-׿יִ-ﭏ]', m.group(0)) and \
            re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', s[vege:]):
        # a héber kifejezés utáni magyar meghatározás; a benne álló zárójeles magyarázat elmarad („gonosz (ártalmas) tervet”)
        # az igehellyel nyíló folytatásban a zárójeles megjegyzés a meghatározás része („Jer 31:26 a kard (által ejtett) foglyai”)
        rest = s[vege:]
        # „כְּפִי: (a) valakinek a parancsa szerint”: a héber kifejezés kettőspontja és a számozó jel nem a meghatározás
        k = _HEBER_KETTOSPONT.match(rest)
        if k and re.match(r'[a-záéíóöőúüű]{2}', rest[k.end():]) and \
                not re.split(r'[;(,]', rest[k.end():])[0].strip().endswith(('ról', 'ről')):
            rest = rest[k.end():]
        if _IGEHELY_ELOTAG.match(rest):
            # a zárójeles megjegyzés a kifejezés közepén („repül (a támadásra) lovon”, „egy (söprő) zúgó forgószél”,
            # „kenőcstartóban (?), vagy …”) elmarad (rövid, vessző és „azaz” nélküli zárójel), a folytatás a meghatározás része; a vágás különben a kifejezés közepén
            # történne (a régi viselkedés, `pontcim` 3. kör)
            return _igehely_elotag_nelkul(re.sub(r'\s*\((?!azaz\b)[^(),]{1,14}\)(?=\s+[a-záéíóöőúüű])|\s*\(\?\)(?=,\s*[a-záéíóöőúüű])|' + _SIGLA_ZAROJEL, '', rest, count=1))
        return _igehely_elotag_nelkul(re.sub(r'\s*\([^()]*\)', '', rest, count=1))
    return s


# DT-F241tmj, D csoport: „c. עַלאַֿחֲרֵי Ez 41:15 mellett, valaminek a hátánál”: a héber kifejezés után közvetlenül az igehely
# áll, és csak utána a meghatározás; az igehely a héber előtag része (a vágás különben a szöveg elején üresre vág).
_IGEHELY_ELOTAG = re.compile(r'^\s*(?:(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+(?:[-–,;]\s*\d+(?::\d+)?)*[,;]?\s+'
                             r'(?=[a-záéíóöőúüű]{2}|(?:a|az)\s+[a-záéíóöőúüű]{3})')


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
    r = s[m.end():v.start()] if v else s[m.end():]
    # a névelővel nyíló „igehely + a …ról/…ről/…képében” használati leírás („a rohanó népekről”), nem jelentés: az igehely marad
    if re.match(r'(?:a|az)\s', r) and re.search(r'(?:ról|ről|képében)\.?\s*(?:[,;(]|$)', re.split(r'[;(]', r)[0].split(',')[0] + ','):
        return s
    return r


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


# F241-KI16-B0-2: a Thayer „properly:”, „hence”, „i. e.”, „figuratively” jelölőinek fordítása önmagában (a „:”/„;” előtti
# darab) nem meghatározás; a darab ilyenkor kimarad, a következő érvényes lép a helyére (G0264 „tulajdonképpen:”).
_THAYER_JELOLO_SZO = (r'tulajdonképpen|szó szerint|átvitt értelemben|képletesen|metonímiával|innen|azaz|általánosan|jelentése|'
                      r'tágabb értelemben|szűkebb értelemben|eredetileg|különösen')
THAYER_JELOLO_RX = re.compile(r'(?i)(?:%s)(?:[\s,]+(?:%s))*' % (_THAYER_JELOLO_SZO, _THAYER_JELOLO_SZO))


# F241-KI16-B0-3/B0-4: a Thayer-fej glosszájának darabja nyelvtani vagy forrásjelölő is lehet („határozószó”, „deponens közép
# alak”, „az Újszövetségben”, „Rec”, „latin voco”): ez nem jelentés. Ha a darab csak ilyen, kimarad (a következő érvényes
# lép a helyére, vagy marad a „csak alak” út); ha ilyen előtaggal („határozószó, tisztán, őszintén”, „közép alak …”) vagy
# jelölő-előtaggal („tulajdonképpen gyűjtés, …”) kezdődik, az előtag lekerül, a meghatározás marad.
_THAYER_NYELVTANI_ELOTAG = (
    r'(?:(?:deponens|depon\.?)[\s,]+)?közép\s+alak|deponens|depon\.'
    r'|(?:(?:helyre\s+és\s+időre\s+vonatkozó|helyre\s+vonatkozó|időre\s+vonatkozó|helyet\s+jelölő|helyet\s+jelentő|időbeli|'
    r'vonatkozó|kapcsoló\s+tagadó|tagadó(?:,\s*szétválasztó|\s+mellérendelő)?|vagy)\s+)?'
    r'(?:határozószó|kötőszó|elöljárószó|indulatszó|helyhatározószó|időhatározószó)'
    r'|személyes\s+névmás|ragozhatatlan(?:\s+tulajdonnév)?')
_THAYER_NYELVTANI_UTOTAG = r'(?:(?:deponens|depon\.?)[\s,]+)?közép\s+alak'
_THAYER_FORRASJELOLO_RX = re.compile(
    r'(?i)(?:innen\s+)?(?:az\s+újszövetségben|(?:a\s+|mint\s+a\s+)?klasszikus\s+(?:görögben|nyelvben|szerzőknél)|'
    r'a\s+görög\s+(?:irodalomban|iratokban)|(?:a\s+)?világi\s+szerzőknél(?:\s+(?:nem\s+található|ritka))?|'
    r'(?:a\s+)?bibliai\s+görögben(?:\s+különösen)?|a\s+bibliában(?:\s+csak\s+egyszer)?|latinet\s+inde|'
    r'gyakran\s+a\s+(?:septuagintában|jelenések\s+könyvében)|a\s+septuagintában\s+nem\s+található|'
    r'későbbi\s+(?:görög\s+)?szó|klasszikus\s+kor\s+utáni|rec|winers\s+rwb\b.*|'
    r'(?:tisztán|kizárólag|teljesen)\s+bibliai(?:\s+és\s+egyházi)?\s+szó|latin(?:ul)?\s+[\w ,.]{1,30}|'
    r'(?:birtokos|részes|tárgy)\s*esettel(?:\s+áll)?|ragozhatatlan|elöljárószókkal)')
# F241-KI16 #1317 (E4/E5): a kieső címke helyére lépő nem-jelentések rögzített negatív készlete (a darab tisztított
# glosszája, kisbetűsen); az ilyen darab kimarad, a következő érvényes darab jön.
_THAYER_NEM_JELENTES = frozenset((
    # E5
    'tagadó, szétválasztó kötőszó', 'helyre és időre vonatkozó határozószó', 'elöljárószókkal',
    'a bibliában csak egyszer', 'mint a klasszikus szerzőknél', 'gyakran a jelenések könyvében',
    'a septuagintában nem található', 'latinet inde',
    # E4
    'a név előfordul', 'rüetschi in', 'weizsäcker in', 'áll', 'amely jelöli', 'a görög bibliában csak lukácsnál',
    'a későbbi görögben', 'a septuagintában', 'a szent iratokban igen gyakori', 'plautus praehibeo azaz praebeo',
    'a lakosaira', 'az egyik a beszédre, a másik a gondolkodásra vonatkozik',
    # K2 (kapitányi döntés, 2026-12-21): a G2596 teljes darabja és a G5593 „átvitt értelemben, mint a latin …” darabja
    'mint a klasszikus görögben, birtokos esettel és tárgyesettel áll',
    'mint a latin frigidus, hideg, azaz lomha, tétlen…'))
# F241-KI16 #1317 (D7(c)/K1): a csonkuló „tulajdonképpen” darab után csak egyszavas (összefoglaló) darabra lépünk;
# a hosszabb folytatás nem a csonk helyére való (G2853, G3451), ilyenkor a csonk marad.
_THAYER_D7C_LEPES_SZO = 1

# F241-KI16 #1317 (D7(a)): a jelölővel nyitó darab (a jelölő után szóköz és szó jön) nem fejglossza; a vesszővel
# követett „különösen, főként, …” felsorolástag (E2) érvényes, a jelölő marad. A D7(a) szerinti egész-darab-kihagyás
# a változás-kapuval ütközik (G3061), ezért a jelölő csak a D7(c) tartalék-továbblépés őreként számít (K1 (A)).
_THAYER_D7A_SZO = r'átvitt értelemben|képletesen|metonímiával|innen'
_THAYER_D7A_RX = re.compile(r'(?i)(?:különösen\s+[^\W\d_]|(?:%s)\s*,\s*[^\W\d_]|(?:%s)\s+[^\W\d_])'
                            % (_THAYER_D7A_SZO, _THAYER_D7A_SZO))
_THAYER_NYELVTANI_ELOTAG_RX = re.compile(r'(?i)(?:%s)(?=[\s,]|$)[\s,]*' % _THAYER_NYELVTANI_ELOTAG)
_THAYER_TULAJDONKEPPEN_RX = re.compile(r'(?i)tulajdonképpen(?=[\s,]|$)')
_THAYER_GONDOLATJEL_RX = re.compile(r'\s[—–]\s')
# F241-KI16 #1317 (E1): a „latin <egy latin szó>” / „latinul <szó>” előtag a darab elején lekerül, a vessző utáni
# magyar rész marad; ha utána semmi nem marad, a darab kimarad.
_THAYER_LATIN_ELOTAG_RX = re.compile(r'(?i)^latin(?:ul)?\s+[A-Za-z]+(?![^\W\d_])\s*,\s*(?=[^\W\d_]+[\s,])')

# E2: a vesszővel követett „különösen” felsorolástag, a jelölő nem kerül le
_THAYER_CIMKE_ELO_RX = re.compile(r'(?i)(?!különösen\s*,)(?:%s|%s)(?=[\s,]|$)[\s,]*'
                                  % (_THAYER_NYELVTANI_ELOTAG, _THAYER_JELOLO_SZO))
_THAYER_CIMKE_UTO_RX = re.compile(r'(?i)[\s.,;]*(?:%s)$' % _THAYER_NYELVTANI_UTOTAG)
# a „:” előtti minősített címke-csonk („elsődleges jelentése”; a puszta „jelentése:” jelölő, a meghatározás utána jön): a darab csak a címkét adja, a meghatározás a kettőspont után áll
_THAYER_CIMKE_CSONK_RX = re.compile(r'(?i)^\S+\s+jelentése$')
# a vesszős tagként álló nyelvtani címke (a G-szám nélküli, általános szűrő a „…, elöljárószó, …” alakra)
_THAYER_NYELVTANI_TAG_RX = re.compile(r'(?i)(?:%s)' % _THAYER_NYELVTANI_ELOTAG)


# F241-KI23.4: a „…” és a '…' ugyanaz a jel a kiválasztásban. A meghatározást közlő idézet („a kórust saját költségén ellátni; …”)
# határ és tartalék, mint eddig; a mondatba ágyazott idézet (legfeljebb négyszavas, tagolatlan: „belső kamra”; vagy vonatkozó
# névmással nyíló: „amelyek felragyognak …”) úgy viselkedik, mint a '…' alakja: nem vágja el a meghatározást.
_BEAGYAZOTT_IDEZET_RX = re.compile(r'„((?:[^\s„”»«,;:!()]+(?: [^\s„”»«,;:!()]+){0,3},?)|amely[^„”»«;:!()]*)”')
_REJTETT_NYITO, _REJTETT_ZARO = '\x02', '\x03'


def _idezet_rejt(hu):
    """A beágyazott „…” pár jelei helyén semleges, egykarakteres jel áll (a vágás- és hosszszabály nem látja)."""
    return _BEAGYAZOTT_IDEZET_RX.sub(_REJTETT_NYITO + r'\1' + _REJTETT_ZARO, hu) if hu else hu


def _idezet_vissza(g):
    return g.replace(_REJTETT_NYITO, '„').replace(_REJTETT_ZARO, '”') if g else g


def _thayer_cimke_tisztit(g):
    """A fej-glossza darabjáról a nyelvtani és jelölő-előtag (és „közép alak” utótag) levétele; None, ha a maradék üres, jelölő
    vagy csak nyelvtani/forrásjelölő (nem meghatározás)."""
    s = (g or '').strip(' ,.;')
    while s:
        t = _THAYER_CIMKE_ELO_RX.sub('', s, count=1) if _THAYER_CIMKE_ELO_RX.match(s) else s
        t = _THAYER_CIMKE_UTO_RX.sub('', t).strip(' ,.;')
        if t == s:
            break
        s = t
    if not s or THAYER_JELOLO_RX.fullmatch(s) or _THAYER_FORRASJELOLO_RX.fullmatch(s):
        return None
    return s


_THAYER_JELOLO_ELEJE_RX = re.compile(r'(?i)(?:%s)\b' % _THAYER_JELOLO_SZO)


def _nyers(hu):
    """A Thayer-szöveg normalizálás előtti alakja (DT1159, DT-F241tmb): a lapgen normalizálója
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
    tartalek = None
    hu = _idezet_rejt(hu)
    szoveg = _zarojel_nelkul(hu)
    # a lezáratlan zárójel mindent levág a végéig: a „tulajdonképpen X (” alakú utolsó darab ilyenkor csonk (a
    # meghatározás a zárójelben kezdődik, X csak a nyitó szó)
    csonk_vege = (hu or '').count('(') > (hu or '').count(')')
    darabok = re.split(r'([:;])', szoveg)
    for i in range(0, len(darabok), 2):
        resz = darabok[i]
        elvalaszto = darabok[i + 1] if i + 1 < len(darabok) else ''
        r = resz.strip(' ,.—–-')
        if not r:
            continue
        # a „:” előtti címke-csonk („elsődleges jelentése:”) nem meghatározás, és a kettőspont utáni rész a címkéhez
        # tartozik: nem lép a helyére, a fej csak alakot közöl
        if elvalaszto == ':' and _THAYER_CIMKE_CSONK_RX.search(r):
            break
        # a nyelvtani előtag nélküli darab: a D7(b) jelölője és az E1 latin előtagja az előtag levétele után is nyitó
        # (G1894 „kötőszó , latin cumjam, mikor már, minthogy már”)
        e = r
        while _THAYER_NYELVTANI_ELOTAG_RX.match(e):
            t = _THAYER_NYELVTANI_ELOTAG_RX.sub('', e, count=1)
            if t == e:
                break
            e = t
        tulajdonkeppen = bool(_THAYER_TULAJDONKEPPEN_RX.match(e))
        if tulajdonkeppen and csonk_vege and i + 2 >= len(darabok):
            continue
        # D7(b): a „tulajdonképpen” darab gondolatjellel az etimológiai magyarázat: egészében kimarad
        if tulajdonkeppen and _THAYER_GONDOLATJEL_RX.search(r):
            continue
        # E1: a „latin <egy latin szó>” előtag lekerül, a vessző utáni magyar rész marad; ha nem marad, kimarad
        latin_elotag = bool(_THAYER_LATIN_ELOTAG_RX.match(e))
        if latin_elotag:
            r = _THAYER_LATIN_ELOTAG_RX.sub('', e, count=1).strip(' ,.;')
            if not r:
                continue
        if _THAYER_JELOLO_ELEJE_RX.match(r):
            # B0-4: a jelölővel nyitó darabnál („tulajdonképpen gyűjtés, összegyűjtés — mégpedig …”) a meghatározás a
            # gondolatjelig/mondatvégig tart; a folytatás magyarázat (a nyelvtani/forrás-szűrők ne ezen buktassák)
            r = re.split(r'\s[—–]\s|\.\s', r, maxsplit=1)[0].strip(' ,.—–-')
        # E3: a szűrők a vágás utáni meghatározáson futnak (a magyarázat nem buktatja a darabot)
        if (not r or _GOROG_BETU_RX.search(r) or re.search('[֐-׿]', r) or re.search(r'\d+:\d+|\d', r)
                or _THAYER_META.search(r) or _KLASSZIKUS.search(r)):
            continue
        og = olvasoi_glossza('', '', r)
        g = _thayer_cimke_tisztit(og)
        if not g:
            continue
        # E4/E5: a kieső címke helyére nem léphet nem-jelentés (rögzített negatív készlet, „amely …”, „…, uo”)
        l = re.sub(r'\s+', ' ', g.strip(' ,.;')).lower()
        if l in _THAYER_NEM_JELENTES or l.startswith('amely ') or l.endswith(', uo'):
            continue
        # a latin előtag után maradt, idegen szóval és nyelvtani címkével folytatódó darab („over, elöljárószó, amely …”)
        # a szó nyelvtani leírása, nem jelentés
        if latin_elotag and any(_THAYER_NYELVTANI_TAG_RX.fullmatch(t.strip(' .;')) for t in l.split(',')[1:]):
            continue
        # D7(c)/E6: a „tulajdonképpen” darab csonkolt („…” végű) glosszája nem lehet fejglossza; tartalékként megőrződik,
        # és csak érvényes, összefoglaló (legfeljebb egyszavas) következő darabra lépünk tovább (K1 (A))
        if tulajdonkeppen and og and og.endswith('…'):
            if tartalek is None:
                tartalek = g
            continue
        if tartalek is not None and (og.endswith('…') or _THAYER_D7A_RX.match(e)
                                     or len(g.split()) > _THAYER_D7C_LEPES_SZO):
            continue
        return _idezet_vissza(g)
    return _idezet_vissza(tartalek)


def thayer_glossza(jel, cimke, hu):
    """A normalizált Thayer-szövegnél a kiválasztás a nyers alakból történik (`_nyers`, `_normalizalt`); a jóváhagyott
    címke változatlan."""
    g = _thayer_glossza(jel, cimke, _nyers(hu))
    return g if cimke else _normalizalt(hu, g)


def _thayer_glossza(jel, cimke, hu):
    """A Thayer-szakasz olvasói meghatározása: a jóváhagyott címke, ennek híján a magyar szöveg első tagmondata (mint a
    BDB-nél), a görög szó előtt elvágva."""
    g = _idezet_vissza(olvasoi_glossza(jel, cimke, _idezet_rejt(hu)))
    if g and not cimke:
        m = _GOROG_BETU_RX.search(g)
        if m:
            g = g[:m.start()].strip(' ,;:—–-') or None
            g = re.sub(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de))+$', '', g) if g else None
    if not g and not cimke:
        g = _idezett_jelentes(hu)   # F270.B-2 (HF31): a szakasz a görög kifejezéssel nyílik, a jelentés az idézőjelben áll
    return g if g and re.search(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2}', g) else None


_IDEZET_RX = re.compile('„([^„”]{3,400})”')
# a tartalék csak meghatározást közlő idézet: a rövid kifejezés („az öröm fia”) és a szakasz belsejében álló, nagybetűvel kezdődő
# teljes mondat nem az (a meglévő 12 hely legrövidebbje 12 szó, a kizárt kifejezések leghosszabbja 10)
_IDEZET_MIN_SZO = 12
_MAGYAR_SZO_RX = re.compile(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2,}')


def _idezett_jelentes(hu):
    """A görög kifejezéssel nyíló Thayer-szakasz tartaléka: az első „…” idézet, amelyben nincs görög vagy héber betű és
    legalább tizenkét szó áll, és nem a szakasz belsejében idézett teljes mondat; a meglévő vágás- és hosszszabály
    (`olvasoi_glossza`) szerint. None, ha nincs ilyen (a tisztán alakot közlő szakasz marad „csak alak”)."""
    for m in _IDEZET_RX.finditer(hu or ''):
        t = m.group(1)
        if _GOROG_BETU_RX.search(t) or re.search('[\u0590-\ufb4f]', t) or len(_MAGYAR_SZO_RX.findall(t)) < 2:
            continue
        if len(t.split()) < _IDEZET_MIN_SZO or (t[0].isupper() and re.search(r'[^\W\d_]{2}', hu[:m.start()])):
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
_FEJ_JEGY = _FEJ_SZOFAJ | frozenset(('hímnemű', 'nőnemű', 'és', 'sorszámnév', 'denominativum', 'Kt', 'Qr'))   # a Kt/Qr a Ketív/Qeré jelzése: a fej jegye, nem a jelentés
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


def _bdb_olvasoi_glossza_alap(jel, cimke, szoveg):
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


# F241-D20, vonzat-jegyzet a glossza helyén (13 BDB-egység): a `_GLOSSZA_VAG` a „+” előtti héber betűnél nem vág, ezért
# a „siet, igyekszik, ל + főnévi igenév követi” vagy a „יָה+? Júda” egyben maradt. Szerkezeti, Strong-független szabály.
_HEBER_BETU = re.compile(r'[\u0590-\u05ff\ufb1d-\ufb4f]')
_HEBER_PLUSZ_FEJLEC = re.compile(r'(?:[^\W\d_]+ )*[\u0590-\u05ff\ufb1d-\ufb4f\u200e\u200f]+ \+ (?:személy|dolog|hely)')
_LOGO_PLUSZ = re.compile(r'(?:[^\W\d_]+ )+[\u0590-\u05ff\ufb1d-\ufb4f]+ \+')
# előtag nélküli alpont-fejléc „<héber> + <1–2 magyar szó>” („׳שׁ + más szám”, a testvér „más szám nélkül” párja; a független ellenőr)
_HEBER_PLUSZ_ROVID = re.compile(r'[\u0590-\u05ff\ufb1d-\ufb4f\u200e\u200f׳]+ \+ [^\W\d_]+(?: [^\W\d_]+)?')
# héber névtöredék + „+?” + a név viselőjének azonosítója („יָהוּ+? Zebulon”): a magyar rész a glossza (a testvérszakaszok mintája)
_HEBER_NEVTOREDEK = re.compile(r'^[\u0590-\u05ff\ufb1d-\ufb4f\u200e\u200f׳]+\+\?\s*(?P<nev>[^\W\d_][^\u0590-\u05ff\ufb1d-\ufb4f]*)$')


def vonzat_jegyzet_le(g):
    """A glosszából az első vesszős, héber betűt tartalmazó tag és minden utána álló elmarad (a jelentés-tag marad; a héber
    nélküli „+” nem vág); ha előtte nincs meghatározás, None. A „<héber>+? Név” tagból a név marad. Kivétel: a teljes glossza `[magyar szavak] <héber elöljáró> + <személy|dolog|
    hely>` szerkezet-fejléc (változatlan); a lógó záró „ +” (magyar leírás + héber elöljáró után) csak levágódik."""
    if not g or not _HEBER_BETU.search(g):
        return g
    if _HEBER_PLUSZ_FEJLEC.fullmatch(g) or _HEBER_PLUSZ_ROVID.fullmatch(g):
        return g
    if _LOGO_PLUSZ.fullmatch(g):
        return g[:-2].rstrip()
    tagok = [t.strip() for t in g.split(',')]
    for i, t in enumerate(tagok):
        if _HEBER_BETU.search(t):   # a héber nélküli „+” (`tárgyesettel +`, `..., +`) a régi úton marad
            m = _HEBER_NEVTOREDEK.match(t)
            if m and m.group('nev').strip():
                return ', '.join(tagok[:i] + [m.group('nev').strip()])
            return ', '.join(tagok[:i]) or None
    return g


def bdb_olvasoi_glossza(jel, cimke, szoveg):
    """A BDB-szakasz olvasói meghatározása (az `_bdb_olvasoi_glossza_alap` eredménye) a `vonzat_jegyzet_le` szabályával;
    jóváhagyott címkénél változatlan."""
    g = _bdb_olvasoi_glossza_alap(jel, cimke, szoveg)
    return g if cimke else vonzat_jegyzet_le(g)


# F241-D20, `pontcim` ok, „fordított” osztály: a glossza nem a címszó jelentése, hanem nem-jelentés szó („talán”, „olv”,
# „összesen 142-szer”, „és máshol”), nyelvtani megjegyzés („határozószóként”, „kérdő partikulával”) vagy egy igehely
# fordítása (múlt idő, személyes névmás vagy birtokos alak, kijelentő, felszólító, hogy-os vagy és-sel nyíló tagmondat). Az
# olvasói lapon az ilyen glossza hamis tartalom; az üres jobb. Szerkezeti és szólistás szabályok, Strong-számtól függetlenül.
_VF_ELSO_SZO = frozenset(('talán', 'valószínűleg', 'olv', 'összesen', 'és', 'hogy', 'teljesen', 'többnyire', 'személyekkel'))
_VF_MONDATSZO = frozenset(('voltak', 'megvan', 'általam'))
_VF_MG = 'bcdfghjklmnpqrstvwxzsz'
_VF_IGEALAK = re.compile(
    r'(?:^|(?<=[\s,]))\w{4,}(?:fte|rte|lte|kte|rta|lta|kta|gta|rtem|ltem|ktem|gtem)(?=[\s,;.!?]|$)|'
    r'(?:^|(?<=[\s,]))\w{2,}zte(?=[\s,;.!?]|$)|'
    r'(?:^|(?<=[\s,]))\w{4,}(?:jetek|jatok|játok|jétek|zunk|zünk|szunk|junk|jünk|hatsz|hetsz)(?=[\s,;.!?]|$)|'
    r'^\w{5,}(?:ott|ett|ött) (?:a|az) ')
_VF_IGEI_ELOTAG = ('szét', 'meg', 'el', 'be', 'ki', 'fel', 'le', 'át', 'vissza', 'össze')


def _vf_szavak(g):
    return re.findall(r'[^\W\d_]+', (g or '').lower())


def _vf_szoveg(g):
    return ' '.join(_vf_szavak(g))


def _vf_3szavas_ige(g):
    sz = _vf_szavak(g)
    return len(sz) == 3 and sz[0] in ('a', 'az') and sz[2].startswith(_VF_IGEI_ELOTAG) and sz[2].endswith(('ed', 'ad', 'od', 'öd', 'ik', 'ul', 'ül'))


_VF_KOTOSZO_GLOSSZA = frozenset(('hogy ha', 'és nem', 'és pedig', 'és hogy', 'és ha', 'hogy nem', 'és most'))
_VF_BIZONYTALAN = frozenset(('talán', 'valószínűleg', 'többnyire', 'teljesen'))
_VF_BIZONYTALAN_META = frozenset(('olv', 'határozószó', 'denominativum', 'felcserélve', 'csonka', 'korábbi', 'ugyanaz', 'utána', 'átvitt',
                                  'gyűjtőnévi', 'többes', 'egyes', 'kétséges', 'azaz', 'ami', 'értelemben', 'főnév', 'ige', 'melléknév',
                                  'tulajdonnév', 'helynév', 'néha', 'gyakran', 'főleg', 'mint', 'amely', 'amelyet', 'ez', 'ezt', 'az', 'azt',
                                  'jelentése', 'tárgyesettel', 'igével', 'szóval', 'participium', 'infinitivus', 'abszolút'))
_VF_FOLNEV = re.compile(r'\b(?:napkelte|napnyugta|napkeltekor)\b')
_VF_SZEMELYRAG = re.compile(r'(?:tam|tem|tál|tél|tunk|tünk|tatok|tetek|ték|ták|ottam|ettem|unk|ünk)$')


_VF_BIZ_NYELVTANI_ELSO = frozenset((
    'olv', 'határozószó', 'denominativum', 'felcserélve', 'csonka', 'korábbi', 'ugyanaz', 'utána', 'kétséges', 'melléknév', 'főnév',
    'ige', 'tulajdonnév', 'helynév', 'participium', 'infinitivus', 'abszolút', 'többes', 'egyes', 'jelentése', 'ez', 'ezt', 'azt',
    'néha', 'gyakran', 'főleg', 'tárgyesettel', 'igével', 'szóval'))
_VF_BIZ_HELY = re.compile(r'^(?:talán|valószínűleg) [A-ZÁÉÍÓÖŐÚÜŰ][^\W\d_]+(?:tól|től) '
                          r'(?:dél|észak)(?:kelet|nyugat)?re\b|^(?:talán|valószínűleg) [A-ZÁÉÍÓÖŐÚÜŰ][^\W\d_]+(?:tól|től) (?:kelet|nyugat)re\b')


def _vf_bizonytalan_meghatarozas(g):
    """Igaz, ha a „talán” / „valószínűleg” előtag után legalább kétszavas (a névelőn kívül), tartalmas meghatározás áll: a szótár a
    bizonytalanságot a meghatározás elé írja („talán átvitt értelemben gyűjtőnévi, kevert népességről”, „talán ami hordoztatik, hozatik,
    azaz adó”, „talán a kőbányák mint tulajdonnév, helynév”, „valószínűleg Jabboktól délre”). Nem ilyen a puszta előtag, az előtag
    + egyetlen szó, az előtag + nyelvtani/meta szó („talán határozószó”, „valószínűleg csonka tulajdonnév”) és a számjegyes, jeles,
    kérdőjeles, nagybetűs (a „X-tól délre” helynév-azonosítón kívül) alak."""
    g = (g or '').strip()
    szavak = _vf_szavak(g)
    if len(szavak) < 3 or szavak[0] not in ('talán', 'valószínűleg') or len(szavak) > 8:
        return False
    if re.search(r'[\d()<>=+?!…]|\.\s*$|,\s*$', g):
        return False
    hely = _VF_BIZ_HELY.match(g) is not None
    if not hely and any(ch.isupper() for ch in g[1:] if ch.isalpha()):
        return False
    tartalmas = [w for w in szavak[1:] if w not in ('a', 'az', 'egy', 'is', 'még', 'csak')]
    if tartalmas and tartalmas[0] == 'átvitt' and tartalmas[1:2] == ['értelemben']:
        tartalmas = tartalmas[2:]
    elif tartalmas and tartalmas[0] in _VF_BIZ_NYELVTANI_ELSO and not re.search(r',\s+azaz\s+[^\W\d_]+$', g):
        return False
    if len(tartalmas) < 2 or any(w in ('olv', 'vö', 'stb') for w in tartalmas):
        return False
    # szerkezeti jegy kell (a független ellenőr 3. köre: a puszta „talán/valószínűleg + mondat” — „valószínűleg a nép elhagyta őt” —
    # igehely-fordítás lehet): helynév-azonosítás, „…, azaz X” meghatározás, záró „-ról/-ről” használati főnév, „mint tulajdonnév/helynév”
    return (hely or re.search(r',\s+azaz\s+[^\W\d_]+$', g) is not None or re.search(r'(?:ról|ről)$', szavak[-1]) is not None
            or re.search(r'\bmint (?:tulajdonnév|helynév)\b', g) is not None)


def _vf_elso_szo_kivetel(g):
    """Igaz, ha az `elso_szo` szabály találata mégis valódi glossza: kötőszó-glossza („hogy ha”, „és nem”, „És, amely …”,
    „hogy, következményt kifejezve …”) vagy bizonytalanságot jelző első szó + 1–3 kisbetűs magyar szó („talán szövet,
    szőnyeg”, „többnyire dicsér”, „teljesen kiderít, kutat”), amelyben nincs nyelvtani/meta szó, -ról/-ről, -ként, igei személyrag."""
    g = (g or '').strip()
    szavak = _vf_szavak(g)
    if ' '.join(szavak) in _VF_KOTOSZO_GLOSSZA:
        return True
    if re.match(r'^(?:hogy|és),\s+(?:következményt|amely)\b', g.lower()):
        return True
    if re.match(r'^talán általánosabban is,\s+[a-záéíóöőúüű]+[ ,]+[a-záéíóöőúüű, ]+$', g):
        return True       # „talán általánosabban is, ajándék, adomány elöljárótól”: a „talán …” a használati kör jelzése, a glossza utána áll
    if _vf_bizonytalan_meghatarozas(g):
        return True
    if len(szavak) < 2 or len(szavak) > 6 or szavak[0] not in _VF_BIZONYTALAN or (szavak[0] == 'talán' and len(szavak) < 3):
        return False
    rest = szavak[1:]
    if re.search(r'[\d()<>=+?!…]|\.\s*$', g) or any(ch.isupper() for ch in g[1:] if ch.isalpha()):
        return False
    if rest[0] in ('a', 'az') and szavak[0] != 'talán':
        return False
    if set(rest) & _VF_BIZONYTALAN_META:
        return False
    return not any(w.endswith(('ról', 'ről', 'ként', 'ban', 'ben', 'nál', 'nél')) or _VF_SZEMELYRAG.search(w) for w in rest)


# (név, predikátum): a hamis olvasói tartalom jelei, minden BDB-glosszára. A szabályok egyenként mérhetők
# (`eszkozok/pontcim_mero.py`): a szűk szabály célja, hogy a nem-jelentés szó vagy az igehely-fordítás ne kerüljön a lapra,
# és a valódi jelentés ne essen ki vele.
_VF_SZABALYOK = (
    # az önmagában álló „hogy” a kötőszó (דִּי, כִּי) valódi glosszája (H1768/11, „hogy (quod)”), nem mellékmondat-kezdet
    # a vesszős felsorolás első tagjaként („talán, esetleg”: אוּלַי, H0194/4) a határozószó maga a jelentés; a kötőszó-glosszák
    # („hogy ha”, „és nem”, „és pedig”, „És, amely összekapcsol szavakat”, „hogy, következményt kifejezve, …”) és a bizonytalanságot
    # jelző előtag + rövid, kisbetűs tárgyi szó („talán szövet, szőnyeg”, „valószínűleg ablakrács”, „többnyire dicsér”, „teljesen
    # kiderít, kutat”) a szótár valódi glosszája (`_vf_elso_szo_kivetel`)
    ('elso_szo', lambda g: bool(_vf_szavak(g)) and _vf_szavak(g)[0] in _VF_ELSO_SZO and _vf_szavak(g) != ['hogy']
     and not re.match(r'^(?:talán|valószínűleg),\s', (g or '').lower()) and not _vf_elso_szo_kivetel(g)),
    ('ertelemben', lambda g: re.match(r'^átvitt értelemben a [^\W\d_]+(?:ról|ről)$', (g or '').lower()) is not None),
    ('mondatszo', lambda g: bool(_VF_MONDATSZO.intersection(_vf_szavak(g)))),
    # a főnévként használt „napkelte” nem igealak; a „főnév, a/amely … ige” alakú meghatározás (a főnév és a hozzá tartozó
    # jelzői tagmondat: „fazekasáru, a fazekas formálta”, „vésőeszköz, amellyel Áron megformálta”) a szótár glosszája
    ('igealak', lambda g: bool(_VF_IGEALAK.search(_VF_FOLNEV.sub('', (g or '').lower()))) and
     re.match(r'^[^\W\d_]+, (?:a|az|amel\w*) ', (g or '').lower()) is None),
    # a kifejezett névmással nyíló birtokos kifejezés („az én dicsőségem, költőien …”: H3519/10) a szakasz címkifejezése, nem
    # versfordítás
    ('birtokos', lambda g: bool(re.search(r'\b\w+(?:ságom|ségem|ságod|ségeted)\b|\b(?:kezed|szemed|lábad|szád|fülöd|fejed)(?:et|at|ot)?\b',
                                          (g or '').lower())) and not re.match(r'^az (?:én|te) ', (g or '').lower())),
    ('is_eszkoz', lambda g: re.match(r'^[^\W\d_]+(?:al|el) is [^\W\d_]+$', _vf_szoveg(g)) is not None),
    ('ige_targy', lambda g: re.match(r'^[^\W\d_]+[bcdfgjklmnprstvz]d (?:a|az) [^\W\d_]+t$', _vf_szoveg(g)) is not None),
    # legalább kétszavas hasonlat („elűzik, mint a hegyek pelyváját”); a „kimérik, mint árat” (H8254/9) a szótár glosszája
    ('ik_mint', lambda g: re.match(r'^[^\W\d_]+ik, mint\s+\S+\s+\S', (g or '').lower()) is not None),
    ('mult_eszkoz', lambda g: re.match(r'^[^\W\d_]+(?:elt|alt|olt|ölt) [^\W\d_]*(?:([bcdfgjklmnprstvz])\1al|([bcdfgjklmnprstvz])\2el|val|vel)$', _vf_szoveg(g)) is not None),
    ('a_noun_ige', lambda g: _vf_3szavas_ige(g)),
    # jövő idő „fog” segédigével („szorongani fognak egy keveset a teher miatt”): igehely-fordítás, a szótári glossza
    # főnévi igenév vagy jelen idő
    # mai helynév-azonosítás („mai Beit ±Ûr el-fôqa”): tulajdonnév, nem a címszó jelentése
    ('visszahato', lambda g: _vf_visszahato_mult(g)),
    ('alany_ige', lambda g: _vf_alany_ige(g)),
    # „a városnak 100 marad”: névelő + kisbetűs szó + szám + kisbetűs szó („a városnak 100 marad”) (igehely-fordítás)
    ('szam_mondat', lambda g: re.match(r'^(?:a|az) [a-záéíóöőúüű]+ \d+ [a-záéíóöőúüű]+$', g or '') is not None),
    ('mai_helynev', lambda g: re.match(r'^mai [A-ZÁÉÍÓÖŐÚÜŰ±]', g or '') is not None),
    # csak főnévi igenévvel együtt („szorongani fognak”); önmagában a „fog” a megfog, tart ige („fog vagy tart valamit”, „fog”)
    ('jovo_ido', lambda g: bool({'fog', 'fogok', 'fogsz', 'fogunk', 'fogtok', 'fognak'} & set(_vf_szavak(g)))
     and any(w.endswith('ni') and len(w) > 4 for w in _vf_szavak(g))),
    ('fogjak', lambda g: bool(re.search(r'\bfog(?:ják|ja|jam|jad|játok|juk|od|om)\b', (g or '').lower()))),
)
# Csak a tartalék-ágak (gondolatjel, morfológia, alaklista) kimenetére: nyelvtani megjegyzés, amely a régi ágban nem fordult elő.
_VF_NYELVTAN = frozenset(('abs', 'emphaticus', 'számban', 'kérdő', 'partikulával', 'partikulaként', 'általában'))
_VF_NYELVTAN_KENT = re.compile(r'^[^\W\d_]*(?:névként|szóként|nemként)$')
_TART_NYELVTANI_TOVE = ('apok', 'apoc', 'metaplaszt', 'suffix', 'gyűjtőnév', 'szinonim', 'infinitiv', 'participi', 'perfect', 'imperfect',
                        'imperativ', 'causat', 'körülírt', 'eszközhatároz', 'rokon', 'egyeztet', 'igeragoz')
_TART_NYELVTANI_BARHOL = ('egyeztet', 'igeragoz', 'körülírt')      # a glossza bármely szava
_TART_NYELVTANI_SZO = frozenset(('absolute', 'cstr', 'coh', 'pass', 'személytelenül', 'tárgyesettel', 'önállóan', 'ritkán', 'rendszerint', 'másutt',
                                 'különösen', 'képletesen', 'ua', 'jelentése'))
_TART_ALTALANOS_EGYSZO = frozenset(('személy', 'név', 'főnév', 'hely'))
_TART_META_RESZ = ('metafor', 'hasonlat', 'megszemélyesít', 'kétséges', 'alakokra', 'mindkettőben')
_VF_NEVUTO = frozenset(('előtte', 'utánad', 'hozzád', 'tőled', 'neked', 'nekünk', 'rajtad'))
_VF_IGEKOTO = ('meg', 'el', 'be', 'ki', 'fel', 'le', 'át', 'vissza', 'össze', 'szét')


# „ua., tapogatózni, valami után tapogatózni”, „kétséges, koronákat vet ki”: a bevezető „ua.” / „kétséges” után többszavas, kisbetűs
# magyar meghatározás áll, amely a szótár valódi glosszája (a régi lapon helyes volt; `pontcim` 3. kör, A2)
_TART_ELOTAG_KIVETEL = re.compile(r'^(?:ua\.?|kétséges),\s+[a-záéíóöőúüű]+(?:[ ,]+[a-záéíóöőúüű]+){1,6}$')


def _tart_nyelvtani_kezdo(g):
    sz = _vf_szavak(g)
    if not sz:
        return False
    if _TART_ELOTAG_KIVETEL.match(g.strip()):
        return False
    # „absolute, átvitt értelemben népekről, amelyek isznak”: a nyelvtani előtag („absolute”) után álló, legalább három szavas
    # folytatás a meghatározás; ennek nyelvtani jellegét önállóan ítéljük
    if sz[0] == 'absolute' and ',' in g and len(sz) >= 4:
        return _tart_nyelvtani_kezdo(g.split(',', 1)[1])
    return (sz[0] in _TART_NYELVTANI_SZO or sz[0].startswith(_TART_NYELVTANI_TOVE) or any(w.startswith(_TART_NYELVTANI_BARHOL) for w in sz) or (len(sz) == 1 and sz[0] in _TART_ALTALANOS_EGYSZO)
            or (sz[0] == 'hely' and len(sz) > 1) or ' '.join(sz) == 'származik innen'
            or any(m in (g or '').lower() for m in _TART_META_RESZ))


def _vf_visszahato_mult(g):
    """„megfojtotta magát”, „kedvesnek mutatod magad”, „ajkaival leplezi magát a gyűlölködő”: a visszaható névmás igehely-fordításban
    (múlt idejű vagy 2. személyű igével, vagy a névmás után álló alannyal)."""
    t = (g or '').lower()
    if not re.search(r'\bmag(?:át|ad|am)\b', t):
        return False
    return bool(re.search(r'\b\w*(?:otta|ette|ötte|tta|tte|ttad|tted|tod|töd|ttál|ttél)\b|\bmag(?:át|ad|am)\s+(?:a|az)\s+[^\W\d_]+$', t))


_VF_TESTRESZ = ('test', 'szem', 'kez', 'láb', 'szív', 'lelk', 'fej', 'arc', 'ajk', 'csont', 'hús', 'bőr', 'torok', 'nyelv', 'vér')
_VF_BIRTOKOS_TEST = re.compile(r'^(?:' + '|'.join(_VF_TESTRESZ) + r')(?:em|am|om|öm|aim|eim|jaim|jeim|jai|jei)$')


def _vf_alany_ige(g):
    """Igehely-fordítás (alany + ige), amelyet a szótári glossza nem ad: a testrész birtokos alakja + ige („testem lesoványodott …”,
    „szemem elsorvadt a bánattól”, „csontjai szabaddá váltak”), többes szám múlt idő („leveleket küldtek”), 2. többes személy múlt
    („kifaragtattatok”), „a főnév + igekötős múlt” („a próba megtörtént”), „ige + személyes névmási névutó” („leborul előtte”)."""
    sz = _vf_szavak(g)
    if _VF_BIRTOKOS_TEST.match(sz[0] if sz else '') and (len(sz) >= 3 or (len(sz) == 2 and sz[1] in ('után', 'előtt', 'alatt', 'felett'))):
        return True
    if len(sz) == 2 and sz[0].endswith(('ket', 'kat')) and re.search(r'(?:ottak|ettek|öttek|ltek|ldtek)$', sz[1]):
        return True      # „leveleket küldtek”: tárgy + többes szám múlt
    if len(sz) >= 3 and sz[-1] in ('váltak', 'lettek'):
        return True
    if any(re.search(r'(?:tatok|tetek|ttatok|ttetek|tátok|tétek)$', w) for w in sz):
        return True
    # a névutó („a víz felett”, „a város mellett”) nem igekötős múlt idejű ige (külső bírálat 3.)
    # a „-ként” végű szó (essivus-formalis: „az istenség megjelöléseként”) nem ige
    if len(sz) == 3 and sz[0] in ('a', 'az') and sz[2].startswith(_VF_IGEKOTO) and re.search(r'(?:ént|élt|ott|ett|ött|ult|ült)$', sz[2]) \
            and not sz[2].endswith('ként') and sz[2] not in ('felett', 'fölött', 'mellett', 'között', 'helyett', 'előtt', 'mögött', 'körött', 'alatt'):
        return True
    return len(sz) >= 2 and sz[-1] in _VF_NEVUTO


# `pontcim` 3. kör, B: a tartalék-ágak kimenetére és az igehely után közvetlenül álló (G5: az igehelyet levágó előtag-tisztító által
# előkerült) glosszára: a kisebb/nagyobb jel („de < elvettetett”) szövegkritikai jegyzet, a záró „+” a forrás megszakadó szerkezete
# („hely Júda legszélső déli részén, +”), a „metaforája / hasonlata” használati leírás, a 2. személyű -sz végű ige („csavarosan
# bánsz”) igehely-fordítás: egyik sem a címszó jelentése. A régi (igehely nélküli) glosszára nem érvényes: a régi lapon álló érték marad.
_VF_IGEHELY_UTANI_SZABALYOK = (
    ('szovegkritikai_jel', lambda g: re.search(r'[<>]', g or '') is not None),
    ('plusz_veg', lambda g: re.search(r',\s*\+\s*$', g or '') is not None),
    ('metafora_leiras', lambda g: re.search(r'\b(?:metaforája|hasonlata)\b', (g or '').lower()) is not None),
    ('ige_2sz', lambda g: len(_vf_szavak(g)) >= 3 and re.fullmatch(r'[^\W\d_]*[bcdfghjklmnprtvz]sz', _vf_szavak(g)[-1]) is not None),
)

# Igenem-jellemzés (F241-D20, gondolatjel_nem_jelentes): a jelölt minden szava a zárt igenem-szókincsből való („visszaható és nem
# átható”, „tárgyas”, „műveltető”): nyelvtani címke, nem jelentés. Egy szabály, egy hely: a gondolatjeles ág (`kartya`) és a
# tartalék-ágak közös szűrője (`_VF_TARTALEK_SZABALYOK`) is ezt hívja.
IGENEM_SZO = frozenset(('visszaható', 'átható', 'átmenő', 'tárgyas', 'tárgyatlan', 'műveltető', 'ható'))
_IGENEM_KOTO = frozenset(('nem', 'és', 'vagy', 'is', 'csak'))


def igenem_jellemzes(g):
    szavak = re.findall(r'[^\W\d_]+', (g or '').lower())
    return bool(szavak) and any(w in IGENEM_SZO for w in szavak) and all(w in IGENEM_SZO or w in _IGENEM_KOTO for w in szavak)


_VF_TARTALEK_SZABALYOK = (
    ('igenem', igenem_jellemzes),
    ('nyelvtan', lambda g: bool(_VF_NYELVTAN.intersection(_vf_szavak(g)))),
    ('nyelvtan_kent', lambda g: (len(_vf_szavak(g)) == 1 and _VF_NYELVTAN_KENT.match(_vf_szavak(g)[0]) is not None)
     or re.fullmatch(r'(?:elvont|konkrét|egyes|gyűjtő) [^\W\d_]*(?:névként|szóként|nemként)', _vf_szoveg(g)) is not None),
    ('utana', lambda g: bool(_vf_szavak(g)) and _vf_szavak(g)[0] in ('utána', 'némileg', 'mindig', 'gyakran', 'néha')),
    # az „amit”-os mellékmondat („minden, amit (meg lehet) inni”) körülírás, nem a címszó glosszája (H8354/13: kontextusfüggő)
    ('amit', lambda g: 'amit' in _vf_szavak(g)),
    ('szemelyes', lambda g: bool(set(_vf_szavak(g)) & {'ők', 'őt', 'őket', 'ez', 'ezek', 'én'}) and g.rstrip().endswith('?')),
    # a használati leírás („átvitt értelemben a tűzről”) nem glossza; a lista végi vagy a „csak átvitt értelemben” megjegyzés
    # a glossza része marad („folyik, árad csak átvitt értelemben”, „sugároz, ragyogó, átvitt értelemben az örömről”), a
    # tisztító és a következő ág dönt
    ('ertelemben', lambda g: (re.match(r'^(?:[^\W\d_]+ )?értelemben\b', (g or '').lower()) is not None
                              and not _ROL_MELLEKMONDAT_VEG.search(g or ''))
     or re.search(r',\s*(?:csak )?(?:[^\W\d_]+ )?értelemben$', (g or '').lower()) is not None),
    ('nyelvtani_kezdo', _tart_nyelvtani_kezdo),
    ('jel_a_glosszaban', lambda g: bool(re.search(r'[<>?]|\d|\s-\w|\s[IVX]{1,3}$|\s[A-Z]\.?$|[a-záéíóöőúüű][A-Z]', g or ''))),
)


# A tartalék-ágak glosszájának záró tisztítója (F241-D20, `pontcim` kör, a független ellenőr S1-lelete): a glossza a forrásban a
# jelentés után vesszővel folytatódó nyelvtani/használati taggal („, alany …”, „, tárgyesettel”, „, suffixum követi”, „, a
# Nílusról …”, „, esőről”, „, ||”, „, képletesen”) vagy nyelvtani előtaggal („gerundivum, …”, „főnév …”, „tranzitív …”) együtt
# került ki. A jelzett tagtól a vég elmarad (a mag marad); a nyelvtani előtag és a használati előtag („a földről, süllyed”) elmarad.
_ZT_JELZO = re.compile(r'tárgyeset|tárgyas\b|\btárgya\b|\bkövetve\b|\bkövetik?\b|\bsuffixum|\bstatus\b|\balanya?\b|beleértve|'
                       r'hexateuch|állítmány|\bszerint\b')
_ZT_ROL = re.compile(r'[^\W\d_]+(?:ról|ről)\b')
_ZT_META_RESZ = frozenset(('képletesen', 'átvitten', 'különösen', 'önállóan', 'műszó', 'áttételes', 'kivéve', '||', '+', '**', 'ritkán',
                           'rendszerint', 'másutt', 'költői', 'késői', 'többnyire', 'általában', 'és', 'vagy'))
_ZT_ELOTAG_RESZ = frozenset(('absolute', 'gerundivum', 'elvont főnévként', 'főnévként', 'melléknévként', 'tranzitív', 'intranzitív', 'reflexív',
                             'főnév', 'melléknév', 'határozószó'))
_ZT_ELOTAG_SZO = ('főnév', 'tranzitív', 'intranzitív', 'gerundivum', 'melléknév', 'műveltető')
_ZT_NAGYBETUS_RESZ = re.compile(r'^[A-ZÁÉÍÓÖŐÚÜŰ][^\W\d_]+\s+\S')
_ZT_ZAROJEL_VEG = re.compile(r'\s*\((?:utána |késői|költői|ritka)?[^()]{0,20}tárgyeset[^()]*\)$|\s*\((?:késői|költői|ritka)\)$')


# a „-ról/-ről” taghoz tartozó, névmásból és egyetlen igéből álló vonatkozó mellékmondat („amelyek isznak”)
_ROL_MELLEKMONDAT_TAG = re.compile(r'amely(?:ek|et)? [^\W\d_]+')
_ROL_MELLEKMONDAT_VEG = re.compile(r'(?:ról|ről), amely(?:ek|et)? [^\W\d_]+$')


def zaro_tisztito(g):
    """A tartalék-ág glosszájának tisztított alakja (lásd fent), vagy None, ha semmi sem marad."""
    g = re.sub(r'\s+', ' ', g or '').strip()
    if not g:
        return None
    g = re.sub(r'(?:^|\s+)id quod$', '', g).strip()
    g = _ZT_ZAROJEL_VEG.sub('', g)
    g = re.sub(r',?\s+(?:csak\s+)?(?:[^\W\d_]+\s+)?értelemben\s*=.*$', '', g).strip(' ,')
    g = re.sub(r'[.\s*|+]+$', '', g)
    reszek = [r.strip() for r in g.split(',')]
    if len(reszek) > 1 and reszek[0].lower().rstrip('.') in ('ua', 'uo'):
        # „ua., tapogatózni, …”: a visszautaló előtag elmarad; ha utána csak használati tag áll („ua., az ellenség fölötti
        # ujjongásról”, H4222/4), nincs meghatározás
        reszek = reszek[1:]
        if all(re.search(r'(?:ról|ről)$', r) for r in reszek):
            return None
    # a nyelvtani előtag („gerundivum, …”, „elvont főnévként, …”); a használati előtag („a támadókról, kialszanak”) marad: a régi
    # lapon is így állt, levágása tartalomvesztés (F241-D20, pontcim lapi mérés)
    while len(reszek) > 1 and reszek[0].lower() in _ZT_ELOTAG_RESZ:
        reszek = reszek[1:]
    if 0 < len(reszek) <= 2 and reszek[0].split(' ')[0].lower() in _ZT_ELOTAG_SZO and len(reszek[0].split(' ')) > 1:
        reszek[0] = ' '.join(reszek[0].split(' ')[1:])
    ki = [reszek[0]] if reszek else []
    for n, r in enumerate(reszek[1:], 1):
        t = r.lower()
        if t in _ZT_META_RESZ and n + 1 < len(reszek) and reszek[n + 1].startswith('='):
            ki.append(r)                  # „beültetnek, képletesen, = megalapíttatnak”: az egyenlőségjel előtti tag a glossza része
            continue
        m = re.fullmatch(r'(.+?)\s+tárgyesett?(?:el|ével)', r)
        if m and not _ZT_JELZO.search(m.group(1).lower()):
            if ' ' not in m.group(1) and re.search(r'(?:ik|ni|ít|ul|ül|z|t|l|g|d)$', m.group(1)) and \
                    m.group(1).lower() not in ('személy', 'dolog', 'állatok', 'ember'):
                ki.append(m.group(1))     # „átugrik tárgyesettel”: a szó marad, a vonzatmegjegyzés elmarad; a tárgyat
                                          # megnevező főnév („…, személy tárgyesetével”) nem glossza
            break                         # „a termés tárgyesetével”: a névszói csoport a vonzat része, nem marad csonkán („a termés”)
        if _ZT_JELZO.search(t):
            break                         # a jelzett tagtól a vég: „alany …”, „tárgyesettel …”, „suffixum követi”
        # a használati megjegyzés („, a sasról”, „, a gonoszok útjáról”) és a „mint …” példatag („kiképzett, mint katonák”) marad: a
        # régi lapon is így állt, a lapi mérés szerint a levágása rövidülés-romlás (H3885/12, H6743/5, H3925/5; F241-D20)
        if len(ki) == 1 and ' ' not in ki[0] and re.fullmatch(r'amelynek [^\W\d_]+ [^\W\d_]+', t):
            ki.append(r)                  # „nép, amelynek nyelve dadogó”: az egyetlen általános főnevet a jelzői tagmondat határozza meg
            continue
        if ki and _ROL_MELLEKMONDAT_TAG.fullmatch(t) and re.search(r'(?:ról|ről)$', ki[-1]):
            ki.append(r)                  # „népekről, amelyek isznak”: a -ról/-ről használati taghoz tartozó, igét hordozó vonatkozó mellékmondat a jelentés része
            continue
        if t in _ZT_META_RESZ or t.startswith(('amely', 'amilyen')) or _ZT_NAGYBETUS_RESZ.match(r) or not t:
            continue
        ki.append(r)
    g = ', '.join(ki).strip(' ,')
    # vessző nélküli használati farok: „megvilágosodni a hajnalról”, „lopni dolgot tárgyesettel”, „felnyal (utána tárgyesettel)”
    m = re.match(r'^([^\W\d_]+ni)\s+(?:(?:a|az)\s+)?[^\W\d_]+(?:ról|ről)$', g)
    # a távolodást jelölő igekötős ige („letérni az útról”, „elfordulni a gonosztól”) vonzata a jelentés része (külső bírálat 6.)
    if m and not m.group(1).startswith(('le', 'el', 'ki', 'fel', 'föl', 'alá', 'át', 'vissza')):
        g = m.group(1)
    g = re.sub(r'\s+tárgyesett?(?:el|ével)$', '', g)
    return g.strip(' ,') or None


def versfordites_gyanus(g, tartalek=False, kihagy=(), igehely_utan=False):
    """Igaz, ha a glossza nem a címszó jelentése („fordított”: nem-jelentés szó, nyelvtani megjegyzés vagy igehely-fordítás,
    lásd fent); a hívó üresre cseréli. A szabályok a `_VF_SZABALYOK` (minden glosszára) és a `_VF_TARTALEK_SZABALYOK` (csak a
    tartalék-ágak kimenetére, `tartalek=True`) táblában, egyenként mérhetők."""
    return any(f(g) for nev, f in _VF_SZABALYOK if nev not in kihagy) or \
        (tartalek and any(f(g) for nev, f in _VF_TARTALEK_SZABALYOK if nev not in kihagy)) or \
        ((tartalek or igehely_utan) and any(f(g) for nev, f in _VF_IGEHELY_UTANI_SZABALYOK if nev not in kihagy))


# DT-F241tmj, C csoport: az alakcímkével nyíló BDB-szakasz („perfectum יִשְׁבֹּר Jer 19:11, stb.; … — megfog”), amelyben a
# jelentés az alaklista végén vagy egy igehely után áll. Szűk, bizonyítékos szabály: a szakasz eleje CSAK alaklista-elemekből
# áll (nyelvtani szó, héber alak, igehely, zárójeles megjegyzés, „stb.”, „összesen N-szer”, „és máshol”, „—”, „;”), és az
# első más szó kisbetűs magyar szó, amely közvetlenül igehely, héber alak, „—” vagy „;” után áll. Bármi más (ismeretlen
# sigla, „így”, „vö.”, „olv.”, „azaz”, nagybetűs szó, számjegyes vagy 70 karakternél hosszabb meghatározás) → None.
_ALAKLISTA_SZO = frozenset((
    'perfectum', 'imperfectum', 'participium', 'infinitivus', 'imperativus', 'jussivus', 'cohortativus', 'absolutus',
    'constructus', 'status', 'suffixummal', 'consecutivummal', 'passzív', 'hímnemű', 'nőnemű', 'egyes', 'többes', 'szám',
    'hímnem', 'nőnem', 'főnév', 'főnévként', 'melléknév', 'melléknévként', 'melléknévként,', 'igenév', 'aktív', 'szenvedő'))
_ALAKLISTA_NEM_GLOSSZA = frozenset((
    'így', 'vö', 'l', 'ld', 'olv', 'csak', 'azaz', 'de', 'és', 'vagy', 'ua', 'stb', 'amelyet', 'alany', 'tárgyesettel',
    'egy', 'is', 'mint', 'mind', 'mindkettő', 'összesen', 'talán', 'kétséges', 'valószínűleg', 'rendszerint', 'szintén',
    'hasonlóan', 'ugyanígy', 'pl', 'van', 'főnévvel', 'igen', 'gyakran', 'alanya', 'kölcsönös', 'hiányzik', 'törli', 'helyett', 'szerint'))
# az alaklista utáni nyelvtani vagy szintaktikai megjegyzés kezdete: a glossza itt véget ér („gyötrelmet okoz, tárgyesettel”)
_ALAKLISTA_META = frozenset(('így', 'participium', 'perfectum', 'imperfectum', 'infinitivus', 'imperativus', 'amelyet', 'csak', 'tárgyesettel', 'abszolút', 'mindig', 'utána', 'alanya', 'alany', 'pl', 'azaz',
                             'ahol', 'ahonnan', 'valószínűleg', 'olv', 'vö', 'l', 'ezért', 'néha', 'tehát', 'mert'))
_ALAKLISTA_LEIRO = re.compile(r'(?i)\b(?:aktív|passzív|szenvedő|alakban|alakja|továbbá|előtt|intranzitív|gyakrabban|'
                              r'előfordul|helyhatározóval|egyszótagú|denominativum|qal|niph`?al|pi`?el|pu`?al|hiph`?il|'
                              r'hoph`?al|hithpa`?el)\b')
# ragozott (személyes, múlt idejű vagy birtokos) alak: idézett mondat fordítása („ágyamat úsztatom”, „beiktattam királyomat”),
# nem a címszó jelentése
_ALAKLISTA_RAGOZOTT = re.compile(r'(?i)\b\w*(?:amat|emet|omat|ömet|ottak|ettek|ottam|ettem|attam|ttam|ttem|ják|jük|tom|töm)\b|'
                                 r'\b\w{4,}ja\b')
_ALAKLISTA_TAJEKOZTATO = frozenset(('tárggyal', 'követi', 'talán', 'mindig', 'ugyancsak', 'átvitt', 'főnévi', 'igenév', 'igenévvel', 'számú', 'alannyal', 'személytelen', 'hexateuchban', 'felkiáltás', 'suffixummal', 'suffixum', 'tárgyeset', 'célhatározói', 'helyett', 'stb', 'személyi'))
_ALAKLISTA_MONDAT = frozenset((
    'hogy', 'ha', 'nem', 'én', 'te', 'ő', 'mi', 'ti', 'ők', 'engem', 'téged', 'őt', 'őket', 'minket',
    'rám', 'rád', 'ellenem', 'ellened', 'felettünk', 'néped', 'anyám', 'lelkem', 'szívem', 'hogyan', 'miután',
    'mégpedig', 'mindegyik', 'ne', 'vagyok', 'van', 'volt', 'voltál', 'leszel', 'legyen', 'legyél', 'amikor',
    'azon', 'ez', 'ezt', 'azt', 'akik', 'aki', 'amely', 'ahol'))
_ALAKLISTA_IGEALAK = frozenset(('perfectum', 'imperfectum', 'participium', 'infinitivus', 'imperativus', 'jussivus', 'cohortativus'))
_HEBER_TOK = re.compile('[\u0590-\ufb4f]')
_KONYV_TOK = re.compile(r'^[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6}\.?$')
_VERS_TOK = re.compile(r'^\d+(?::\d+)?(?:[-–]\d+(?::\d+)?)?[a-c]?[,;.]?$')
_FEJEZET_TOK = re.compile(r'^\d+:\d+')
_SORSZAM_TOK = re.compile(r'^(?:\d+|1s|2s|3s)\.$')
_MAGYAR_KISBETUS = re.compile(r'^[a-záéíóöőúüű]+')


def _zarojelek_atugrasa(tok, i, korlat=12):
    """A `tok[i]` „(”-vel vagy „[”-lel nyíló zárójeles megjegyzés vége utáni token indexe, vagy None (nem záródik `korlat`
    tokenen belül)."""
    mely = 0
    for j in range(i, min(len(tok), i + korlat)):
        mely += tok[j].count('(') + tok[j].count('[') - tok[j].count(')') - tok[j].count(']')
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


# rövid, csupa kisbetűs magyar zárójeles megjegyzés („(tárgyeset)”, „(szó szerint)”), amely a glossza része lehet
_ZAROJEL_CSOPORT = re.compile(r'\([a-záéíóöőúüű-]+(?: [a-záéíóöőúüű-]+){0,3}\)')
_ZAROJEL_RESZ = _ZAROJEL_CSOPORT
_ALAKLISTA_NYELVTAN = frozenset(('abs', 'emphaticus', 'számban', 'általában', 'kérdő', 'partikulával', 'partikulaként', 'névelővel',
                                 'elöljáróval', 'mellékmondat', 'mellékmondatban', 'kifejezésként', 'értelemben', 'használatban'))
_SORSZAM_ALAK = re.compile(r'^[1-4]\.$')
_SZER_TOK = re.compile(r'^\d+-(?:szer|szor|ször)[,;.]?$')
_SIGLA_KT = frozenset(('Kt', 'Qr'))
_ALAKLISTA_ELOSZO = frozenset(('tárgyesettel', 'mindkettő', 'konkrétan'))      # a meghatározás előtti szintaktikai előtag
_ALAKLISTA_ELOSZO_KETTOSPONT = frozenset(('mindkettő', 'konkrétan', 'képletesen'))


def _alaklista_vonzat(tok, i):
    """„amelyet <héber> követ” vagy „a <héber> szóval”: az alaklista vonzatmegjegyzése; az utána álló token indexe, vagy None."""
    t0 = tok[i].strip(',;:').lower()
    if t0 == 'amelyet':
        for j in range(i + 1, min(len(tok), i + 4)):
            if tok[j].strip(',;:') == 'követ':
                return j + 1
            if not (_HEBER_TOK.search(tok[j]) or tok[j] in ('+', '־')):
                return None
    if t0 in ('a', 'az') and i + 2 < len(tok) and _HEBER_TOK.search(tok[i + 1]) and tok[i + 2].strip(',;:.') == 'szóval':
        return i + 3
    if t0 in ('alanya', 'alany') and i + 1 < len(tok) and _HEBER_TOK.search(tok[i + 1]):
        j = i + 1
        while j < len(tok) and (_HEBER_TOK.search(tok[j]) or tok[j] in ('+', '־')):
            j += 1
        return j
    return None


def alaklista_utani_glossza(jel, hu):
    """Az alakcímkével nyíló BDB-szakasz meghatározása az alaklista végén vagy egy igehely után (lásd fent), vagy None.
    Az alaklista elemei az alakcímkén és a héber alakon túl az igehely, az `N-szer`, a `Kt`/`Qr`, a zárójeles és szögletes
    megjegyzés, a vonzatmegjegyzés („amelyet בְּ követ”, „a עִם szóval”) és a `l. fent`; az alakcímke-sorozat (+ héber alak)
    után közvetlenül álló meghatározás is glossza („perfectum fogságba esik אֻסְּרוּ …”)."""
    s = vegyes_cim_nelkul(jel, jelolo_levag(hu or '', jel)).strip()
    g = _jelentes_leiro_kettospont_utan(s)
    if g:
        return g
    tok = s.split()
    if not tok or tok[0].lower().strip(',:') not in _ALAKLISTA_SZO and not _SORSZAM_TOK.match(tok[0]):
        return None
    elozo = 'alak'        # a legutóbb elfogyasztott elem fajtája: alak | heber | hely | kotojel | pontosvesszo
    zarojel_utan = False  # a legutóbbi alakcímke / kötőjel óta zárójeles megjegyzést ugrottunk át
    igealak = ''          # a legutóbbi igealak-címke („imperativus”, „perfectum”, …; a „hímnemű”, „szám” nem)
    i = 0
    while i < len(tok):
        t = tok[i]
        t0 = t.strip(',;:')
        vz = _alaklista_vonzat(tok, i)
        if vz is not None:
            i, elozo = vz, 'hely'
            continue
        if t0.lower() in _ALAKLISTA_SZO or _SORSZAM_ALAK.match(t) or (_SORSZAM_TOK.match(t) and elozo != 'alak'):
            elozo = 'cimke_kettospont' if t.endswith(':') else 'alak'
            zarojel_utan = False
            if t0.lower() in _ALAKLISTA_IGEALAK:
                igealak = t0.lower()
        elif t0 in ('—', '–') or t == '—;':
            # (a `_HEBER_TOK` osztálya a kötőjelet is elnyeli, ezért a kötőjel-ág a héber ág előtt áll)
            elozo = 'kotojel'
            zarojel_utan = False
        elif _HEBER_TOK.search(t) or t0 in ('+', '־', '׳'):
            elozo = 'heber'
            zarojel_utan = False
        elif _FEJEZET_TOK.match(t) or (_KONYV_TOK.match(t) and i + 1 < len(tok) and _FEJEZET_TOK.match(tok[i + 1])) or \
                (_VERS_TOK.match(t) and elozo == 'hely') or (_KONYV_TOK.match(t) and elozo in ('hely', 'heber')
                                                              and i + 1 < len(tok) and _VERS_TOK.match(tok[i + 1])):
            elozo = 'hely'
            zarojel_utan = False
        elif _SZER_TOK.match(t) or t0 in _SIGLA_KT:
            elozo = 'hely'
        elif t0 in ('l', 'l.') and t.startswith('l.') and i + 1 < len(tok) and tok[i + 1].strip(',;.') in ('fent', 'lent'):
            i += 1
            elozo = 'hely'
        elif t0 in ('stb', 'stb.') or t.startswith('stb.'):
            elozo = 'hely'
        elif t0 == 'összesen' and i + 1 < len(tok) and re.match(r'^\d+-(?:szer|szor|ször)', tok[i + 1]):
            i += 1
            elozo = 'hely'
        elif t0 == 'és' and i + 1 < len(tok) and tok[i + 1].strip(',;') == 'máshol':
            i += 1
            elozo = 'hely'
        elif t.startswith(('(', '[')):
            j = _zarojelek_atugrasa(tok, i, 30)
            if j is None:
                return None
            i = j
            zarojel_utan = zarojel_utan or elozo == 'alak'     # csak az alakcímke után közvetlenül álló zárójeles megjegyzés számít
            continue
        elif t.endswith(';') and not _MAGYAR_KISBETUS.match(t):
            elozo = 'pontosvesszo'
        else:
            break
        if t.endswith(';') and elozo in ('alak', 'heber', 'hely'):
            elozo = 'pontosvesszo' if elozo != 'hely' else 'hely'
        i += 1
    # a meghatározás előtti szintaktikai előtag („tárgyesettel körülzár”, „mindkettő: leveretni”)
    i_kezd = i
    while i + 1 < len(tok) and (tok[i].strip(',;:').lower() in _ALAKLISTA_ELOSZO
                                or tok[i].rstrip(',;:').lower() in _ALAKLISTA_ELOSZO_KETTOSPONT and tok[i].endswith(':')):
        i += 1
    if i >= len(tok) or elozo not in ('hely', 'heber', 'kotojel', 'pontosvesszo', 'cimke_kettospont', 'alak') or \
            not _MAGYAR_KISBETUS.match(tok[i]):
        return None
    # az „imperativus” alak és igehely után álló, felszólító módú igével nyíló, a forrásban kihagyásjellel csonkolt jelölt
    # („imperativus … קָרְחִי Mik 1:16 csinálj kopaszságot... miatt”) a példavers töredékes fordítása, nem a címszó jelentése; a
    # csonkítatlan felszólító alak („Ézs 51:23 hajolj le”, „Zsolt 37:7 várj sóvárogva”) a szótár saját glosszája (EN „bow down”,
    # „wait longingly”; adat/pontcim_itelet.tsv `hiba` ítélet, H7812/3, H2342/23)
    if igealak == 'imperativus' and elozo == 'hely' and re.fullmatch(r'[^\W\d_]{3,}j', tok[i].strip(',;:')) and \
            any(re.search(r'(?:\.\.\.|…)', t) for t in tok[i:i + 6]):
        return None
    # a zárójeles megjegyzéssel együtt álló változat az elsőbb („néz (szó szerint)”); ha az nem jelentés, a zárójel előtti rész
    for zarojellel in (True, False):
        g = _alaklista_kivag(tok, i, elozo, zarojellel)
        g = _alaklista_szur(g) if g else None
        if g:
            # `pontcim` 3. kör, B: az igehely (vagy héber alak) után közvetlenül álló, vesszővel záruló egyetlen szó, amelyet vonatkozó
            # mellékmondat folytat („tűz, amelyet nem fújt”), egy idézett mondat kezdete, nem a szakasz glosszája; a „tárgyesettel”
            # vonzat tárgya („tárgyesettel por”) a vonzott főnév, nem az ige jelentése (a főnévi igenév igei jelentés marad)
            if i > i_kezd and tok[i_kezd].strip(',;:').lower() == 'mindkettő' and len(g.split()) >= 2 and g.split()[-1].endswith(('ára', 'ére')):
                return None       # „mindkettő kutak teljes betömésére”: a „mindkettő” után célhatározós használati leírás áll, nem jelentés
            if i > 0 and tok[i - 1].strip(',;:').lower() in ('hímnemű', 'nőnemű') and re.match(r'(?:a|az) ', g):
                return None       # „2. hímnemű a hamis próféta Semája őse”: a személynévi szakasz leírása (a név viselőjét írja le), nem jelentés
            if ' ' not in g and ',' not in g and not g.endswith('ni'):
                kov = tok[i + 1].strip(',;:.').lower() if i + 1 < len(tok) else ''
                if (zarojel_utan and tok[i].endswith(',')) or (i > i_kezd and tok[i_kezd].strip(',;:').lower() == 'tárgyesettel') or \
                        (tok[i].endswith(',') and elozo in ('hely', 'heber') and kov in ('amelyet', 'amely', 'amelynek', 'amelyek', 'amelyeket')):
                    return None
            return g
    return None


def _alaklista_kivag(tok, i, elozo, zarojellel):
    """A `tok[i]`-től induló meghatározás nyers alakja (szűrés előtt), vagy None."""
    ki = []
    atugor = 0          # a már átvett zárójeles csoport belső tokenjei nem dolgozódnak fel újra (külső bírálat 13.)
    for n, t in enumerate(tok[i:], i):
        if n < atugor:
            continue
        if t == '.':
            break
        if '(' in t:
            # a zárójel előtti rész csak akkor glossza, ha a zárójel után nem folytatódik a mondat („földet (tárgyeset)
            # magáénak vesz”: a vágás utáni „földet” téves volna); a rövid, magyar zárójeles megjegyzés a glossza része
            j = _zarojelek_atugrasa(tok, n)
            zj = ' '.join(tok[n:j]) if j is not None else ''
            if zarojellel and j is not None and t.startswith('(') and ki and _ZAROJEL_CSOPORT.fullmatch(zj.rstrip(',;.')):
                ki.extend(tok[n:j])
                if tok[j - 1][-1] in ',;.':
                    ki[-1] = ki[-1].rstrip(',;.')
                    break
                atugor = j
                continue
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
            # „majdnem = a kánaániták földje”: az egyenlőségjel után magyar meghatározás folytatódik; igehely, héber
            # alak vagy a szakasz vége előtt az egyenlőségjel már nem a glosszához tartozik
            if t == '=' and n + 1 < len(tok) and _MAGYAR_KISBETUS.match(tok[n + 1]) and ki[-1].endswith(','):
                ki.append(t)          # „beültetnek, képletesen, = megalapíttatnak”; a „majdnem = …” (vessző nélkül) nem glossza
                continue
            if t == '=' and (n + 1 >= len(tok) or _HEBER_TOK.search(tok[n + 1]) or _FEJEZET_TOK.match(tok[n + 1])
                             or _KONYV_TOK.match(tok[n + 1])):
                break
            return None
        if _HEBER_TOK.search(t) or _FEJEZET_TOK.match(t) or t in ('—', '–', '+', '=') or ':' in t:
            if ':' in t and not _HEBER_TOK.search(t) and '(' not in t and not _FEJEZET_TOK.match(t):
                if t.endswith(':') and (n + 1 >= len(tok) or _SORSZAM_TOK.match(tok[n + 1])
                                        or tok[n + 1].lower().strip(',:') in _ALAKLISTA_SZO or _HEBER_TOK.search(tok[n + 1])):
                    ki.append(t.rstrip(':'))      # „simává tesz:” / „kihúzatik, eltávolíttatik: 3. hímnemű …” / „lovas: אֲתֹנוֺת”: a glossza kettősponttal zárul
                    break
                # „kölcsönös értelemben: beszélni egymással”, „a bőség kifejezésére: nagy mennyiségű vér”: a kettőspont előtti
                # használati leírás nem glossza, a meghatározás utána áll
                leiro = ki + [t.rstrip(':')]
                if t.endswith(':') and re.search(r'(?:értelemben|használatban|kifejezésére|jelentésben)$', leiro[-1]) and len(leiro) <= 4:
                    ki = []
                    continue
                return None          # a kettőspont a magyarázat bevezetője, nem glossza
            break
        if ki and (_KONYV_TOK.match(t) or t.rstrip(',;.').lower() in _ALAKLISTA_META):
            break
        ki.append(t.rstrip(';.') if t[-1] in ';.' else t)
        if t[-1] in ';.':
            break
    if ki and ki[-1] == '':
        ki.pop()
    while ki and (ki[-1].rstrip(',').lower() in ('a', 'az', 'egy', 'és', 'vagy', 'is', 'mint') or ki[-1] in ('=', ',')):
        ki.pop()
    return ' '.join(ki).strip(' ,;=') or None


# az igei elemet (tárgy + melléknévi igenév) hordozó „-ról/-ről” kifejezés („a termést pusztító sáskákról”) a szakasz egyetlen
# meghatározása: a jelentés maga a használati kör leírása, amelyet az ige azonosít
_ROL_IGEI = re.compile(r'(?:(?:a|az) )?[^\W\d_]{3,}t [^\W\d_]{3,}[óő] [^\W\d_]+(?:ról|ről)')


def _alaklista_szur(g):
    """A kivágott jelölt záró szűrői (nem-jelentés, ragozott mondat, használati megjegyzés), vagy None."""
    if not g or g.split()[0].lower() in _ALAKLISTA_NEM_GLOSSZA or re.search(r'[\d^\]\[+]', g) or len(g) > 70 or \
            re.search(r'\b(?:Kt|Qr|stb)\b', g):
        return None
    if _ALAKTANI_KEZDET.match(g) or _ALAKLISTA_LEIRO.search(g) or g.split()[0].lower() in _ALAKLISTA_SZO:
        return None
    # a „tárgyesetével” jellegű szintaktikai záró taggal a glossza csak a tag előtti része (a „személy tárgyesetével” egyedül nem jelentés)
    reszek = [r.strip() for r in g.split(',')]
    # a záró használati megjegyzés („, országról”, „, dologra vonatkozó”, „, tárgyesettel”) nem része a jelentésnek
    def _zj_nelkul(t):
        return _ZAROJEL_CSOPORT.sub('', t)
    while len(reszek) > 1 and (re.search(r'tárgy|vonatkozó', _zj_nelkul(reszek[-1])) or re.fullmatch(r'[^\W\d_]+(?:ról|ről)', reszek[-1])):
        reszek.pop()
    if re.search(r'tárgy', _zj_nelkul(reszek[-1])):
        reszek.pop()
    g = ', '.join(reszek)
    if not g:
        return None
    # a szakaszt nem a címszó jelentése, hanem egy idézett mondat vagy tagmondat fordítása adja (személyes névmás, kötőszó,
    # tagadás, 6 szónál hosszabb, felkiáltás): ez az igehely-fordítás a kontextusfüggő ítéletű sorok jele, nem lexémaglossza
    szavak = re.findall(r'[^\W\d_]+', g.lower())
    if re.fullmatch(r'([^\W\d_]+), névelővel (?:a|az) \1', g.lower()):
        return g          # „ugráló, névelővel az ugráló”: a névelős alak maga a glossza része (`pontcim` 3. kör, A2)
    szavak_zarojel_nelkul = re.findall(r'[^\W\d_]+', _ZAROJEL_CSOPORT.sub('', g).lower())   # „földet (tárgyeset) magáénak vesz”
    if _ALAKLISTA_RAGOZOTT.search(g) or _ALAKLISTA_TAJEKOZTATO.intersection(szavak_zarojel_nelkul) or \
            _ALAKLISTA_NYELVTAN.intersection(szavak):
        return None
    if re.search(r'[()]', _ZAROJEL_CSOPORT.sub('', g)):
        return None
    if len(reszek) == 1 and szavak[-1].endswith(('ról', 'ről')) and not _ROL_IGEI.fullmatch(g) or szavak[0] == 'és':
        return None       # „a tengerről”, „az összes ujjról”: használati megjegyzés vagy idézett kifejezés, nem jelentés
    if len(szavak) > 5 or g[-1] in '!?' or not any(len(w) >= 3 for w in szavak) or _ALAKLISTA_MONDAT.intersection(szavak):
        return None
    if re.fullmatch(r'[^\W\d_]*(?:névként|szóként|nemként|ként)', szavak[0]) and len(szavak) == 1:
        return None       # „főnévként”, „határozószóként”, „tulajdonnévként”: nyelvtani megjegyzés
    return g


# G4 (F241-D20, `pontcim` ok): az egyenlőségjel utáni magyar meghatározás („b. ׳ע + בָּשָׂר = test, Jób 2:5”, „többes szám =
# falvak, város neve után”, „királyé = trón”): az egyenlőségjel a héber kifejezés vagy az alak jelentését adja. Nem glossza,
# ha az egyenlőségjel igehelyet, törzsnevet vagy héber kifejezést azonosít („= Ézs 37:3”, „= Niph`al”, „= בְּ”): ezeknél nem
# kisbetűs magyar szó követi.
_EGYENLO = re.compile(r'(?:^|(?<=\s))\*{0,2}=\s+(?=[a-záéíóöőúüű])')
_EGYENLO_VEG = re.compile(r'[;(.:\[]|\*\*|\s=\s|\s[—–]\s|\s\+|[\u0590-\ufb4f]|\d|'
                          r'(?<![\w])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ]{1,2}[a-záéíóöőúüű]{0,6}\s+\d|(?<![\w])[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüű]{1,6}$')
_EGYENLO_ELEJE = 70
# vessző nélkül: a záró szűrő (`_ZAROJEL_CSOPORT`-féle zárójel-tűrés) csak ezt engedi (a független ellenőr 3. köre)
_EGYENLO_ZAROJEL = re.compile(r'\([a-záéíóöőúüű][a-záéíóöőúüű -]{1,30}\)(?=\s+[a-záéíóöőúüű])')
_EGYENLO_CSONK = frozenset(('többes', 'egyes', 'stb', 'amelyet', 'rendszerint', 'abszolút', 'utána', 'így', 'vö', 'l', 'olv',
                            'pl', 'azaz', 'szó', 'mindig', 'gyakran', 'néha', 'főleg', 'csak', 'és', 'vagy', 'de'))


def egyenlosegjel_utani_glossza(jel, hu):
    """A „= <magyar meghatározás>” szakasz glosszája (lásd fent), vagy None. A glossza az egyenlőségjel utáni első olyan magyar
    kisbetűs szakasz, amely az első zárójelnél, kettőspontnál, pontosvesszőnél, héber betűnél, számjegynél vagy igehelynél
    véget ér; a csonka záró tagok (többes számú alak, vonatkozó névmás, „stb.”) vesszőnél elmaradnak. A kivágott szakasz
    megy át a `versfordites_gyanus` szűrőn és a szokásos hosszkorláton."""
    s = vegyes_cim_nelkul(jel, jelolo_levag(hu or '', jel)).strip()
    for m in _EGYENLO.finditer(s):
        if m.start() > _EGYENLO_ELEJE or re.search(r'\d+:\d+|\b[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+\d', s[:m.start()]):
            break         # az egyenlőségjel csak a szakasz elején, az első igehely előtt a szakasz meghatározása
        if re.search(r'(?:^|\s)[IVX]{1,3}\.\s', s[:m.start()] + ' '):
            continue      # „√ ירה: I. = dob, vö. mai arab”: a gyök homonim-számozása melletti etimológiai megjegyzés, nem a szakasz glosszája
        r = s[m.end():]
        v = _EGYENLO_VEG.search(r)
        # a rövid, kisbetűs, magyar zárójeles betoldás, amely után kisbetűs folytatás áll („napi (reggeli és esti) égőáldozat”), a glossza
        # része: a vágás nem a zárójelnél történik
        while v and r[v.start()] == '(' and _EGYENLO_ZAROJEL.match(r, v.start()):
            v = _EGYENLO_VEG.search(r, _EGYENLO_ZAROJEL.match(r, v.start()).end())
        if re.search(r'\bkétséges\b', r[:(v.end() if v else len(r)) + 60]):
            continue      # a forrás maga vitatja („= külső test JSir 4:7 …, de kétséges”): nem önálló glossza

        g = re.sub(r'\s+', ' ', r[:v.start()] if v else r).strip(' ,')
        tagok = [t.strip() for t in g.split(',')]
        for n, t in enumerate(tagok):
            if n and (not t or t.split(' ')[0].lower() in _EGYENLO_CSONK or _ALAKTANI_KEZDET.match(t)
                      or t.split(' ')[-1].lower() in ('után', 'előtt')):
                tagok = tagok[:n]
                break
        g = re.sub(r'(?:\s+(?:a|az|és|vagy|mint|egy|is|de))+$', '', ', '.join(tagok)).strip(' ,')
        szavak = re.findall(r'[^\W\d_]+', g.lower())
        if (not g or len(g) > 70 or len(szavak) > 6 or szavak[0] in _EGYENLO_CSONK or szavak[0] in _ALAKLISTA_NEM_GLOSSZA
                or _ALAKTANI_KEZDET.match(g) or _ALAKLISTA_LEIRO.search(g) or _ALAKLISTA_NYELVTAN.intersection(szavak)
                or not any(len(w) >= 3 for w in szavak) or re.search(r'[\d^\]\[+()]', _ZAROJEL_CSOPORT.sub('', g))):
            continue
        return g
    return None
