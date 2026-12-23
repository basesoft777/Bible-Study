#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV, egyszeri migráció (F241-KI23.9): a BDB-ág végleges beírása egyetlen változáslistából.

`lista`    a döntésekből (átolvasás, harmadik alak, jelek, vak minták, saját igazolás) a teljes változáslista
           (listak/vegso_valtozasok.tsv) a kiinduló állapothoz (a735301f1) képest, a kivétel- és tiltólista alapadatai.
`beir`     `--gyoker MAPPA`: a lista beírása a MAPPA tábláiba egyetlen futással; tervezett / tényleges / listán kívüli.
`naplo`    `--gyoker MAPPA`: a végleges napló, nyitott_cserek.tsv, jel_kivetelek.tsv, elutasitott_cserek.tsv,
           kieg_fejlec.tsv és a naplo_osszegzes.md eleje a MAPPA állapotából.
TSV: split / join, csv modul nélkül.
"""
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
os.environ.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
ESZKOZ = os.path.expanduser('~/wt-ki23-9-atemelt/eszkozok/beolvaszto')
import engedely as E  # noqa: E402
import vers_proba as V  # noqa: E402
import vesszo_jel as VJ  # noqa: E402
import dontes_vegrehajt as D  # noqa: E402
import jel_igen_eset as J  # noqa: E402
import sefaria_tanu_meres as S  # noqa: E402
import importlib.util  # noqa: E402
from kotes_hatarjel import tabla  # noqa: E402

_spec = importlib.util.spec_from_file_location('atemelt', os.path.join(ESZKOZ, 'atemelt.py'))
AT = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AT)

B, GY, MAPPA, EN, HU = V.B, V.GY, V.MAPPA, V.EN_UT, V.HU_UT
JELOLT = 'adat/bdb_forras_jelolt.tsv'
KIND = 'a735301f1'                      # a kiinduló (mai) állapot
ELOTTE = 'cb0f8a7bb~1'                  # a 2026-12-23-i első döntés előtti napló: minden javítás tartalma
ALAP = 'bf3ead404'
LISTA = MAPPA + 'listak/vegso_valtozasok_2.tsv'
BEIR_KIND = '49b52832d'                 # a javító beírás kiindulása (az adattáblák a 4a140624f állapotával azonosak)
ELOZO = '4a140624f'                     # az előző végső állapot (vegso_allapot.json: a mai cellák csereintervallumai)
FORCED = MAPPA + 'sajat_igazolas_nelkul.tsv'
ADAT = MAPPA + 'vegso_allapot.json'
POT = '[…]'
DONTES = 'a szerkesztő, 2026-12-23: a már élő BDB-javítás marad, ha a csoportja mintája legalább 98%-ban jó'
MEZO = {EN: 'szoveg', HU: 'forditas_hu'}
HU_KULCS = ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo')
VAK5 = ('bdb_pr-33946', 'bdb_pr-27924', 'bdb_pr-37920', 'bdb_pr-36706', 'bdb_pr-34011')
SZERKEZETI4 = ('bdb_pr-21466', 'bdb_pr-33758', 'bdb_pr-33881', 'bdb_pr-34063')
JEL17 = {tuple(x.split(':')) for x in (
    'H1558:2 H1826:2 H1992:4 H3426:4 H3541:8 H3557:2 H3594:2 H3832:2 H4984:2 H5130:2 H5234:3 H5373:2 H5414:2 H5749:2 '
    'H7136:2 H7363:4 H8130:2').split()}
# a magyar pár, ahol a gépi párosítás nem egyértelmű: a jel előtti szöveg (kézzel kiválasztva)
MAGYAR_KEZI = {'bdb_pr-08336': '(Az arab ', 'bdb_pr-29201': 'szíriai ', 'bdb_pr-29527': 'így szír ',
               'bdb_pr-30078': 'parancs, arab ', 'bdb_pr-32938': '(ᵑ7; szír ', 'bdb_pr-37883': '(Az arabban ',
               'bdb_pr-33946': 'vö. szír ', 'bdb_pr-27924': 'és az arab '}
NORM_OK = set(AT._OK_OSZTALY) | set(AT._EGYEB_OK)

# ---------------------------------------------------------------- harmadik alak: (átolvasás-azonosító) ->
# (szavak a csere előtt, szavak utána, új alak, TAHOT-vers, új héber szavak | új igehely)
HARMADIK = {
    'ig-014': (0, 1, 'דִּכְרִין', 'Ezsd 6:9', 'דכרינ'),
    'ig-030': (0, 0, 'כְּבוֺד', 'Eszt 1:4', 'כבוד'),
    'ig-041': (0, 0, 'נְוָלִי', 'Dán 2:5', 'נולי'),
    'ig-045': (0, 0, 'זָכָר),', '4Móz 5:3', 'זכר'),
    'ig-059': (0, 0, 'מִסְפַּר־צְעָדַי Job', 'Jób 31:37', 'מספר־צעדי'),
    'ig-072': (0, 0, 'יִזָּרַע', 'Náh 1:14', 'יזרע'),
    'ig-116': (0, 0, '(לַמֶּלֶךְ)', 'Neh 6:7', 'למלכ'),
    'ig-126': (0, 0, 'מזבח(ה)', '3Móz 14:20', 'מזבחה'),
    'ig-391': (0, 0, 'זָכָר-val),', '4Móz 5:3', 'זכר'),
    'me-001': (0, 0, '(עָפָר מִן־הָא׳);', '1Móz 2:7', 'עפר'),
    'me-018': (0, 0, 'חֶרֶב אֶל־הַבַּדִּים', 'Jer 50:36', 'חרב אל הבדימ'),
    'me-024': (0, 0, 'וַיִּרְכַּב עַל־כְּרוּב', '2Sám 22:11', 'וירכב על כרוב'),
    'me-040': (0, 0, 'חַרְבּוֺ אֶל־נְדָנָהּ׃', '1Krón 21:27', 'חרבו אל נדנה'),
    'me-048': (0, 0, 'פִּי הַבְּאֵר', '1Móz 29:3', 'פי הבאר'),
    'me-051': (0, 0, 'שַׁעַר הַפּ׳', '2Kir 14:13', 'שער'),
    'ig-593': (0, 0, 'שַׁעַר הַפּ׳', '2Kir 14:13', 'שער'),
    'me-052': (0, 0, 'פְּרִי הָאֲדָמָה', '1Móz 4:3', 'פרי האדמה'),
    'me-080': (0, 0, 'מֵעַל־פְּנֵי הָאֲדָמָה),', '5Móz 6:15', 'מעל פני האדמה'),
    'ig-316': (0, 0, 'בשׂמ(ים),', '2Móz 30:23', 'בשמימ'),
    'ig-509': (0, 0, 'מְשֶׁלֶמְיָ֫ה(וּ)', '1Krón 9:21', 'משלמיה'),
    # igehely: (előtte, utána, a teljes új szakasz, TAHOT-vers, az új igehely)
    'ig-129': (0, 0, '13:10;', '5Móz 13:9', '5Móz 13:10'),
    'ig-130': (0, 1, '2Sám 2:26;', '2Sám 2:26', '2Sám 2:26'),
    'ig-134': (0, 1, 'Zak 13:8;', 'Zak 13:8', 'Zak 13:8'),
    'ig-162': (0, 0, '118:19;', 'Zsolt 118:19', 'Zsolt 118:19'),
    'ig-194': (1, 0, '4Móz 4:33;', '4Móz 4:33', '4Móz 4:33'),
    'ig-195': (1, 0, '4Móz 4:39;', '4Móz 4:39', '4Móz 4:39'),
    'ig-196': (1, 0, '4Móz 4:43;', '4Móz 4:43', '4Móz 4:43'),
    'me-257': (1, 0, '4Móz 4:31;', '4Móz 4:31', '4Móz 4:31'),
    'ig-240': (1, 0, 'Bír 9:47),', 'Bír 9:47', 'Bír 9:47'),
    'ig-244': (0, 0, '30:10;', 'Ez 30:10', 'Ez 30:10'),
    'ig-322': (0, 0, '42:13', 'Jób 42:13', 'Jób 42:13'),
    'ig-323': (0, 0, '25:17', '1Móz 25:17', '1Móz 25:17'),
    'ig-367': (0, 0, '21:20', '1Krón 21:20', '1Krón 21:20'),
    'ig-420': (1, 0, 'Ez 21:20', 'Ez 21:15', 'Ez 21:20'),
    'ig-425': (0, 1, 'JSir 3:54', 'JSir 3:54', 'JSir 3:54'),
    'ig-438': (0, 1, '4Móz 22:30;', '4Móz 22:30', '4Móz 22:30'),
    'ig-450': (0, 1, 'Eszt 3:8', 'Eszt 3:8', 'Eszt 3:8'),
    'ig-465': (0, 0, '32:26;', 'Ez 32:26', 'Ez 32:26'),
    'me-088': (0, 1, '3Móz 7:33;', '3Móz 7:33', '3Móz 7:33'),
    'me-139': (0, 1, '4Móz 17:25;', '4Móz 17:10', '4Móz 17:25'),
    'me-219': (0, 1, 'Ruth 2:11;', 'Ruth 2:11', 'Ruth 2:11'),
    'me-241': (0, 1, 'Zak 11:17', 'Zak 11:17', 'Zak 11:17'),
    'me-263': (1, 0, 'Jer 14:22;', 'Jer 14:22', 'Jer 14:22'),
    'me-266': (0, 1, '5Móz 16:19;', '5Móz 16:19', '5Móz 16:19'),
    'me-301': (0, 1, '1Móz 15:13', '1Móz 15:13', '1Móz 15:13'),
    'me-313': (0, 1, '5Móz 32:38;', '5Móz 32:38', '5Móz 32:38'),
    'me-339': (0, 0, '29:33;', '4Móz 29:33', '4Móz 29:33'),
    'me-361': (0, 1, 'Bír 4:15', 'Bír 4:15', 'Bír 4:15'),
    'me-367': (0, 1, '4Móz 4:8', '4Móz 4:8', '4Móz 4:8'),
    'me-375': (0, 1, 'Neh 13:15;', 'Neh 13:15', 'Neh 13:15'),
    'me-386': (0, 1, 'Préd 7:29;', 'Préd 7:29', 'Préd 7:29'),
    'me-398': (0, 1, 'Ez 12:25;', 'Ez 12:25', 'Ez 12:25'),
    'me-401': (0, 1, 'Hag 2:18;', 'Hag 2:18', 'Hag 2:18'),
    'me-415': (0, 1, '2Kir 10:23', '2Kir 10:23', '2Kir 10:23'),
    'me-447': (0, 1, '4Móz 32:23', '4Móz 32:23', '4Móz 32:23'),
    'me-517': (0, 1, 'Zsolt 75:11;', 'Zsolt 75:11', 'Zsolt 75:11'),
    'me-558': (0, 1, 'Ézs 32:14;', 'Ézs 32:14', 'Ézs 32:14'),
}
# az újraítélt (`/n`) sorok igehely-harmadik alakjai: azonosító -> az új igehely (a TAHOT-vers a `tanu` / `idezet` V-tagja)
HARMADIK_IGE = {
    'ig-047/1': 'Ézs 65:13', 'ig-047/2': 'Ézs 65:14', 'ig-060/1': 'Zsolt 106:47', 'ig-067/1': 'Ézs 66:14',
    'ig-095/1': 'Zsolt 45:14', 'ig-095/2': 'Zsolt 45:16', 'ig-103/1': 'Hós 2:23', 'ig-108/1': '4Móz 23:22',
    'ig-109/1': '1Sám 15:26', 'ig-111/1': '1Kir 17:3', 'ig-111/2': '1Kir 17:5', 'ig-121/1': 'Jer 34:22',
    'ig-123/1': '1Krón 26:16', 'ig-124/1': 'Hós 13:4', 'ig-128/1': '5Móz 17:5', 'ig-166/1': 'Mik 2:2',
    'ig-186/1': 'Ez 48:20', 'ig-188/1': 'Zsolt 16:4', 'ig-189/1': '1Kir 17:10', 'ig-213/1': '3Móz 25:8',
    'ig-222/1': '4Móz 21:21', 'ig-297/1': 'Préd 8:12', 'ig-297/2': 'Préd 8:14', 'ig-297/3': 'Préd 9:1',
    'ig-300/1': 'Ez 12:28', 'me-186/1': '1Móz 21:26',
}
GYAKORI = 1000                          # e fölött a szócikk szava a versben nem bizonyít (אשר, בן)
ANGOL_NEV = dict(x.split('=') for x in (
    'Zsolt=Psa 1Móz=Gen 2Móz=Exod 3Móz=Lev 4Móz=Num 5Móz=Deut Józs=Josh Bír=Judg Ruth=Ruth 1Sám=1Sam 2Sám=2Sam '
    '1Kir=1Kin 2Kir=2Kin 1Krón=1Chr 2Krón=2Chr Ezsd=Ezra Neh=Neh Eszt=Esth Jób=Job Péld=Prov Préd=Eccl Én=Song '
    'Ézs=Isa Jer=Jer JSir=Lam Ez=Ezek Dán=Dan Hós=Hos Jóel=Joel Ám=Amos Abd=Obad Jón=Jonah Mik=Mic Náh=Nah Hab=Hab '
    'Zof=Zeph Hag=Hag Zak=Zech Mal=Mal Ámós=Amos Sof=Zeph Sir=Lam').split())
_GYAKORI = {}


def gyakori(v, st):
    """A szócikk szava GYAKORI-nál több versben áll."""
    if not _GYAKORI:
        c = collections.Counter(k for w in v.vers.values() for k in set().union(*[x[2] for x in w]) if k)
        _GYAKORI.update(c)
    k = V.strong_kulcs(st)
    return k >= 9000 or _GYAKORI.get(k, 0) > GYAKORI            # az előtag-szócikk (ה, ב, ל) a versben nem jelölt


def tk(hely):
    """Az igehely a TAHOT fájl könyvjelével (a tanúkapu a fájlban keres)."""
    return re.sub(r'^(JSir|Ám|Zof) ', lambda m: {'JSir': 'Sir', 'Ám': 'Ámós', 'Zof': 'Sof'}[m[1]] + ' ', hely)


def versreszlet(v, x, vers, k):
    """Az átolvasás idézetének héber szavai, ha a versben folytonosan állnak (legalább kettő, köztük a szócikk szava):
    a vers megfelelő szavai; különben ''."""
    if vers not in v.vers:
        return ''
    w = v.vers[vers]
    for resz in re.split(r' \| |„|”', x['idezet']):
        minta = [y for y in AT.mssh(resz)]
        if len(minta) < 2:
            continue
        for i in range(len(w)):
            j, mat = i, []
            for b in minta:
                while j < len(w) and not w[j][0]:
                    j += 1
                if j >= len(w) or not w[j][0].endswith(b):
                    break
                mat.append(w[j])
                j += 1
            if len(mat) == len(minta) and (k >= 9000 or k == 4480 or any(k in y[2] or (v.lemma.get(k) or ' ') in y[0] for y in mat)):
                return ''.join(y[1] for y in mat).strip()
    return ''


def hivek_t(v, t):
    """A szöveg igehelyei; a héber szóhoz tapadt könyvnév („הַשָּׁנָה2Chr”) elé szóköz."""
    return collections.Counter(h for _p, h in v.hivek(re.sub('(?<=[\u0591-\u05f4])(?=\\d)', ' ', t)))


def nemletezot_hozna(v, cella, p, regi, uj):
    """A csere visszaállítása olyan igehelyet írna vissza, amely nincs a TAHOT-ban, a javított pedig létezik."""
    pre, post = cella[max(p - 300, 0):p], cella[p + len(uj):p + len(uj) + 60]
    a, b = hivek_t(v, pre + regi + post), hivek_t(v, pre + uj + post)
    vissza, el = a - b, b - a
    van = lambda h: h in v.vers or h in letezo_mt()
    return any(not van(h) for h in vissza) and all(van(h) for h in el)


_MT = set()


def letezo_mt():
    """A héber (MT) versszámozás létező versei: a kiinduló bdb_vers_jelentes feloldott `mt_vers` mezői."""
    if not _MT:
        s = [x.split('\t') for x in git(ALAP, 'adat/bdb_vers_jelentes.tsv').split('\n') if x and not x.startswith('#')]
        i, j = s[0].index('mt_vers'), s[0].index('vers_feloldas')
        _MT.update(x[i] for x in s[1:] if len(x) > j and x[j] != 'nem_letezo_vers')
    return _MT


def igehely_csere(v, t, rs, hossz, cel, lang):
    """A nyers `t` cellában a [rs, rs+hossz) cseréhez tartozó igehely átírása `cel`-re: (kezd, vég, új) vagy None."""
    konyv_elotte, talalat = None, None
    for m in V.HIV.finditer(t):
        k = v.konyv.get(m[1].replace(' ', '')) if m[1] else None
        if (m.start() < rs + hossz and m.end() > rs) or (talalat is None and rs + hossz <= m.start() < rs + hossz + 12):
            talalat = (m, k, konyv_elotte)
            break
        if k:
            konyv_elotte = k
    if not talalat:
        return None
    m, k, elozo = talalat
    ck, cv = cel.rsplit(' ', 1)
    nev = ck if lang == HU else ANGOL_NEV[ck]
    if m[1] and k == ck:
        uj = m[0][:m.start(2) - m.start()] + cv
    elif m[1] and k:
        uj = nev + ' ' + cv
    elif m[1]:                                    # az első csoport nem könyvnév (pl. „v”): csak a szám előtti rész marad
        uj = m[0][:m.start(2) - m.start()] + nev + ' ' + cv
    else:
        uj = (cv if elozo == ck else nev + ' ' + cv)
    a, z = min(m.start(), rs), max(m.end(), rs + hossz)
    return a, z, t[a:m.start()] + uj + t[m.end():z]


def par_alkalmaz(seg, regi, uj):
    """A pár-pótlás (regi -> uj, két tanúval) a cella már módosított darabjára; None, ha nem illeszthető.
    Ha a célalak már áll, nem nyúl hozzá; ha a saját csere másik (tanú nélküli) számot írt, a kéttanús érték győz."""
    def minta(x):
        return re.compile((r'(?<![\d:])' if x[:1].isdigit() else '') + re.escape(x)
                          + (r'(?!\d)' if x[-1:].isdigit() else ''))
    if minta(uj).search(seg):
        return seg
    if len(minta(regi).findall(seg)) == 1:
        return minta(regi).sub(lambda m: uj, seg)
    a, b = re.findall(r'\d+:\d+', regi), re.findall(r'\d+:\d+', uj)
    hol = list(re.finditer(r'\d+:\d+', seg))
    if len(a) == 1 and len(b) == 1 and len(hol) == 1:
        ki = seg[:hol[0].start()] + b[0] + seg[hol[0].end():]
        kr, ku = regi.replace(a[0], '').strip(' ,;.'), uj.replace(b[0], '').strip(' ,;.')
        if kr == ku or minta(uj).search(ki):
            return ki
        if kr and ki.count(kr) == 1:
            return ki.replace(kr, ku)
    return None


# a jelkivételek szó szerinti, folyamatos Sefaria-helyei, ahol a jel_igen_eset.tsv idézete nem adja a szöveget betűre,
# ill. a vak minta kivételei (vak/jel_itelet.tsv: jel-040, 085, 092); a többi idézet nélküli kivétel visszaáll
KIVETEL_IDEZET = {
    'bdb_pr-01005': ('7d0326fc5cddfdf460c573bf9fc907d7.json', 'Ew§ 162 b = Arabic compar. and superl.'),
    'bdb_pr-01591': ('7fc9135d7a190bc2ee27b38848ad7fa9.json', 'mod. Arabic Nahr Baradâ.'),
    'bdb_pr-33946': ('57cf0bf819d7e68adb38da5e77eb34be.json', '(cf. Syriac supr.).'),
    'bdb_pr-36706': ('e97311a26027017213e33e641dddc7ab.json', 'on vocalization cf. Arabic supra'),
    'bdb_pr-34011': ('44d854dbd62783c229a3dcb4dbaf6f9f.json', 'cf. Syriac sub √ supr.;—'),
}
HAMIS_OK = {'bdb_pr-34063': 'a jel_igen_eset.tsv idézete a H7560 (arámi) szócikké, nem a helyé',
            'bdb_pr-27924': 'a helynek nincs Sefaria-szócikke', 'bdb_pr-33758': 'a helynek nincs Sefaria-szócikke',
            'bdb_pr-33881': 'a helynek nincs Sefaria-szócikke', 'bdb_pr-37920': 'a helynek nincs Sefaria-szócikke'}
_IDEGEN = re.compile('[\u0370-\u03ff\u1f00-\u1fff\u0600-\u06ff\u0700-\u077f\u1200-\u139f\u0800-\u083f]')


def kivetel_idezet(a, x):
    """(fájl, idézet) a jelkivételhez."""
    return KIVETEL_IDEZET.get(a) or (x.get('sefaria_fajl', ''), x.get('sefaria_idezet', ''))


def jel_nelkul(regi, uj):
    """Az `uj` az újonnan beírt „[…]” jelek nélkül."""
    m = uj
    while m.count(POT) > regi.count(POT):
        m2 = re.sub(r' \[…\](?!.*\[…\])', '', m, count=1)
        if m2 == m:
            m2 = re.sub(r'\[…\] ?(?!.*\[…\])', '', m, count=1)
        m = m2
    return m


def csak_jel(regi, mid, uj):
    """A `mid` -> `uj` jelbeírások a `regi`-re vetítve; a `mid` idegen szavainak helyére is jel kerül."""
    import difflib
    jelek = []
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, regi, mid, autojunk=False).get_opcodes():
        if op != 'equal' and _IDEGEN.search(mid[b1:b2]) and not _IDEGEN.search(regi[a1:a2]):
            jelek.append(a2)
    vissza = difflib.SequenceMatcher(None, mid, uj, autojunk=False).get_opcodes()
    for op, a1, _a2, b1, b2 in vissza:
        if op != 'equal' and POT in uj[b1:b2]:
            q = a1
            for op_, x1, x2, y1, y2 in difflib.SequenceMatcher(None, regi, mid, autojunk=False).get_opcodes():
                if y1 <= q <= y2:
                    q = x1 + (q - y1) if op_ == 'equal' else x2
                    break
            jelek.append(q)
    ki = regi
    for q in sorted(set(jelek), reverse=True):
        while q and ki[q - 1:q] == ' ':
            q -= 1
        while q < len(ki) and q and ki[q - 1].isalnum() and ki[q].isalnum():
            q += 1
        if ki[max(q - 4, 0):q + 4].count(POT):
            continue
        ures = re.search(r'\(\s*\)[\s,;]*$', ki[:q])          # üres zárójel: a jel a nyelvnév után, elé
        if ures and (not ki[:ures.start()].strip() or ki[:ures.start()].rstrip()[-1:].isalpha()):
            q = len(ki[:ures.start()].rstrip())
        ki = ki[:q] + (' ' if q else '') + POT + ('' if q else ' ') + ki[q:]
    return ki


def csak_ures_zarojel(regi, mid):
    """A két alak csak üres zárójel és írásjel elhagyásában tér el (szó, szám, héber szó változatlan)."""
    ures = r'\(\s*\)'
    betuk = iter(''.join(regi.split()))
    return (bool(mid.strip()) and bool(re.search(ures, regi)) and not re.search(ures, mid) and all(c in betuk for c in ''.join(mid.split()))
            and not set(''.join(regi.split())) - set(''.join(mid.split())) - set('(),;')
            and all(f(regi) == f(mid) for f in (AT.szamok, AT.szavak, AT.mssh)))


def b_ok(ok, regi, mid):
    """A jel mellől leválasztott rész osztálya: ha nem változtat számot és szót, a hivatkozás-címke lekerül róla."""
    if csak_ures_zarojel(regi, mid):
        return 'zarojel'        # a kiesett szó körüli üres zárójel a jelre cserélődik („(),” → „[…],”)
    tagok = [t for t in ok.split('+') if t not in ('hivatkozas', 'hivatkozas_kezi')]
    if tagok and not AT.idegen_valtozas(regi, mid, '+'.join(tagok)):
        return '+'.join(tagok)
    return ok


def fed(idezo, st, regi, uj, kornyezet):
    """Saját Sefaria-tételek a csere új elemeire (új elem nélkül a teljes új alakra), a hely szövegkörnyezetével:
    az idézet ablakában a cella valamelyik szomszéd szavának is állnia kell. [] ha nincs ilyen."""
    def el(f):
        return set(collections.Counter(f(uj)) - collections.Counter(f(regi)))
    uj_el = [(f, el(f)) for f in (AT.szamok, AT.szavak, AT.mssh)]
    szomszed = {w for w in re.findall(r'[^\W_]{3,}|\d+:\d+|[\u05d0-\u05ea]{3,}', kornyezet)} - set(
        re.findall(r'[^\W_]{3,}|\d+:\d+', uj))
    tomor = ''.join(unicodedata.normalize('NFC', uj).split())
    mind = any(e for _f, e in uj_el)
    if mind:
        mintak = [re.escape(x.split(':')[-1] if x[:1].isdigit() else x[6:] if x.startswith('könyv:') else x)
                  for _f, e in uj_el[:2] for x in sorted(e)] or ['[\u0591-\u05f4]+']
    else:
        if len(tomor) < 2:
            return []
        mintak = [r'\s*'.join(map(re.escape, tomor))]
    hiany = [(f, set(e)) for f, e in uj_el]
    ki = []
    for minta in mintak + (['[\u0591-\u05f4]{2,}'] if uj_el[2][1] else []):
        legjobb = None
        for fajl, q, _l in idezo.szovegek(st):
            for n, m in enumerate(re.finditer(minta, q)):
                if n > 200:
                    break
                r = q[max(m.start() - 70, 0):m.end() + 50]
                if ';;' in r or '::' in r or '\n' in r or '\t' in r:
                    continue
                r = r.strip()
                sz = sum(1 for w in szomszed if w in r)
                uj_db = sum(len(e & set(f(r))) for f, e in hiany)
                if not sz or (mind and not uj_db):
                    continue
                if legjobb is None or (uj_db, sz) > legjobb[0]:
                    legjobb = ((uj_db, sz), fajl, r)
        if legjobb and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', legjobb[1], legjobb[2]):
            t = 'SEFARIA_BDB::%s::igazol::%s' % (legjobb[1], legjobb[2])
            if t not in ki:
                ki.append(t)
            hiany = [(f, e - set(f(legjobb[2]))) for f, e in hiany]
        if mind and not any(e for _f, e in hiany):
            break
    return ki


def tilto_el(tilto, sorok):
    """[(tiltólista-sor, [azon])]: a sorok tartalma szerint élő tiltott csere (a #1456 kapujának állapot nélküli ága)."""
    elo = collections.defaultdict(list)
    for r in sorok:
        if r['fajta'] == 'csere':
            elo[(r['tabla'], r['kulcs'], r['mezo'])].append(r)
    ki = []
    for t in tilto:
        a = [r['azon'] for r in elo.get((t['tabla'], t['kulcs'], t['mezo']), ()) if AT.azonos_csere(t, r['regi'], r['uj'])]
        if a:
            ki.append((t, a))
    return ki


JEL_HELY_BE = False
# (strong, szakasz): (angol, magyar) szavak, amelyek a Sefaria szerint a nyelvnév és a kiesett szó között állnak
JEL_HELY = {
    ('H0853', '3'): ('uses', 'hasonlóan használja'), ('H1826', '2'): ('in II.', 'II.-ben'),
    ('H1984', '6'): ('Pa`el', 'Pael'), ('H1992', '4'): ('(one form)', '(egy alak)'),
    ('H3541', '8'): ('with prefixes', 'előtagokkal'), ('H3557', '2'): ('Aph`el', 'Aph`el'),
    ('H3594', '2'): ('and Persian', 'és perzsa'), ('H3634', '2'): ('I. 2', 'I. 2'),
    ('H3832', '2'): ('Pa`el', 'Pa`el'), ('H4984', '2'): ('in', 'in'), ('H5130', '2'): ('quadril.', 'quadril.'),
    ('H5234', '3'): ('Aph`el', 'Aph`el'), ('H5254', '2'): ('Pa`el', 'Pa`el'), ('H5373', '2'): ('transposed', 'áthelyezve'),
    ('H5414', '2'): ('Imperfect', 'imperfectum'), ('H5737', '4'): ('(in Syria)', '(Szíriában)'),
    ('H5749', '2'): ('Pa`el', 'Pa`el'), ('H6921', '3'): ('sirocco (', 'szirokkó ('), ('H7136', '2'): ('II. 3,', 'II. 3,'),
    ('H7363', '4'): ('Pa`el', 'Pa`el'), ('H8130', '2'): ('hate is', 'gyűlöl'), ('H8257', '2'): ('has', ''),
}


def szigor_tetelek(v, idezo, st, regi, uj, kornyezet, tanuk):
    """A kapu szigorításához: az `egyeb` címkés új héber szónak, ill. az eltűnő könyvnévnek saját idézet kell. Az új
    héber szavakra a közeli igehelyek verseiből (TAHOT) és a szócikkből (Sefaria); [] ha nincs mit pótolni."""
    uj_h = set(AT.mssh(uj)) - set(AT.mssh(regi))
    megvan = {w for t_ in tanuk if t_.startswith(('TAHOT::', 'SEFARIA_BDB::')) for w in AT.mssh(t_.split('::', 3)[-1])}
    ki = []
    if uj_h - megvan:
        ki += fed(idezo, st, regi, uj, kornyezet)
        megvan |= {w for t_ in ki for w in AT.mssh(t_.split('::', 3)[-1])}
    if uj_h - megvan:
        for _p, h in v.hivek(kornyezet):
            if h not in v.vers:
                continue
            w = v.vers[h]
            for i, x in enumerate(w):
                if set(AT.mssh(x[1])) & (uj_h - megvan):
                    q = ''.join(y[1] for y in w[max(i - 1, 0):i + 2]).strip()
                    if q and idezo.jegyzek.idezet_megvan('TAHOT', tk(h), q):
                        ki.append('TAHOT::%s::igazol::%s' % (tk(h), q))
                        megvan |= set(AT.mssh(q))
    return ki


def rafe_kotesek(v, gyoker, kot):
    """A gondozott szövegben két szót összetapasztó rafe-s helyek, amelyek nincsenek a nyitott listán: a két fél
    külön-külön szóként áll a TAHOT-ban, az egész egyben nem. Sorok a nyitott_kotesek.tsv alakjában; a szöveg nem
    változik."""
    szavak_ = {w[0] for l in v.vers.values() for w in l}
    van = {(x.split('\t')[1], x.split('\t')[3]) for x in kot if x.count('\t') == 5}
    cellak = [('en', d['strong'], d['sorszam'], d['szoveg'])
              for c, d in tablak(lambda p: olvas_fajl(os.path.join(gyoker, p))).items() if c[0] == EN]
    for x in olvas_fajl(os.path.join(gyoker, HU)).split('\n'):
        m = x.rstrip('\r').split('\t')
        if m[0] == 'BDB' and m[7] != 'elavult':
            cellak.append(('hu', m[1], re.sub(r'^sz(?=\d)', '', m[3]), m[6]))
    ki, latott = [], set()
    for ny, st, hely, t in cellak:
        for tok in re.findall('[\u0591-\u05f4]*\u05bf[\u0591-\u05f4]*', t):
            for m in re.finditer('\u05bf', tok):
                betu = m.start() - 1                        # a rafét hordozó betű
                while betu >= 0 and not '\u05d0' <= tok[betu] <= '\u05ea':
                    betu -= 1
                e = m.end()
                while e < len(tok) and not '\u05d0' <= tok[e] <= '\u05ea':
                    e += 1
                jo = None
                for q in (betu, e):                         # a kötés a betű előtt vagy mögött
                    a_, b_ = tok[:max(q, 0)], tok[max(q, 0):]
                    elso, masodik = a_.split('\u05be')[-1], b_.split('\u05be')[0]
                    # több egybetapadt szónál a szomszéd szó a végbetűs határig
                    elso = re.split('[ךםןףץ][\u0591-\u05c7]*(?=[\u05d0-\u05ea])', elso)[-1]
                    vb = re.search('[ךםןףץ][\u0591-\u05c7]*', masodik)
                    masodik = masodik[:vb.end()] if vb else masodik
                    betuk = re.findall('[\u05d0-\u05ea]', elso)
                    na, nb = V.M.nv(elso), V.M.nv(masodik)
                    if len(betuk) > 1 and betuk[-1] not in 'כמנפצ' and len(nb) > 1 and na in szavak_ \
                            and nb in szavak_ and (na == 'כל' or V.M.nv(elso + masodik) not in szavak_):
                        jo = (a_, b_)
                        break
                if not jo:
                    continue
                a_, b_ = jo
                kulcs = (st, tok)
                if kulcs in van or (ny,) + kulcs in latott:
                    continue
                latott.add((ny,) + kulcs)
                ki.append('\t'.join([ny, st, hely, tok, a_.replace('\u05bf', '') + '\u05be' + b_,
                                     'rafe_maradt: a két fél külön-külön szó a TAHOT-ban, egyben nem; a szöveg nem '
                                     'változott']))
    return ki


def ellentmondas_frissit(gyoker, terkep):
    """Az ellentmondas.tsv `azon` oszlopa a végleges számozásra, `allapot` és `korabbi_azon` oszloppal."""
    s = olvas_fajl(os.path.join(GY, MAPPA, 'ellentmondas.tsv')).rstrip('\n').split('\n')
    fej = s[1].split('\t')
    if 'korabbi_azon' not in fej:
        fej += ['allapot', 'korabbi_azon']
        s[2:] = [x + '\t\t' + x.split('\t')[0] for x in s[2:]]
    vissza = {r: u for u, r in terkep.items()}
    tilt = set()
    for x in tsv_fajl(os.path.join(gyoker, MAPPA, 'nyitott_cserek.tsv')):
        tilt.add(x['naplo_azon'])
    ki = [s[0], '\t'.join(fej)]
    for x in s[2:]:
        m = x.split('\t')
        d = dict(zip(fej, m))
        a = d['korabbi_azon']
        d['azon'] = vissza.get(a, '-')
        d['allapot'] = ('tiltólistás' if a in tilt else 'élő' if a in vissza else 'nyers')
        ki.append('\t'.join(d[o] for o in fej))
    with open(os.path.join(gyoker, MAPPA, 'ellentmondas.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki) + '\n')


def tsv_fajl(ut):
    s = olvas_fajl(ut).rstrip('\n').split('\n')
    s = [x for x in s if not x.startswith('#')]
    return [dict(zip(s[0].split('\t'), x.split('\t'))) for x in s[1:]]


def ell_azonok(szoveg):
    """Az ellentmondás-lista sorainak korábbi azonosítói (a régi, ill. a `korabbi_azon` oszlopos alakból)."""
    s = [x.split('\t') for x in szoveg.split('\n')[1:] if x]
    i = s[0].index('korabbi_azon') if 'korabbi_azon' in s[0] else 0
    return [(m[i], m) for m in s[1:]]


_KEZI = {}


def kezi_helyek():
    """{(strong, sorszám): [fejezet:vers]} az egyszeri beolvasztás `hivatkozas_kezi` naplósoraiból."""
    if not _KEZI:
        s = [x.rstrip('\r') for x in olvas_fajl(os.path.join(GY, 'naplok', 'BDB_BEOLVASZTAS_2026-12-22.tsv')).split('\n')
             if x and not x.startswith('#')]
        fej = s[0].split('\t')
        for x in s[1:]:
            d = dict(zip(fej, x.split('\t')))
            if d['hiba'] == 'hivatkozas_kezi' and d['javitott_alak']:
                _KEZI.setdefault((d['strong'], d['sorszam']), []).append(d['javitott_alak'].split()[-1])
    return _KEZI


_KONYV_TORZ = (('Chron', 'Chr'), ('Paslm', 'Psalm'))     # a forrás rövidítés-változatai, a kapu nem ismeri őket könyvnek


def veszit(regi, uj):
    """Igaz, ha a cserében egy szám, könyvnév vagy szó csak kiesik (nincs helyette más): az ilyen csere igazolással sem
    mehet be. A puszta írásjel, a „[…]” jel, az összeírás és a szétírás nem veszteség."""
    for a_, b_ in _KONYV_TORZ:
        regi, uj = (re.sub(r'(?<![A-Za-z])%s(?![a-z])' % a_, b_, x) for x in (regi, uj))
    regi, uj = regi.replace(POT, ' '), uj.replace(POT, ' ')

    def fogy(f):
        r, u = collections.Counter(f(regi)), collections.Counter(f(uj))
        return sum((r - u).values()) > sum((u - r).values())
    if fogy(AT.szamok):
        return True
    if not AT._TORZ_ATIRAS.search(regi) and fogy(AT.szavak):
        return True
    return fogy(AT.mssh) and fogy(lambda t: ''.join(AT.mssh(t)))


def git(ref, p):
    return subprocess.run(['git', '-C', GY, 'show', ref + ':' + p], capture_output=True, check=True).stdout.decode('utf-8')


def kulcs_of(p, sor):
    if p == EN:
        return 'strong=%s|sorszam=%s' % (sor['strong'], sor['sorszam'])
    return '|'.join('%s=%s' % (c, sor[c]) for c in HU_KULCS)


def tablak(szovegek):
    """{(tábla, kulcs): {oszlop: érték}} a két adattáblából (BDB)."""
    ki = {}
    for p in (EN, HU):
        ix, sorok = tabla(szovegek(p).split('\n'))
        for _n, m in sorok:
            d = dict(zip(ix, m))
            if p == HU and (d['szotar'] != 'BDB' or d['mezo'] != 'forditas_hu'):
                continue
            ki[(p, kulcs_of(p, d))] = d
    return ki


def naplo_sorok(szoveg):
    s = szoveg.split('\n')
    ix = s[1].split('\t')
    return [dict(zip(ix, m)) for m in (x.split('\t') for x in s[2:]) if len(m) == len(ix)]


def tsv(p):
    with open(os.path.join(GY, p), encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


RO = {'re': re, 'MAQQEF': '\u05be'}


def _rovidites_betolt():
    src = git(ALAP, 'eszkozok/bdb_rovidites.py')
    exec(src[src.index('_MQ_TA = '):src.index('def heber_sorrend_javit')], RO)


_rovidites_betolt()


def alef_sorok():
    """{(tábla, strong, szakasz): {álefes alak: darab}} a nyitott_kotesek.tsv álefes soraiból."""
    ki = collections.defaultdict(collections.Counter)
    if True:
        for x in git(KIND, MAPPA + 'nyitott_kotesek.tsv').split('\n'):
            m = x.split('\t')
            if len(m) == 6 and '(álef áll a határon)' in m[5]:
                mag = m[3].lstrip('׳').rstrip(',')
                ki[(EN if m[0] == 'en' else HU, m[1], m[2])][mag] += 1
    if sum(sum(c.values()) for c in ki.values()) != 12:
        raise SystemExit('HIBA: nem 12 álefes sor')
    return ki


# ------------------------------------------------------------------------------------------------ idézetek
class Idezo:
    def __init__(self, v):
        self.v, self.sef, self.memo = v, D.Sefaria(v.konyv), {}
        self.jegyzek = B.Jegyzek.betolt(GY)

    def szovegek(self, st):
        """[(fájl, csupasz szöveg, [(kezd, vég, kanonikus igehely)])]"""
        if st not in self.memo:
            ki = []
            for _r, (fajl, e) in sorted(self.sef.cikkek(st).items(), key=lambda x: str(x[0])):
                for s in B._szovegertekek(e, {'headword', 'definition'}):
                    t, linkek = '', []
                    for resz in re.split(r'(<a [^>]*?data-ref="[^"]+"[^>]*>.*?</a>)', s):
                        m = re.match(r'<a [^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', resz)
                        x = B._CIMKE_RX.sub('', m[2] if m else resz)
                        if m:
                            r = re.match(r'(.+?) (\d+)[:.](\d+)', m[1])
                            k = r and self.v.konyv.get(r[1].replace(' ', ''))
                            if k:
                                linkek.append((len(t), len(t) + len(x), '%s %d:%d' % (k, int(r[2]), int(r[3]))))
                        t += x
                    ki.append((fajl, t, linkek))
            self.memo[st] = ki
        return self.memo[st]

    def idezet(self, st, fajta_horgony, jo):
        """A legrövidebb (fájl, idézet), amelyre `jo(fájl, idézet, igehelyek)` igaz; a horgonyok a keresés kiindulói."""
        for k in (25, 50, 100, 200, 400, 2000):
            for fajl, t, linkek in self.szovegek(st):
                for a, z in fajta_horgony(t, linkek):
                    i, j = max(a - k, 0), min(z + k, len(t))
                    while i > 0 and not t[i - 1].isspace():
                        i -= 1
                    while j < len(t) and not t[j].isspace():
                        j += 1
                    q = ' '.join(t[i:j].split())
                    if q and ';;' not in q and '::' not in q and jo(fajl, q, [h for x, y, h in linkek if x >= i and y <= j]):
                        return fajl, q
        return None

    def sefaria_tetel(self, st, regi, uj, cella, hivek):
        """A `SEFARIA_BDB` tétel, amely a csere saját igazolása (minden új elem benne); `hivek`: az új igehelyek."""
        ujszo = set((collections.Counter(AT.szavak(uj)) - collections.Counter(AT.szavak(regi))).elements())
        ujszam = set((collections.Counter(AT.szamok(uj)) - collections.Counter(AT.szamok(regi))).elements())
        ujheb = set((collections.Counter(AT.mssh(uj)) - collections.Counter(AT.mssh(regi))).elements())

        def horgony(t, linkek):
            ki = [(a, z) for a, z, h in linkek if h in hivek]
            if not ki:
                for szam in ujszam:
                    ki += [(m.start(), m.end()) for m in re.finditer(r'(?<![\d:])%s(?![\d])' % re.escape(szam), t)]
            if not ki:
                for w in ujszo:
                    w = w.split(':')[-1] if not w.startswith('könyv:') else None
                    if w:
                        ki += [(m.start(), m.end()) for m in re.finditer(re.escape(w), t)]
            if not ki and ujheb:
                for m in re.finditer('[\u0591-\u05f4]+', t):
                    if set(AT.mssh(m[0])) & ujheb:
                        ki.append((m.start(), m.end()))
            if not ki:
                i = t.find(' '.join(uj.split()))
                if i >= 0:
                    ki.append((i, i + len(uj)))
            return ki[:12]

        def jo(fajl, q, hv):
            if hivek and not hivek & set(hv):
                return False
            return AT.igazolas_hianya(regi, uj, [(fajl, q)], cella) is None
        t = self.idezet(st, horgony, jo)
        if t and self.jegyzek.idezet_megvan('SEFARIA_BDB', *t):
            return 'SEFARIA_BDB::%s::igazol::%s' % t
        return ''

    def tahot_tetelek(self, st, regi, uj, cella, idezett, hivek_uj, hivek_regi):
        """`TAHOT` tételek az új igehelyekre (a versben a Strong áll, a régiében nem), ill. az új héber szavakra."""
        k, ki = V.strong_kulcs(st), []
        for h in sorted(hivek_uj):
            if h in self.v.vers and not gyakori(self.v, st):
                szo = [w[1] for w in self.v.vers[h] if k in w[2]]
                regiben = any(k in w[2] for r in hivek_regi if r in self.v.vers for w in self.v.vers[r])
                if szo and not regiben:
                    ki.append((h, szo[0]))
        p = self.v.proba(st, idezett, regi, uj, '', '')
        if p['eredmeny'] == 'uj' and V.valtozo(regi, uj)[1]:
            ki += p['uj']
        ki = [(tk(h), q.strip()) for h, q in ki if self.jegyzek.idezet_megvan('TAHOT', tk(h), q.strip())]
        return ['TAHOT::%s::igazol::%s' % x for x in dict.fromkeys(ki)]


def hianyzik(tetelek, regi, uj, cella):
    t = [x.split('::', 3) for x in tetelek]
    return AT.igazolas_hianya(regi, uj, [(x[1], x[3]) for x in t], cella)


def kell_igazolas(ok, regi, uj):
    return AT.ok_osztaly(ok) in AT.IGAZOLANDO or bool(AT.idegen_valtozas(regi, uj, ok))


def ok_norm(ok):
    ki = []
    for p in ok.split('+'):
        a = p.replace('azonositatlan:', '')
        ki.append(p if p in NORM_OK else a if a in NORM_OK else 'azonositatlan:' + a)
    return '+'.join(ki)


# a repóba csak rövid, bizonyító Sefaria-idézet kerülhet (a szerkesztő, 2026-12-23)
IDEZET_HATAR = 300


def hosszu_ellenorzes(sorok, hol):
    """Megáll, ha egy `SEFARIA_BDB` tétel idézete hosszabb a korlátnál; `sorok`: [(a sor neve, mezők)]."""
    for nev, mezok_ in sorok:
        for x in mezok_:
            for t in str(x).split(' ;; '):
                i = t.find('SEFARIA_BDB::')
                if i >= 0:
                    q = t[i:].split('::', 3)[-1]
                    if len(q) > IDEZET_HATAR:
                        raise SystemExit('HIBA: %s: %s: a Sefaria-idézet %d karakter (legfeljebb %d)'
                                         % (hol, nev, len(q), IDEZET_HATAR))


def rovidit(idezo, tetelek, regi, uj, cella):
    """A korlátnál hosszabb `SEFARIA_BDB` idézetek helyett ugyanabból a szövegből vett rövid darabok: annyi és akkora, hogy
    a csere új elemei továbbra is mind igazoltak legyenek. Ha nem sikerül, a lista változatlan (az író megáll rajta)."""
    if not any(t.startswith('SEFARIA_BDB::') and len(t.split('::', 3)[-1]) > IDEZET_HATAR for t in tetelek):
        return tetelek
    ki = [t for t in tetelek if not (t.startswith('SEFARIA_BDB::') and len(t.split('::', 3)[-1]) > IDEZET_HATAR)]
    jo = lambda l: hianyzik([x for x in l if x.startswith(('TAHOT::', 'SEFARIA_BDB::'))] or [], regi, uj, cella) is None
    for t in tetelek:
        if t in ki:
            continue
        _n, fajl, itelet, q = t.split('::', 3)
        sz = q.split()
        tet = lambda a, b: 'SEFARIA_BDB::%s::%s::%s' % (fajl, itelet, ' '.join(sz[a:b]))
        uj_elem = set()
        for f in (AT.szamok, AT.szavak, AT.mssh):
            uj_elem |= {(f.__name__, x) for x in collections.Counter(f(uj)) - collections.Counter(f(regi))}
        fed_ = lambda a, b: {e for f in (AT.szamok, AT.szavak, AT.mssh) for x in f(' '.join(sz[a:b]))
                             for e in [(f.__name__, x)] if e in uj_elem}
        ablakok = []
        for a in range(len(sz)):
            b = a
            while b < len(sz) and len(' '.join(sz[a:b + 1])) <= IDEZET_HATAR:
                b += 1
            ablakok.append((a, b))
        szomszed = set(cella.split())
        maradek = set(uj_elem)
        valasztott = []
        while ablakok and len(valasztott) < 12 and not jo(ki + [tet(*x) for x in valasztott]):
            a, b = max(ablakok, key=lambda x: (len(fed_(*x) & maradek), len(szomszed & set(sz[x[0]:x[1]]))))
            if uj_elem and not fed_(a, b) & maradek:
                break
            maradek -= fed_(a, b)
            valasztott.append((a, b))
            ablakok.remove((a, b))
        # a darabok szűkítése a szükséges mennyiségre
        for n in range(len(valasztott)):
            a, b = valasztott[n]
            for irany in (0, 1):
                while b - a > 4:
                    a2, b2 = (a + 1, b) if irany == 0 else (a, b - 1)
                    uj_v = valasztott[:n] + [(a2, b2)] + valasztott[n + 1:]
                    if not jo(ki + [tet(*x) for x in uj_v]):
                        break
                    a, b, valasztott = a2, b2, uj_v
        if not jo(ki + [tet(*x) for x in valasztott]) or not all(
                idezo.jegyzek.idezet_megvan('SEFARIA_BDB', fajl, ' '.join(sz[a:b])) for a, b in valasztott):
            return tetelek
        ki += [tet(*x) for x in valasztott]
    return ki


# „[…]” jel a nyelvnév után, az üres zárójel előtt (a kapitány, 2026-12-23): 5 helyen a kiesés igazolt, a jel helye
# pontatlan; 9 helyen nem igazolt (nincs Sefaria-szócikk, a D79 alapján marad)
JEL_PONTATLAN = {('H5110', '2'): 'a zárójel után („() […]”)', ('H5123', '2'): 'a zárójel után („() […]”)',
                 ('H5564', '2'): 'a zárójel után („() […]”)', ('H5710', '2'): 'a zárójel után („() […]”)',
                 ('H5973', '31'): 'a zárójelben („([…])”)'}
JEL_IGAZOLATLAN = [('H3341', '9'), ('H4493', '3'), ('H4690', '3'), ('H4726', '11'), ('H5106', '2'), ('H7450', '2'),
                   ('H7557', '4'), ('H7874', '5'), ('H7951', '2')]
JEL_NYITVA = list(JEL_PONTATLAN) + JEL_IGAZOLATLAN


def jel_indok(kulcs):
    if kulcs in JEL_PONTATLAN:
        return 'a kiesés igazolt, a jel helye pontatlan: a szó %s esett ki; nyitva, KI23.5' % JEL_PONTATLAN[kulcs]
    return 'NEM IGAZOLT: nincs Sefaria-szócikk, a D79 alapján marad; nem számít a jó sorok közé; nyitva, KI23.5'


# ------------------------------------------------------------------------------------------------ magyar jel
NYELV = {'arabic': 'arab', 'ethiopic': 'etióp', 'syriac': 'szír'}


def horgony_jelek(t):
    """A két nyelvben közös jelek: héber szó, szám, idegen írás, sziglum (nagybetűs latin)."""
    return [('h', D.mh(m['heb'])) if m['heb'] else ('n', m['num']) if m['num'] else ('f', D.irott(m['f'])) if m['f']
            else ('w', m['w']) for m in J.TOK.finditer(t)
            if m['num'] or m['f'] or (m['heb'] and D.mh(m['heb'])) or (m['w'] and m['w'][0].isupper())]


def magyar_jel(hu, en, q):
    """A `hu` cella azon „[…]” helye, amely az `en[q:q+3]` jel párja: (pozíció, pontszám) vagy None."""
    elott = J.jelek(en[max(q - 60, 0):q].split(POT)[-1], {})
    nyelv = next((NYELV[x[0]] for x in reversed(elott) if x[0] in NYELV), None)
    a, b = horgony_jelek(en[max(q - 90, 0):q]), horgony_jelek(en[q + 3:q + 93])
    ki = []
    for m in re.finditer(re.escape(POT), hu):
        h = m.start()
        x, y = horgony_jelek(hu[max(h - 90, 0):h]), horgony_jelek(hu[h + 3:h + 93])
        p = sum((collections.Counter(a[-4:]) & collections.Counter(x[-5:])).values()) \
            + sum((collections.Counter(b[:4]) & collections.Counter(y[:5])).values())
        if a[-1:] == x[-1:] and a:
            p += 2
        if b[:1] == y[:1] and b:
            p += 2
        if nyelv and nyelv in hu[max(h - 25, 0):h].lower():
            p += 3
        elif nyelv:
            p -= 3
        ki.append((p, h))
    ki.sort(reverse=True)
    if not ki or ki[0][0] < 6 or (len(ki) > 1 and ki[1][0] == ki[0][0]):
        return None
    return ki[0][1], ki[0][0]


# a magyar „[…]” jel marad: az angol pár nem folyamatos Sefaria-szöveg miatt kivétel (a kapitány, 2026-12-23)
JEL_MARAD = {'H1558', 'H1639', 'H4985', 'H7531', 'H7549', 'H8288'}    # H1639: maga a Sefaria-idézet is szóhiányos
JEL_HAMIS = {'H2498', 'H5471', 'H5953', 'H7139'}
RONTOTT_LANC = ('bdb_pr-27726', 'bdb_pr-48800')    # H6285 sz5 angol, magyar


def folyamatos_idezet(idezo, fajl, q):
    """A leghosszabb, idegen (nem latin, nem héber) írás és „[…]” nélküli darab, amelyben a nyelvnév áll (a kapu kéri)."""
    darabok, d = [], ''
    for c in q:
        if unicodedata.category(c)[0] == 'L' and unicodedata.category(c) != 'Lm' \
                and not unicodedata.name(c, '').startswith(('LATIN', 'HEBREW')):
            darabok.append(d)
            d = ''
        else:
            d += c
    darabok.append(d)
    jo = [x.strip() for x in darabok if re.search('Arabic|Syriac|Ethiopic|Aramaic', x) and POT not in x]
    if not jo:
        return ''
    x = max(jo, key=len)
    return x if idezo.jegyzek.idezet_megvan('SEFARIA_BDB', fajl, x) else ''


# ------------------------------------------------------------------------------------------------ lista
def lista():
    v = V.Versek()
    idezo = Idezo(v)
    regi_np = {r['azon']: r for r in naplo_sorok(git(ELOTTE, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    mai_np = {r['azon']: r for r in naplo_sorok(git(KIND, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    nyers = tablak(lambda p: git(ALAP, p))
    mai = tablak(lambda p: git(BEIR_KIND, p))
    jelolt_t = tablak(lambda p: git(ELOTTE, p))
    elozo = {(c_t, c_k): l for c_t, c_k, l in json.loads(git(ELOZO, ADAT))['vegso']}

    cellak = collections.defaultdict(list)                   # (tábla, kulcs) -> azonok, pozíció szerint
    rp = {}
    for a, r in regi_np.items():
        cellak[(r['tabla'], r['kulcs'])].append(a)
    for c, azonok in cellak.items():
        azonok.sort(key=lambda a: int(regi_np[a]['pozicio']))
        e = 0
        for a in azonok:
            r = regi_np[a]
            rp[a] = int(r['pozicio']) - e
            e += len(r['uj']) - len(r['regi'])
            if nyers[c][MEZO[c[0]]][rp[a]:rp[a] + len(r['regi'])] != r['regi']:
                raise SystemExit('HIBA: nyers pozíció: %s' % a)

    # a mai állapot mint döntés
    mai_uj = {a: mai_np[a]['uj'] if a in mai_np else None for a in regi_np}
    dontes = dict(mai_uj)
    ok_miert = {a: 'mai' for a in regi_np}

    A = {x['azon']: x for x in tsv(MAPPA + 'atolvasas.tsv')}
    ig_of = {}
    for x in A.values():
        for a in x['naplo_azonok'].split(';'):
            ig_of[a] = x
            if x['forras'] == 'visszaallitott':
                dontes[a] = regi_np[a]['uj'] if x['dontes'] == 'javitott' else None
                ok_miert[a] = 'átolvasás %s' % x['azon']
            elif x['dontes'] == 'nyers':
                dontes[a] = None
                ok_miert[a] = 'átolvasás %s: %s' % (x['azon'], x['eredmeny'])

    # jelek
    jel = tsv(MAPPA + 'jel_igen_eset.tsv')
    kivetel = {}                                             # azon -> ok
    jel_vissza = []
    for x in jel:
        a = x['naplo_azon']
        k = (x['strong'], x['szakasz'])
        if a in VAK5:
            kivetel[a] = 'a vak mintában hamis jel'
        elif a in SZERKEZETI4:
            kivetel[a] = 'azonos szerkezetű hely („above” / „Schw”): nincs kiesett szó'
        elif x['csoport'] == '2':
            if k in JEL17:
                r = regi_np[a]
                c = (r['tabla'], r['kulcs'])
                en = jelolt_t[c]['szoveg']
                p = int(r['pozicio'])
                q_ = x['sefaria_idezet']
                jk = J.jelek(q_, v.konyv)
                van = False
                for m_ in re.finditer(re.escape(POT), r['uj']):
                    q = p + m_.start()
                    elott = J.jelek(en[max(q - 60, 0):q], v.konyv)[-1:]
                    van = van or any(y[3] == 'f' for i, z in enumerate(jk) if elott and J.illik(z, elott[0])
                                     for y in jk[i + 1:i + 6])
                if not van:
                    kivetel[a] = '2. csoport, a 17 között: az idézetben 5 szón belül nincs idegen írás'
                    print('  17-ből kimarad:', a, k, q_)
                else:
                    jel_vissza.append(a)
            else:
                kivetel[a] = '2. csoport: a Sefaria folyamatos szöveget ír'
        else:
            jel_vissza.append(a)
    talalt17 = {(x['strong'], x['szakasz']) for x in jel if x['csoport'] == '2'} & JEL17
    if talalt17 != JEL17:
        print('  a 17 közül nincs a 2. csoportban:', sorted(JEL17 - talalt17))
    jel_x = {x['naplo_azon']: x for x in jel}
    hamis = []
    for a in sorted(kivetel):
        f_, q_ = kivetel_idezet(a, jel_x.get(a, {}))
        if a in HAMIS_OK or not q_ or not idezo.jegyzek.idezet_megvan('SEFARIA_BDB', f_, q_):
            r_ = regi_np[a]
            k_ = dict(z.split('=') for z in r_['kulcs'].split('|'))
            hamis.append([k_['strong'], k_.get('sorszam', ''), '%s; a jel visszakerült (%s, kivétel volt: %s)'
                          % (HAMIS_OK.get(a, 'nincs szó szerinti Sefaria-idézet'), a, kivetel.pop(a))])
            jel_vissza.append(a)
    V.tsv_ir('valoszinu_hamis_jel.tsv', 'Valószínűleg hamis „[…]” jelek, amelyek folyamatos Sefaria-hely híján '
             'mégis bekerültek (F241-KI23.9).', ['strong', 'szakasz', 'ok'], hamis)
    for a in jel_vissza:
        dontes[a], ok_miert[a] = regi_np[a]['uj'], 'jel vissza'
    for a in kivetel:
        dontes[a], ok_miert[a] = None, 'jel kivétel'

    # vak minták rontott cseréi (31 + 4) és a H4828 / H1928 / H1909 párok
    with open(os.path.join(GY, MAPPA, 'vak/rontott.tsv'), encoding='utf-8') as f:
        rontott = {x.split('\t')[1] for x in f.read().split('\n')[1:] if x}
    uk = {x['vak_azon']: x for x in tsv(MAPPA + 'vak/utana_kulcs.tsv')}
    uj4 = {uk[x['vak_azon']]['naplo_azon'] for x in tsv(MAPPA + 'vak/utana_itelet.tsv')
           if x['jobb'] == uk[x['vak_azon']]['regi_betuje']}
    if len(rontott) != 31 or len(uj4) != 4:
        raise SystemExit('HIBA: rontott %d + %d' % (len(rontott), len(uj4)))
    par = {'bdb_pr-06880', 'bdb_pr-06882', 'bdb_pr-06813', 'bdb_pr-58055', 'bdb_pr-58056', 'bdb_pr-58776'}
    for a in list(uj4):
        r = regi_np[a]
        st = re.search(r'strong=([^|]+)', r['kulcs'])[1]
        par |= {b for b, s in regi_np.items() if (s['regi'], s['uj']) == (r['regi'], r['uj'])
                and re.search(r'strong=%s(\||$)' % st, s['kulcs'])}
    rontott_mind = rontott | uj4 | par
    for a in rontott_mind:
        if a in ig_of and A and (ig_of[a]['forras'] == 'megmaradt' or ig_of[a]['dontes'] == 'nyers'
                                 or a in (uj4 | par)):
            pass
        if a in ig_of and ig_of[a]['dontes'] == 'javitott' and dontes[a] is not None:
            print('  rontott, de az átolvasás javítottat ír:', a, ig_of[a]['azon'])
        dontes[a], ok_miert[a] = None, 'a vak mintában rontott'

    # saját igazolás híján nyersre (a #1456 eszközének próbájából)
    forced = {}
    if os.path.exists(os.path.join(GY, FORCED)):
        forced = {x['naplo_azon']: x['ok'] for x in tsv(FORCED)}
    for a in forced:
        dontes[a], ok_miert[a] = None, 'saját igazolás nélkül'

    # a mi láncunk rontása (H6285 sz5, a kapitány, 2026-12-23): a szórendcsere elvetve, a lánc előtti alak marad
    for a in RONTOTT_LANC:
        dontes[a] = None
        ok_miert[a] = ('a mi láncunk rontása: a helyes rend a „פ׳ קֵדְמָה” (Sefaria ugyanott: Ex 27:13; 2Móz 27:13 „לִפְאַת '
                       'קֵדְמָה”); a lánc előtti alak marad')

    # harmadik alak
    atvitt = {}                                              # (tábla, kulcs) -> [(rs, re, új, adat)]
    harmadik, elbukott = [], []
    tetelek_h = []
    for ig, v_ in HARMADIK.items():
        x = A.get(ig) or A.get(ig + '/1')
        if x and x['dontes'] != 'javitott':
            tetelek_h.append((x['azon'], x, v_))
    for ig, cel_ in HARMADIK_IGE.items():
        x = A[ig]
        h = re.search(r'V:((?:[1-5])?[^\W\d_]+ \d+:\d+)', x['tanu'])
        tetelek_h.append((ig, x, (None, None, None, h[1] if h else cel_, cel_)))
    x = next(y for y in A.values() if y['azon'] == 'me-083/2')
    for az_ in ('me-083/2', 'me-083/4'):
        tetelek_h.append((az_, A[az_], (0, 0, 'הִשָּׁמֵר', 'Péld 6:24', 'השמר')))
    gyakori_miatt = []
    for ig, x, (elott, utan, uj, vers, elem) in tetelek_h:
        for a in x['naplo_azonok'].split(';'):
            r = regi_np[a]
            c = (r['tabla'], r['kulcs'])
            t = nyers[c][MEZO[c[0]]]
            st = re.search(r'strong=([^|]+)', r['kulcs'])[1]
            mondat = ''
            if (elott is None or re.match(r'.+ \d+:\d+$', elem)) and gyakori(v, st):
                # gyakori szócikkszó: csak az átolvasásban idézett, legalább kétszavas versrészlet számít
                mondat = versreszlet(v, x, vers, V.strong_kulcs(st))
                if not mondat:
                    gyakori_miatt.append((ig, a, st, elem))
                    continue
            if elott is None:
                cs_ = igehely_csere(v, t, rp[a], len(r['regi']), elem, c[0])
                if not cs_:
                    elbukott.append((ig, a, elem, 'a nyers cellában nincs igehely a helyen', ''))
                    continue
                rs, re_, uj = cs_
            else:
                rs, re_ = rp[a], rp[a] + len(r['regi'])
                for _ in range(elott):
                    rs = t.rfind(' ', 0, max(rs - 1, 0)) + 1
                for _ in range(utan):
                    m = re.compile(r'\s*\S+').match(t, re_)
                    re_ = m.end() if m else re_
            seg = t[rs:re_]
            cella = t[:rs] + uj + t[re_:]
            igehely = re.match(r'.+ (\d+):(\d+)$', elem)
            k = V.strong_kulcs(st)
            jelolt = ''
            tahot, sef = '', ''
            if vers in v.vers:
                if igehely:
                    szo = [w[1] for w in v.vers[vers] if k in w[2]]
                    lemma = v.lemma.get(k) or ''                       # a szócikk ragozott alakja
                    tahot = mondat or (szo[0] if szo else '') or versreszlet(v, x, vers, k) or (
                        next((w[1] for w in v.vers[vers] if len(lemma) >= 3 and lemma in w[0]), ''))
                    cv = '%s:%s' % (igehely[1], igehely[2])

                    def horgony(t_, linkek, cel=elem):
                        return [(a_, z) for a_, z, h in linkek if h == cel]
                    # „ugyanott”: az újraítélt soroknál az idézetben a hely valamelyik szomszéd igehelye vagy héber szava is áll
                    szomszed = {h_ for _p, h_ in v.hivek(t[max(rs - 120, 0):re_ + 120])} - {elem}
                    heb_ = {y for y in AT.mssh(t[max(rs - 80, 0):re_ + 80]) if len(y) > 2}
                    kell_sz = '/' in ig
                    q = idezo.idezet(st, horgony, lambda f, q_, hv, cel=elem, szomszed=szomszed, heb_=heb_, kell_sz=kell_sz:
                                     cel in hv and igehely[2] in re.findall(r'\d+', q_)
                                     and (not kell_sz or bool(szomszed & set(hv)) or bool(heb_ & set(AT.mssh(q_)))))
                    sef = q
                else:
                    minta = V.szavak(elem.replace('־', ' '))
                    w = v.vers[vers]
                    for i in range(len(w) - len(minta) + 1):
                        if all(y[0].endswith(b) or y[0] == b for y, (b, _r) in zip(w[i:], minta)):
                            tahot = ''.join(y[1] for y in w[i:i + len(minta)])
                            break
                    kell = [b for b, _r in minta]

                    def horgony(t_, linkek, kell=kell):
                        return [(m.start(), m.end()) for m in re.finditer('[\u0591-\u05f4]+', t_)
                                if any(y.endswith(kell[0]) for y in AT.mssh(m[0]))]

                    def jo(f, q_, hv, kell=kell, t=t, rs=rs, re_=re_):
                        szavai = AT.mssh(q_)
                        if not all(any(y.endswith(b) for y in szavai) for b in kell):
                            return False
                        kornyezet = set(AT.mssh(t[max(rs - 120, 0):rs] + ' ' + t[re_:re_ + 120])) - set(kell)
                        szam = set(re.findall(r'\d+:\d+', t[max(rs - 80, 0):re_ + 80]))
                        return bool({y for y in kornyezet if len(y) > 2} & set(szavai) or szam & set(AT.szamok(q_)))
                    sef = idezo.idezet(st, horgony, jo)
            if not sef and not ig.startswith('me-083'):   # az átolvasásban idézett Sefaria-részlet, ha minden új elem benne
                f_ = re.search(r'S:([0-9a-f]+\.json)', x['tanu'])
                q_ = next((' '.join(r_[2:].split()).strip('„” ') for r_ in x['idezet'].split(' | ')
                           if r_.startswith('S:')), ' '.join(x['idezet'].split(' | ')[0].split()))
                q_ = q_.replace('címszó:', '').strip()
                van_ = (igehely[2] in re.findall(r'\d+', q_)) if igehely else all(
                    any(y.endswith(b) for y in AT.mssh(q_) + AT.mssh(q_.replace('(', '').replace(')', '')))
                    for b, _r in V.szavak(elem.replace('־', ' ')))
                if f_ and van_ and ';;' not in q_ and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', f_[1], q_):
                    sef = (f_[1], q_)
            if ig.startswith('me-083'):            # a harmadik alak verse nincs megnevezve: a szakasz idézett versei
                for h_ in [y for _p, y in v.hivek(nyers[c][MEZO[c[0]]])] :
                    if h_ in v.vers and any(w_[0] == elem and V.strong_kulcs(st) in w_[2] for w_ in v.vers[h_]):
                        vers, tahot = h_, next(w_[1] for w_ in v.vers[h_] if w_[0] == elem)
                        break
                else:
                    tahot = ''
            if tahot and sef and idezo.jegyzek.idezet_megvan('TAHOT', tk(vers), tahot.strip()) \
                    and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', *sef):
                tanuk = 'TAHOT::%s::igazol::%s ;; SEFARIA_BDB::%s::igazol::%s' % ((tk(vers), tahot.strip()) + sef)
                atvitt.setdefault(c, []).append((rs, re_, uj if seg != uj else seg, dict(
                    azon=a, tanuk=tanuk, ig=ig, rejected=r['uj'])))
                dontes[a], ok_miert[a] = None, 'harmadik alak'
                harmadik.append((ig, a, seg, uj))
            else:
                elbukott.append((ig, a, uj, 'vers: %s' % ('igen' if tahot else 'nem'),
                                 'Sefaria: %s' % ('igen' if sef else 'nem')))
    print('gyakori szó miatt elvetett harmadik alak:', gyakori_miatt)
    # H5307 sz4: a Sefaria a teljes helyes sort adja („Ez 27:27 …; Je 25:27; 8:4”), az idézett versekkel két tanús
    for p_, regi_s, uj_s in (
            (EN, 'יַמִּים בְּלֵב Ezekiel 25:27; opposed to קוּם 8:4',
             'בְּלֵב יַמִּים Ezekiel 27:27 (of Tyrian people); abs. 2Sam 4:4; Gen 14:10; Jer 25:27; opposed to קוּם Jer 8:4'),
            (HU, None, None)):
        kulcs_ = ('strong=H5307|sorszam=4' if p_ == EN else
                  next(k for (t_, k), h in nyers.items() if t_ == HU and h['strong'] == 'H5307' and h['jelentes_szam'] == 'sz4'))
        c = (p_, kulcs_)
        t = nyers[c][MEZO[p_]]
        if p_ == HU:
            m_ = re.search(r'\S+ \S+ (?:Ezekiel|Ez|Ezék\.?|Jer) 25:27; szemben קוּם-val 8:4', t)
            regi_s = m_[0] if m_ else None
            uj_s = ('בְּלֵב יַמִּים Ez 27:27 (a tírusziakról); önállóan 2Sám 4:4; 1Móz 14:10; Jer 25:27; szemben קוּם-val '
                    'Jer 8:4')
        if not regi_s or t.count(regi_s) != 1:
            raise SystemExit('HIBA: H5307 sz4 %s: a sor nincs meg' % p_)
        i = t.index(regi_s)
        tanuk_ = []
        for h_ in ('Ez 27:27', '2Sám 4:4', '1Móz 14:10', 'Jer 25:27', 'Jer 8:4'):
            q_ = next((w_[1] for w_ in v.vers[h_] if 5307 in w_[2]), None)
            if not q_ or not idezo.jegyzek.idezet_megvan('TAHOT', h_, q_.strip()):
                raise SystemExit('HIBA: H5307: %s: nincs tanú' % h_)
            tanuk_.append('TAHOT::%s::igazol::%s' % (h_, q_.strip()))
        sef_ = idezo.idezet('H5307', lambda t_, l_: [(m.start(), m.end()) for m in re.finditer('27:27', t_)],
                            lambda f, q_, hv: 'Ez 27:27' in hv and 'Jer 25:27' in hv and 'Jer 8:4' in hv)
        if not sef_ or not idezo.jegyzek.idezet_megvan('SEFARIA_BDB', *sef_):
            raise SystemExit('HIBA: H5307: nincs Sefaria-idézet')
        tanuk_.append('SEFARIA_BDB::%s::igazol::%s' % sef_)
        atvitt.setdefault(c, []).append((i, i + len(regi_s), uj_s, dict(
            azon='h5307:%s' % ('en' if p_ == EN else 'hu'), tanuk=' ;; '.join(tanuk_), ig='ig-044',
            rejected='a kiesett „27:27 …; Je” darab nélküli sor')))

    # a többi harmadik alak (nincs mindkét tanú, vagy nem egyértelmű): nyers, nyitott listában a javasolt alakkal
    javasolt = {}
    for ig, x in A.items():
        if 'harmadik' in x['megjegyzes']:
            for a in x['naplo_azonok'].split(';'):
                javasolt[a] = (x['megjegyzes'], x['idezet'])
    harm_ok = {h[1] for h in harmadik}

    # magyar jelek ki (a kivételek párja)
    magyar_ki, magyar_nincs, mar = [], [], set()
    magyar_nyers = []
    for a, ok in kivetel.items():
        r = regi_np[a]
        c = (r['tabla'], r['kulcs'])
        en = jelolt_t[c]['szoveg']
        st, sz = (z.split('=')[1] for z in c[1].split('|'))
        for q, (d, h) in [(int(r['pozicio']) + m_.start(), dh) for m_ in re.finditer(re.escape(POT), r['uj'])
                          for dh in nyers.items()]:
            if d[0] != HU or h['strong'] != st or h['jelentes_szam'] not in ('sz' + sz, 'teljes'):
                continue
            t = h['forditas_hu']
            m = magyar_jel(t, en, q) if POT in t else None
            if a in MAGYAR_KEZI and POT in t:
                i_ = t.find(MAGYAR_KEZI[a] + POT)
                m = (i_ + len(MAGYAR_KEZI[a]), 99) if i_ >= 0 else m
            if m is None:
                magyar_nincs.append((a, st, sz, h['jelentes_szam'], POT in t))
                continue
            i = m[0]
            if (d, i) in mar:
                continue
            mar.add((d, i))
            rs, re_ = (i - 1, i + 3) if t[i - 1:i] == ' ' else (i, i + 4 if t[i + 3:i + 4] == ' ' else i + 3)
            # a csere nem üres régi és új résszel: az előtte álló szóval
            rs = t.rfind(' ', 0, rs) + 1
            uj = (t[rs:i].rstrip() if t[i - 1:i] == ' ' else t[rs:i]) + t[i + 3:re_]
            q_ = ''.join(kivetel_idezet(a, jel_x.get(a, {}))[1].split())
            elott = re.search(r'(\S+) ?$', t[:i])
            utan = re.match(r' ?(\S+)', t[i + 3:])
            jeloltek = []
            if elott:
                jeloltek.append((elott.start(1), i + 3, t[elott.start(1):i].rstrip()))
            if utan:
                jeloltek.append((i, i + 3 + utan.end(), t[i + 3:i + 3 + utan.end()].lstrip()))
            jo_ = False
            for rs_, re2, uj_ in jeloltek:
                if len(uj_) >= 2 and ''.join(uj_.split()) in q_:
                    if rs_ == i and t[i - 1:i] == ' ':
                        rs_, uj_ = i - 1, ' ' + uj_
                    rs, re_, uj = rs_, re2, uj_
                    jo_ = True
                    break
            eng_ = ''
            st_ = c[1].split('|')[0].split('=')[1]
            if not jo_ and st_ not in JEL_MARAD and elott:
                eng_ = 'jel_hamis' if st_ in JEL_HAMIS else 'jel_folyamatos'
                rs, re_, uj = jeloltek[0]
                jo_ = True
            if not jo_:
                # a kapu a törlést csak a teljes új alakot adó idézettel fogadja el; magyar szöveghez ilyen nincs:
                # a jel a magyarban marad (nyers), a hely név szerint nyitva
                q_ = t.rfind(' ', 0, max(i - 1, 0)) + 1
                magyar_nyers.append([st_, d[1].split('jelentes_szam=')[1].split('|')[0], t[q_:i + 3],
                                     t[q_:i].rstrip(), a, ok])
                continue
            magyar_ki.append((d, rs, re_, uj, a, ok, t[max(i - 50, 0):i + 40], eng_))
    for d, rs, re_, uj, a, ok, idez, eng_ in magyar_ki:
        meta_ = dict(azon='jel:' + a, tanuk='', ig='', magyar_jel=ok)
        if eng_:
            meta_['engedely'] = eng_
        atvitt.setdefault(d, []).append((rs, re_, uj, meta_))

    # a 12 álefes kötés (1cf70d523 nyersre állította): a kötőjeles alak marad (a szerkesztő, 2026-12-23)
    alef = alef_sorok()
    for (p_, st, sz), magok in alef.items():
        c = (p_, ('strong=%s|sorszam=%s' % (st, sz)) if p_ == EN else
             next(k for (t_, k), h in nyers.items() if t_ == HU and h['strong'] == st and h['jelentes_szam'] == sz))
        t = nyers[c][MEZO[c[0]]]
        for mag, db in magok.items():
            helyek = [m.start() for m in re.finditer(re.escape(mag), t)]
            if len(helyek) != db:
                raise SystemExit('HIBA: %s %s: %d álefes hely, %d várt' % (st, mag, len(helyek), db))
            for i in helyek:
                uj = RO['maqqef_alef_javit'](mag)
                if uj == mag or uj.count('\u05be') != 1:
                    raise SystemExit('HIBA: maqqef_alef_javit: %s' % mag)
                atvitt.setdefault(c, []).append((i, i + len(mag), uj, dict(
                    azon='alef:%s:%s:%s:%d' % (p_ == EN and 'en' or 'hu', st, sz, i), tanuk='', ig='')))

    # H0108 sz4: a nyers TSV-ben „1Arabic” állt, ezért a szabály eddig nem látta a kiesést (F240 L8-D1)
    for p_, kulcs_, nev_ in ((EN, 'strong=H0108|sorszam=4', 'Arabic'),
                             (HU, next(k for (t_, k), h in nyers.items() if t_ == HU and h['strong'] == 'H0108'
                                       and h['jelentes_szam'] == 'sz4'), 'arab')):
        c = (p_, kulcs_)
        t = nyers[c][MEZO[p_]]
        helyek = [m.start() for m in re.finditer(r'%s(?= \w)' % nev_, t)]
        if len(helyek) != 1:
            raise SystemExit('HIBA: H0108: %d hely' % len(helyek))
        i = helyek[0]
        atvitt.setdefault(c, []).append((i, i + len(nev_), nev_ + ' ' + POT, dict(
            azon='l8:%s:H0108' % ('en' if p_ == EN else 'hu'), tanuk='', ig='')))

    # a saját idézet nélkül nyersre állított idegen szó helye nem maradhat jelöletlen: a jel áll a helyén
    for a in forced:
        r = regi_np[a]
        if r['tabla'] != EN or not re.search('[\u0600-\u08ff\u1200-\u139f]', r['uj']) or POT in r['uj']:
            continue
        c = (r['tabla'], r['kulcs'])
        atvitt.setdefault(c, []).append((rp[a], rp[a] + len(r['regi']), r['regi'] + ' ' + POT, dict(
            azon='l8:en:' + a, tanuk='', ig='')))

    # az angol–magyar pár egyeztetése (par_egyeztetes.py): a két tanús igehely a másik nyelvbe is
    extra, par_kimaradt = {}, []
    if os.path.exists(os.path.join(GY, MAPPA, 'listak/par_potlas.tsv')):
        for n_, x in enumerate(tsv(MAPPA + 'listak/par_potlas.tsv')):
            c, rs, re_ = (x['cel_tabla'], x['cel_kulcs']), int(x['rs']), int(x['re'])
            if x['forras_azon'] in forced and x['elvett'] != 'kezi':
                continue
            if nyers[c][MEZO[c[0]]][rs:re_] != x['regi']:
                raise SystemExit('HIBA: par_potlas: %s' % x)
            t = nyers[c][MEZO[c[0]]]
            regi_, uj_ = x['regi'], x['uj']
            tanuk_ = x['tanuk']
            if c == (EN, 'strong=H2450|sorszam=4') and regi_ == 'Judg 16:19':
                # a nyomtatott alak „judges 16:19” („heads of tribes Dt 1:13, 15, judges 16:19”): a „judges” szó volt
                # könyvnévként félreolvasva; a vers (5Móz 16:19) a szócikk szavát tartalmazza
                uj_ = 'judges 16:19'
                q_ = next(w_[1] for w_ in v.vers['5Móz 16:19'] if 2450 in w_[2]).strip()
                s_ = ('5f26ec36b01f171fe7cf21fac9c47848.json', 'heads of tribes Dt 1:13, 15, judges 16:19')
                if not (idezo.jegyzek.idezet_megvan('TAHOT', '5Móz 16:19', q_)
                        and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', *s_)):
                    raise SystemExit('HIBA: H2450: nincs tanú')
                tanuk_ = 'TAHOT::5Móz 16:19::igazol::%s ;; SEFARIA_BDB::%s::igazol::%s' % ((q_,) + s_)
                x = dict(x, uj=uj_, tanuk=tanuk_)
            # ha a helyen már áll csere (átvitt vagy megtartott sor), az igehely annak az új szövegében íródik át
            atv = [i for i, y in enumerate(atvitt.get(c, [])) if y[0] < re_ and rs < y[1]]
            sajat = [a_ for a_ in cellak.get(c, []) if dontes[a_] is not None and dontes[a_] != regi_np[a_]['regi']
                     and rp[a_] < re_ and rs < rp[a_] + len(regi_np[a_]['regi'])]
            if len(atv) + len(sajat) == 1:
                if atv:
                    y0, y1, yuj, meta = atvitt[c][atv[0]]
                else:
                    y0, y1, yuj, meta = rp[sajat[0]], rp[sajat[0]] + len(regi_np[sajat[0]]['regi']), dontes[sajat[0]], None
                a0, z0 = min(rs, y0), max(re_, y1)
                seg = par_alkalmaz(t[a0:y0] + yuj + t[y1:z0], regi_, uj_)
                if seg is None:
                    par_kimaradt.append((x['forras_azon'], c[1], regi_, uj_))
                    continue
                if atv:
                    atvitt[c][atv[0]] = (a0, z0, seg, meta)
                elif (a0, z0) == (y0, y1):
                    dontes[sajat[0]] = seg
                    extra[sajat[0]] = x['tanuk']
                else:
                    atvitt.setdefault(c, []).append((a0, z0, seg, dict(
                        azon='par:%d:%s' % (n_, x['forras_azon']), tanuk=x['tanuk'], ig='par', rejected=x['elvett'])))
                continue
            if atv or sajat:
                par_kimaradt.append((x['forras_azon'], c[1], regi_, uj_))
                continue
            atvitt.setdefault(c, []).append((rs, re_, x['uj'], dict(
                azon='par:%d:%s' % (n_, x['forras_azon']), tanuk=x['tanuk'], ig='par', rejected=x['elvett'])))

    # a végleges csereintervallumok a nyers cellákon
    vegso = {}                                               # cella -> [(rs, re, új, meta)]
    for c in set(cellak) | set(atvitt):
        t = nyers[c][MEZO[c[0]]]
        lista_ = [(rp[a], rp[a] + len(regi_np[a]['regi']), dontes[a], dict(azon=a, extra=extra.get(a, '')))
                  for a in cellak.get(c, [])
                  if dontes[a] is not None and dontes[a] != regi_np[a]['regi']]
        for rs, re_, uj, meta in atvitt.get(c, []):
            bent = [x for x in lista_ if x[0] < re_ and rs < x[1]]
            if bent:                                          # átfedés: egy cserévé
                a_, z_ = min([rs] + [x[0] for x in bent]), max([re_] + [x[1] for x in bent])
                s = t[a_:rs] + uj + t[re_:z_]
                for x in sorted(bent, reverse=True):
                    if x[1] <= rs:
                        s = s[:x[0] - a_] + x[2] + s[x[1] - a_:]
                    elif x[0] >= re_:
                        d_ = len(uj) - (re_ - rs)
                        s = s[:x[0] - a_ + d_] + x[2] + s[x[1] - a_ + d_:]
                    else:
                        print('  átfedés (a harmadik alak / jel felülírja):', meta.get('azon'), x[3]['azon'])
                        meta.setdefault('elnyelt', []).append(x[3]['azon'])
                    lista_.remove(x)
                meta['osszevont'] = [x[3]['azon'] for x in bent]
                rs, re_, uj = a_, z_, s
            lista_.append((rs, re_, uj, meta))
        lista_.sort(key=lambda x: x[0])
        for x, y in zip(lista_, lista_[1:]):
            if x[1] > y[0]:
                raise SystemExit('HIBA: átfedő cserék: %s %s' % (x[3], y[3]))
        vegso[c] = lista_

    # a jel a kiesett szó Sefaria szerinti helyére: a nyelvnév és a szó között álló szavak után (mindkét nyelvben)
    athelyezve, athelyezetlen = 0, []
    # az 50. szabály csak a közvetlenül a nyelvnév után álló jelet fogadja el: az áthelyezés nem történik meg (nem
    # lazítunk rajta), a helyek a JEL_HELY névsorában maradnak nyitva
    for (st, sz), (en_f, hu_f) in (sorted(JEL_HELY.items()) if JEL_HELY_BE else []):
        helyek = [((EN, 'strong=%s|sorszam=%s' % (st, sz)), en_f)]
        helyek += [((t_, k), hu_f) for (t_, k), h in nyers.items() if t_ == HU and h['strong'] == st
                   and h['jelentes_szam'] in ('sz' + sz, 'teljes')]
        for c, frazis in helyek:
            if not frazis:
                continue
            t = nyers[c][MEZO[c[0]]]
            lista_ = sorted(vegso.get(c, []), key=lambda x: x[0])
            cella, szakaszok, e_, e0 = '', [], 0, 0
            for rs, re_, uj, meta in lista_:
                cella += t[e0:rs]
                szakaszok.append((len(cella), len(cella) + len(uj), rs, re_))
                cella += uj
                e0 = re_
            cella += t[e0:]
            regi_, uj_ = POT + ' ' + frazis, frazis + ' ' + POT
            if cella.count(regi_) != 1:
                athelyezetlen.append((st, c[1][-40:], frazis, cella.count(regi_)))
                continue
            i, j = cella.index(regi_), cella.index(regi_) + len(regi_)
            erintett = [x for x in szakaszok if x[0] < j and i < x[1]]
            a_, z_ = min([i] + [x[0] for x in erintett]), max([j] + [x[1] for x in erintett])

            def nyersbe(q, _sz=szakaszok):
                return q - sum((x[1] - x[0]) - (x[3] - x[2]) for x in _sz if x[1] <= q)
            rs_, re2 = nyersbe(a_), nyersbe(z_)
            uj2 = cella[a_:i] + uj_ + cella[j:z_]
            bent = [x for x in lista_ if rs_ <= x[0] and x[1] <= re2]
            metak = [x[3] for x in bent]
            meta = dict(metak[0]) if metak else dict(azon='hely:%s:%s:%s' % (c[0] == EN and 'en' or 'hu', st, sz))
            if len(metak) > 1:
                meta['osszevont'] = [m_['azon'] for m_ in metak]
            vegso[c] = sorted([x for x in lista_ if x not in bent] + [(rs_, re2, uj2, meta)], key=lambda x: x[0])
            athelyezve += 1
    print('jel áthelyezve:', athelyezve, 'nem illeszkedik:', athelyezetlen)

    # a csak törlő csere (szám, könyvnév vagy szó csak kiesik) igazolással sem megy be: a nyers alak marad
    torles = []
    for c, lista_ in vegso.items():
        t = nyers[c][MEZO[c[0]]]
        marad_ = []
        for x in lista_:
            rs, re_, uj, meta = x
            regi = t[rs:re_]
            idezes = c[0] == HU and any(m_.start() < re_ and rs < m_.end() for m_ in re.finditer(r'\[BDB:[^\]]*\]', t))
            if idezes or (veszit(regi, uj) and not (c[0] == EN and uj.count(POT) > regi.count(POT))):
                a_ = meta['azon']
                torles.append([a_, c[0], c[1], regi, uj, 'idezes' if idezes else 'torles'])
                for b_ in [a_] + list(meta.get('osszevont', [])):
                    b_ = b_.split(':', 1)[-1] if b_.startswith('jel:') else b_
                    if b_ in regi_np:
                        ok_miert[b_] = ('a „[BDB: …]” megjegyzés a forrás alakját idézi: nem javítható' if idezes
                                        else 'csak törlő csere: a nyers alak marad')
                        dontes[b_] = None
                continue
            marad_.append(x)
        vegso[c] = marad_
    print('csak törlő csere, nyers marad:', len(torles), 'ebből angol', sum(1 for x in torles if x[1] == EN),
          '[BDB:] idézetben:', sum(1 for x in torles if x[5] == 'idezes'))

    # a jel mellett mást is változtató csere: a másik rész csak saját igazolással marad
    bontott = collections.Counter()
    for c, lista_ in vegso.items():
        if c[0] != EN:
            continue
        t = nyers[c][MEZO[c[0]]]
        st = re.search(r'strong=([^|]+)', c[1])[1]
        for n_, (rs, re_, uj, meta) in enumerate(lista_):
            regi = t[rs:re_]
            if uj.count(POT) <= regi.count(POT) or AT.csak_jelet_ir(regi, uj):
                continue
            mid = jel_nelkul(regi, uj)
            jo = csak_jel(regi, mid, uj)
            a_ = meta['azon']
            r_ = regi_np.get(a_)
            ok = b_ok(ok_norm(r_['ok']) if r_ else 'hivatkozas', regi, mid)
            if mid == regi:
                continue
            kell = AT.ok_osztaly(ok) in AT.IGAZOLANDO or AT.idegen_valtozas(regi, mid, ok) or veszit(regi, mid)
            if kell:
                ket_ = [y for y in r_['tanuk'].split(' ;; ') if y.startswith(('TAHOT::', 'SEFARIA_BDB::'))] if r_ else []
                tet = ket_ + fed(idezo, st, regi, mid, t[max(rs - 80, 0):re_ + 80])
                if veszit(regi, mid) or hianyzik(tet, regi, mid, t) is not None:
                    if AT.csak_jelet_ir(regi, jo):
                        lista_[n_] = (rs, re_, jo, meta)
                        bontott['nyers, a jellel'] += 1
                    else:
                        bontott['NEM bontható'] += 1
                        print('  nem bontható:', a_, repr(regi), repr(uj), repr(jo))
                    continue
            bontott['két sor'] += 1
    print('jel melletti rész:', dict(bontott))

    # a név szerint engedélyezett könyvnév-törlések (engedely.py): puszta törlés, saját sorban
    for n_, (ny_, st, sz, regi_, uj_, fajta, tan) in enumerate(E.TORLES):
        if not E.puszta_torles(regi_, uj_):
            raise SystemExit('HIBA: nem puszta törlés: %s' % regi_)
        if ny_ == 'en':
            cimek = [(EN, 'strong=%s|sorszam=%s' % (st, sz))]
        else:
            cimek = [(t_, k_) for (t_, k_), h in nyers.items() if t_ == HU and h['strong'] == st
                     and regi_ in h['forditas_hu']]
        if not cimek:
            raise SystemExit('HIBA: engedély: nincs cella: %s %s' % (st, regi_))
        for c in cimek:
            t = nyers[c][MEZO[c[0]]]
            if t.count(regi_) != 1:
                raise SystemExit('HIBA: engedély: %s %s %d-szer áll' % (st, regi_, t.count(regi_)))
            i = t.index(regi_)
            tanuk_ = []
            if tan:
                tanuk_ = E.tanuk(sys.modules[__name__], idezo, v, st, *tan,
                                 kornyezet=t[max(i - 70, 0):i] + ' ' + t[i + len(regi_):i + len(regi_) + 70])
            baj_ = E.kapu_baj(sys.modules[__name__], v, c, t, st, regi_, uj_, fajta, tanuk_, idezo)
            if baj_:
                print('  engedély kimarad (nyers):', st, regi_, baj_, tanuk_)
                continue
            lista_ = vegso.setdefault(c, [])
            bent = [x for x in lista_ if x[0] < i + len(regi_) and i < x[1]]
            if bent:
                raise SystemExit('HIBA: engedély átfed: %s %s: %s' % (st, regi_, [x[3]['azon'] for x in bent]))
            meta = dict(azon='eng:%d:%s:%s' % (n_, ny_, st), tanuk=' ;; '.join(tanuk_), ig='eng', engedely=fajta)
            # a régi javítás, amely a törlés helyén ugyanezt adja, elfogadottnak számít
            fedi = []
            for a_ in cellak.get(c, []):
                p_, r_ = rp[a_], regi_np[a_]
                if p_ < i + len(regi_) and i < p_ + len(r_['regi']):
                    a0, z0 = min(i, p_), max(i + len(regi_), p_ + len(r_['regi']))
                    if t[a0:p_] + r_['uj'] + t[p_ + len(r_['regi']):z0] == t[a0:i] + uj_ + t[i + len(regi_):z0]:
                        fedi.append(a_)
            if fedi:
                meta['osszevont'] = fedi
            lista_.append((i, i + len(regi_), uj_, meta))
            lista_.sort(key=lambda x: x[0])
            ok_miert[meta['azon']] = 'engedélyezett törlés (%s)' % fajta

    # a könyvnév-csere (engedely.py KONYVCSERE): csak mindkét tanúval; ahol hiányzik, a nyers alak marad
    kcs_nyers = []
    for n_, (ny_, st, sz, regi_, uj_, cel_, orok) in enumerate(E.KONYVCSERE):
        if ny_ == 'en':
            cimek = [(EN, 'strong=%s|sorszam=%s' % (st, sz))]
        else:
            cimek = [(t_, k_) for (t_, k_), h in nyers.items() if t_ == HU and h['strong'] == st
                     and regi_ in h['forditas_hu']]
        for c in cimek:
            t = nyers[c][MEZO[c[0]]]
            if t.count(regi_) != 1:
                raise SystemExit('HIBA: könyvcsere: %s %s %d-szer áll' % (st, regi_, t.count(regi_)))
            i = t.index(regi_)
            korny = t[max(i - 70, 0):i] + ' ' + t[i + len(regi_):i + len(regi_) + 40]
            if ny_ == 'hu':                                     # a Sefaria-környezet az angol párból
                korny = ' '.join(nyers[k]['szoveg'] for k in nyers if k[0] == EN and nyers[k]['strong'] == st)
            tanuk_ = E.konyv_tanuk(sys.modules[__name__], idezo, v, st, regi_, uj_, cel_, korny)
            if (c[0], c[1], B.cella_hash(t), regi_, uj_) in E.kapu().EGYTANUS:
                tanuk_ = [x for x in tanuk_ if x.startswith('TAHOT::')]
            baj_ = E.kapu_baj(sys.modules[__name__], v, c, t, st, regi_, uj_, 'konyvcsere', tanuk_, idezo)
            if baj_:
                kcs_nyers.append([ny_, st, sz or '', regi_, uj_, baj_])
                print('  könyvcsere nyers:', ny_, st, regi_, '|', baj_[:80])
                continue
            lista_ = vegso.setdefault(c, [])
            bent = [x for x in lista_ if x[0] < i + len(regi_) and i < x[1]]
            if bent:
                raise SystemExit('HIBA: könyvcsere átfed: %s %s: %s' % (st, regi_, [x[3]['azon'] for x in bent]))
            meta = dict(azon='kcs:%d:%s:%s' % (n_, ny_, st), tanuk=' ;; '.join(tanuk_), ig='eng', engedely='konyvcsere',
                        orok=list(orok))
            fedi = []
            for a_ in cellak.get(c, []):
                p_, r_ = rp[a_], regi_np[a_]
                if p_ < i + len(regi_) and i < p_ + len(r_['regi']):
                    a0, z0 = min(i, p_), max(i + len(regi_), p_ + len(r_['regi']))
                    if t[a0:p_] + r_['uj'] + t[p_ + len(r_['regi']):z0] == t[a0:i] + uj_ + t[i + len(regi_):z0]:
                        fedi.append(a_)
            if fedi:
                meta['osszevont'] = fedi
            for o_ in orok:
                if o_ not in v.vers or not any(V.strong_kulcs(st) in w[2] for w in v.vers[o_]):
                    raise SystemExit('HIBA: öröklő vers szó nélkül: %s %s' % (st, o_))
            lista_.append((i, i + len(regi_), uj_, meta))
            lista_.sort(key=lambda x: x[0])
            ok_miert[meta['azon']] = 'engedélyezett könyvnév-csere'

    # az igazolt hivatkozás visszaállítása: csak a szám, saját tanúval (engedely.py SZAMOK)
    for n_, (st, sz, regi_, uj_, ref_, th_) in enumerate(E.SZAMOK):
        c = (EN, 'strong=%s|sorszam=%s' % (st, sz))
        t = nyers[c]['szoveg']
        if t.count(regi_) != 1:
            raise SystemExit('HIBA: szám: %s %s %d-szer áll' % (st, regi_, t.count(regi_)))
        i = t.index(regi_)
        tanuk_ = E.tanuk(sys.modules[__name__], idezo, v, st, ref_, th_, None,
                         kornyezet=t[max(i - 70, 0):i] + ' ' + t[i + len(regi_):i + len(regi_) + 70])
        if not tanuk_ or hianyzik(tanuk_, regi_, uj_, t) is not None:
            raise SystemExit('HIBA: szám: nincs saját tanú: %s %s %s' % (st, regi_, tanuk_))
        lista_ = vegso.setdefault(c, [])
        if [x for x in lista_ if x[0] < i + len(regi_) and i < x[1]]:
            raise SystemExit('HIBA: szám átfed: %s %s' % (st, regi_))
        meta = dict(azon='szj:%d:%s' % (n_, st), tanuk=' ;; '.join(tanuk_), ig='eng')
        lista_.append((i, i + len(regi_), uj_, meta))
        lista_.sort(key=lambda x: x[0])
        ok_miert[meta['azon']] = 'igazolt hivatkozás visszaállítása (szám)'

    # a magyar pár öröklő hivatkozásai (engedely.py BESZURAS_HU)
    for n_, (st, sz, regi_, uj_, ref_, th_) in enumerate(E.BESZURAS_HU):
        cimek = [(t_, k_) for (t_, k_), h in nyers.items() if t_ == HU and h['strong'] == st and regi_ in h['forditas_hu']]
        if not cimek:
            raise SystemExit('HIBA: beszúrás (magyar): nincs cella: %s %s' % (st, regi_))
        en_ = nyers[(EN, 'strong=%s|sorszam=%s' % (st, sz))]['szoveg']
        for c in cimek:
            t = nyers[c]['forditas_hu']
            if t.count(regi_) != 1:
                raise SystemExit('HIBA: beszúrás (magyar): %s %s %d-szer áll' % (st, regi_, t.count(regi_)))
            i = t.index(regi_)
            tanuk_ = E.tanuk(sys.modules[__name__], idezo, v, st, ref_, th_, None, kornyezet=en_)
            if len(tanuk_) != 2 or hianyzik(tanuk_, regi_, uj_, t) is not None:
                raise SystemExit('HIBA: beszúrás (magyar): nincs két saját tanú: %s %s %s' % (st, regi_, tanuk_))
            lista_ = vegso.setdefault(c, [])
            if [x for x in lista_ if x[0] < i + len(regi_) and i < x[1]]:
                raise SystemExit('HIBA: beszúrás (magyar) átfed: %s %s' % (st, regi_))
            meta = dict(azon='szj:hu%d:%s' % (n_, st), tanuk=' ;; '.join(tanuk_), ig='eng')
            lista_.append((i, i + len(regi_), uj_, meta))
            lista_.sort(key=lambda x: x[0])
            ok_miert[meta['azon']] = 'öröklő hivatkozás a magyarban'

    # a pár-pótlás nem írhat be könyvnevet oda, ahol egy szomszédos javítás ugyanazt már beírta (H8415 „Zsolt Zsolt 42:8”)
    for c, lista_ in vegso.items():
        t = nyers[c][MEZO[c[0]]]
        for x in list(lista_):
            rs, re_, uj, meta = x
            if not meta['azon'].startswith('par:'):
                continue
            elott, i = '', 0
            for y in lista_:
                if y[1] <= rs:
                    elott += t[i:y[0]] + y[2]
                    i = y[1]
            elott = (elott + t[i:rs]).split()
            if elott and uj.split()[0] == elott[-1] and uj.split()[1:] == t[rs:re_].split():
                print('  pár-pótlás elhagyva (a könyvnév már ott áll):', c[1][-60:], uj)
                lista_.remove(x)

    # a „, ;” helyek jelölése (vesszo_jel.py): csak ott, ahol a Sefaria ugyanott mutatja a kiesett szót
    vv_be, vv_ki = VJ.helyek_jelolese(idezo, nyers, vegso, EN, HU)
    for c, lista_ in vegso.items():
        for x in lista_:
            if x[3]['azon'].startswith('vv:'):
                ok_miert[x[3]['azon']] = 'kiesett idegen szó jelölése'
    V.tsv_ir('vesszo_jel.tsv', 'A „, ;” helyek (F241-KI23.9): `jelolve` = „[…]” került be (Sefaria-tanúval), `marad` = a hely '
             'nem változott. | forras=archivum/bdb_egyreteg/vesszo_jel.py | ts=2026-12-23',
             ['allapot', 'nyelv', 'strong', 'kulcs', 'kornyezet', 'megjegyzes'],
             [['jelolve'] + list(x) for x in vv_be] + [['marad'] + list(x) for x in vv_ki])
    print('„, ;”: jel', dict(collections.Counter(x[0] for x in vv_be)), 'marad', dict(collections.Counter(x[0] for x in vv_ki)))

    # a mai cellához mért változások
    valtozasok = []
    for c in sorted(set(vegso) | set(elozo)):
        lista_ = vegso.get(c, [])
        t = nyers[c][MEZO[c[0]]]
        most = [(rs_, re2, uj_, m_['azon']) for rs_, re2, uj_, m_ in elozo.get(c, []) if uj_ != t[rs_:re2]]
        e, s = 0, t
        for rs, re_, uj, _a in sorted(most):
            s = s[:rs + e] + uj + s[re_ + e:]
            e += len(uj) - (re_ - rs)
        if s != mai[c][MEZO[c[0]]]:
            raise SystemExit('HIBA: a mai cella nem épül újra: %s' % (c,))
        iv = sorted([(x[0], x[1]) for x in most] + [(x[0], x[1]) for x in lista_])
        regiok = []
        for a_, z_ in iv:
            if regiok and a_ < regiok[-1][1]:
                regiok[-1][1] = max(regiok[-1][1], z_)
            else:
                regiok.append([a_, z_])

        def szakasz(cserek, a_, z_):
            r_, i = '', a_
            for x in sorted(cserek, key=lambda x: x[0]):
                if x[0] >= a_ and x[1] <= z_:
                    r_ += t[i:x[0]] + x[2]
                    i = x[1]
            return r_ + t[i:z_]
        for a_, z_ in regiok:
            elotte, utana = szakasz(most, a_, z_), szakasz(lista_, a_, z_)
            if elotte == utana:
                continue
            while not elotte and a_ > 0:            # a mai cellában törölt rész visszaírása: az előtte álló szóval együtt
                a_ = t.rfind(' ', 0, a_ - 1) + 1
                a_ = min([a_] + [x[0] for x in most + lista_ if x[0] < a_ < x[1]])
                elotte, utana = szakasz(most, a_, z_), szakasz(lista_, a_, z_)
            p = a_ + sum(len(x[2]) - (x[1] - x[0]) for x in most if x[1] <= a_)
            if not elotte:
                raise SystemExit('HIBA: üres régi rész: %s %d' % (c, a_))
            forras = [x[3] for x in most if x[0] >= a_ and x[1] <= z_] + [
                x[3]['azon'] for x in lista_ if x[0] >= a_ and x[1] <= z_]
            forras = list(dict.fromkeys(forras))
            miert = '; '.join(dict.fromkeys(ok_miert.get(f, 'magyar jel ki' if f.startswith('jel:') else
                                                         'álefes kötés vissza' if f.startswith('alef:') else
                                                         'jelöletlen kiesés (H0108)' if f.startswith('l8:') else 'mai')
                                            for f in forras))
            cella = s
            hely = [m.start() for m in re.finditer('(?=%s)' % re.escape(elotte), cella)]
            valtozasok.append([c[0], c[1], MEZO[c[0]], '%d/%d' % (hely.index(p) + 1, len(hely)), str(p), elotte, utana,
                               miert, ';'.join(forras)])

    # kísérő mezők: eredet, belso_fejek (angol), forras_hash (magyar), bdb_forras_jelolt
    cel = {}
    for c in set(vegso) | set(k for k in mai if mai[k][MEZO[k[0]]] != nyers[k][MEZO[k[0]]]):
        t = nyers[c][MEZO[c[0]]]
        e = 0
        for rs, re_, uj, _m in vegso.get(c, []):
            t = t[:rs + e] + uj + t[re_ + e:]
            e += len(uj) - (re_ - rs)
        cel[c] = t
    veg = lambda c: cel.get(c, mai[c][MEZO[c[0]]])

    def osztaly_nev(a):
        if a.startswith('alef:'):
            return ['maqqef']
        if a.startswith(('l8:', 'h5307:', 'par:', 'hely:', 'eng:', 'szj:', 'kcs:', 'vv:')):
            return ['hivatkozas']
        return [x for x in ok_norm(regi_np[a]['ok']).replace('azonositatlan:', '').split('+')] if a in regi_np else ['egyeb']
    kisero = []

    def kis(c, mezo, uj):
        if mai[c][mezo] != uj:
            kisero.append([c[0], c[1], mezo, '-', '0', mai[c][mezo], uj, 'kisero', ''])
    sha = lambda jel_, t: hashlib.sha1(' '.join(x for x in (jel_, t) if x).encode('utf-8')).hexdigest()
    # a hamis jel kivétele a nyers TSV-től jóváhagyott eltérés: a szakasz nem „nyers” (teszt_bont Nezet)
    hamis = {(EN, regi_np[a]['kulcs']) for a in kivetel}
    for c in mai:
        if c[0] != EN:
            continue
        t = veg(c)
        if t == nyers[c]['szoveg']:
            kis(c, 'belso_fejek', nyers[c]['belso_fejek'])
            kis(c, 'eredet', 'javitott:hivatkozas' if c in hamis else 'nyers')
        elif t != mai[c]['szoveg'] or mai[c]['eredet'] == 'nyers':
            bf = jelolt_t[c]['belso_fejek'] or mai[c]['belso_fejek']
            kis(c, 'belso_fejek', S.M.fej_igazit(t, bf)[0] if bf else bf)
            marad = set()
            for _a, _z, _u, m in vegso.get(c, []):
                marad |= {'maqqef' if x.startswith(('sef_', 'vers_')) or x in ('egyeb', 'szorend') else x
                          for x in osztaly_nev(m['azon'])}
            jo = [x for x in (jelolt_t[c]['eredet'].split(':', 1) + [''])[1].split(',') if x]
            st_sz = (mai[c]['strong'], mai[c]['sorszam'])
            if 'hivatkozas_kezi' in jo and any(h_ in t for h_ in kezi_helyek().get(st_sz, ())):
                marad.add('hivatkozas_kezi')
            kis(c, 'eredet', 'javitott:' + ','.join([x for x in jo if x in marad] or jo or sorted(marad)))
    # forras_hash: minden BDB `sz<n>` sor a végleges angol szakasz SHA-1-e (a 13. szabály mércéje); a `teljes` sor
    # forrása nem a szakasztábla, az nem változik
    sha = lambda jel_, t: hashlib.sha1(' '.join(x for x in (jel_, t) if x).encode('utf-8')).hexdigest()
    szakasz = {(mai[c]['strong'], mai[c]['sorszam']): c for c in mai if c[0] == EN}
    for c in mai:
        if c[0] != HU:
            continue
        m_ = re.fullmatch(r'sz(\d+)', mai[c]['jelentes_szam'])
        if m_:
            sz = szakasz[(mai[c]['strong'], m_[1])]
            kis(c, 'forras_hash', sha(mai[sz]['jel'], veg(sz)))
    # bdb_forras_jelolt: a döntés előtti sorok + a visszaállított (élő javítás nélküli) angol cserék
    alap_j = git(ELOTTE, JELOLT).split('\n')
    mai_j = git(BEIR_KIND, JELOLT).split('\n')
    ji = {c_: i for i, c_ in enumerate(next(x for x in alap_j if x and not x.startswith('#')).split('\t'))}
    megvan = {tuple(x.split('\t')[ji[k]] for k in ('strong', 'sorszam', 'forras_alak', 'javitott_alak'))
              for x in alap_j if x and not x.startswith('#')}
    elo = {m['azon'] for l in vegso.values() for *_x, m in l} | {a for l in vegso.values() for *_x, m in l
                                                                 for a in m.get('osszevont', [])}
    uj_j = []
    for a, r in sorted(regi_np.items()):
        if r['tabla'] != EN or a in elo:
            continue
        st, sz = (z.split('=')[1] for z in r['kulcs'].split('|'))
        k = (st, sz, r['regi'], r['uj'])
        if k in megvan:
            continue
        megvan.add(k)
        sor = {'strong': st, 'sorszam': sz, 'bdb_id': mai[(EN, r['kulcs'])]['bdb_id'], 'hiba': r['ok'], 'szo_sorszam': '',
               'elofordulas': '1', 'forras_alak': r['regi'], 'javitott_alak': r['uj'], 'allapot': 'jelolt_marad',
               'indok': 'nyersen áll (a szerkesztő, 2026-12-23): ' + ok_miert[a],
               'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st, 'tanu': ''}
        uj_j.append('\t'.join(sor[c_] for c_ in ji))
    cel_j = (alap_j[:-1] + uj_j + ['']) if alap_j[-1] == '' else alap_j + uj_j
    mc, cc = collections.Counter(x for x in mai_j if x), collections.Counter(x for x in cel_j if x)
    for x in (mc - cc).elements():
        kisero.append([JELOLT, '', '#sor', '-', '0', json.dumps(x, ensure_ascii=False), '""', 'kisero', ''])
    for x in (cc - mc).elements():
        kisero.append([JELOLT, '', '#sor', '-', '0', '""', json.dumps(x, ensure_ascii=False), 'kisero', ''])

    V.tsv_ir('listak/' + os.path.basename(LISTA), 'A végleges beírás teljes változáslistája a %s állapothoz képest (F241-KI23.9). '
             'pozicio: a mai cellában; `kisero`: kísérő mező. | forras=archivum/bdb_egyreteg/veglegesit.py | '
             'ts=2026-12-23' % KIND,
             ['cel_tabla', 'cel_kulcs', 'mezo', 'elofordulas', 'pozicio', 'regi', 'uj', 'ok', 'forras_azon'], valtozasok + kisero)
    hosszu_ellenorzes([(m_['azon'], [m_.get('tanuk', ''), m_.get('extra', '')]) for l_ in vegso.values()
                       for *_y, m_ in l_], 'lista (vegso_allapot.json)')
    hosszu_ellenorzes([(x[7], x) for x in valtozasok], 'listak/vegso_valtozasok_2.tsv')
    with open(os.path.join(GY, ADAT), 'w', encoding='utf-8') as f:
        json.dump({'vegso': [[c[0], c[1], l] for c, l in sorted(vegso.items())], 'ok_miert': ok_miert,
                   'kivetel': kivetel, 'magyar_ki': [[x[0][1], x[4], x[5], x[6]] for x in magyar_ki],
                   'magyar_nincs': magyar_nincs, 'harmadik': harmadik, 'elbukott': elbukott, 'javasolt': javasolt,
                   'magyar_nyers': magyar_nyers, 'kcs_nyers': kcs_nyers, 'torles': torles, 'rontott': sorted(rontott_mind), 'forced': forced, 'dontes': dontes}, f, ensure_ascii=False)
    print('változás:', len(valtozasok), dict(collections.Counter(x[0] for x in valtozasok)), 'kísérő:', len(kisero),
          dict(collections.Counter(x[2] for x in kisero)))
    print('pár-pótlás, amely nem illeszthető:', len(par_kimaradt))
    print('harmadik kéttanús:', len(harmadik), 'csere;', len({h[0] for h in harmadik}), 'átolvasás-sor | nyersen:',
          len({a for a in javasolt if a not in harm_ok}), 'naplósor')
    print('jel vissza', len(jel_vissza), 'kivétel', len(kivetel), 'magyar jel ki', len(magyar_ki),
          'magyar pár nélkül', len(magyar_nincs))


# ------------------------------------------------------------------------------------------------ beírás
def olvas_fajl(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read()


def beir(gyoker):
    with open(os.path.join(GY, LISTA), encoding='utf-8') as f:
        L = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    fajlok = {p: olvas_fajl(os.path.join(gyoker, p)).split('\n') for p in (EN, HU, JELOLT)}
    for p in fajlok:
        if '\n'.join(fajlok[p]) != git(BEIR_KIND, p):
            raise SystemExit('HIBA: %s nem a kiinduló állapot' % p)
    index, oszl = {}, {}
    for p in (EN, HU):
        ix, sorok = tabla(fajlok[p])
        oszl[p] = ix
        for n, m in sorok:
            d = dict(zip(ix, m))
            index[(p, kulcs_of(p, d))] = n
    cellak = collections.defaultdict(list)
    jel_ki, jel_be = collections.Counter(), []
    for x in L:
        if x[0] == JELOLT:
            regi, uj = json.loads(x[5]), json.loads(x[6])
            if regi:
                jel_ki[regi] += 1
            if uj:
                jel_be.append(uj)
        else:
            cellak[(x[0], x[1], x[2])].append(x)
    vegrehajtva = 0
    for (p, kulcs, mezo), l in cellak.items():
        n = index[(p, kulcs)]
        m = fajlok[p][n].split('\t')
        i = oszl[p][mezo]
        if l[0][7] == 'kisero':
            (x,) = l
            if m[i] != x[5]:
                raise SystemExit('HIBA: %s %s %s: a régi érték nem egyezik' % (p, kulcs, mezo))
            m[i] = x[6]
            vegrehajtva += 1
        else:
            t = m[i]
            for x in sorted(l, key=lambda x: -int(x[4])):
                q = int(x[4])
                if t[q:q + len(x[5])] != x[5]:
                    raise SystemExit('HIBA: %s %s: a %d. helyen nem a `regi` áll' % (p, kulcs, q))
                t = t[:q] + x[6] + t[q + len(x[5]):]
                vegrehajtva += 1
            m[i] = t
        fajlok[p][n] = '\t'.join(m)
    j = []
    for x in fajlok[JELOLT]:
        if jel_ki[x]:
            jel_ki[x] -= 1
            vegrehajtva += 1
        else:
            j.append(x)
    if j[-1] == '':
        j = j[:-1] + jel_be + ['']
    else:
        j += jel_be
    vegrehajtva += len(jel_be)
    fajlok[JELOLT] = j
    # listán kívüli változás: minden eltérő cellának a listában kell állnia, és a listabeli eredményt adnia
    kivul = collections.Counter()
    for p in (EN, HU):
        regi = git(BEIR_KIND, p).split('\n')
        if len(regi) != len(fajlok[p]):
            raise SystemExit('HIBA: sorszám %s' % p)
        nev = {n: k for (pp, k), n in index.items() if pp == p}
        fej = list(oszl[p])
        for n, (a, b) in enumerate(zip(regi, fajlok[p])):
            if a != b:
                for i, (u, w) in enumerate(zip(a.split('\t'), b.split('\t'))):
                    if u != w and (p, nev.get(n), fej[i]) not in cellak:
                        kivul[p] += 1
    for p, t in fajlok.items():
        with open(os.path.join(gyoker, p), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(t))
    terv = collections.Counter(x[0] for x in L)
    print('tervezett:', len(L), dict(terv))
    print('tényleges:', vegrehajtva)
    print('listán kívüli: angol %d, magyar %d' % (kivul[EN], kivul[HU]))
    for p in (EN, HU, JELOLT):
        print('sha256', p, hashlib.sha256(open(os.path.join(gyoker, p), 'rb').read()).hexdigest())


# ------------------------------------------------------------------------------------------------ napló
def ki_tsv(gyoker, nev, megj, fej, sorok):
    hosszu_ellenorzes([('%d. sor (%s)' % (n + 3, x[0]), x) for n, x in enumerate(sorok)], nev)
    with open(os.path.join(gyoker, MAPPA, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['# ' + megj, '\t'.join(fej)]
                          + ['\t'.join(' '.join(x.split()) if ('\t' in x or '\n' in x or '\r' in x) else x
                                       for x in s) for s in sorok]) + '\n')


def naplo(gyoker):
    v = V.Versek()
    idezo = Idezo(v)
    with open(os.path.join(GY, ADAT), encoding='utf-8') as f:
        A_ = json.load(f)
    regi_np = {r['azon']: r for r in naplo_sorok(git(ELOTTE, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    mai_np = {r['azon']: r for r in naplo_sorok(git(KIND, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    nyers = tablak(lambda p: git(ALAP, p))
    veg = tablak(lambda p: olvas_fajl(os.path.join(gyoker, p)))
    atolv = {a: x for x in tsv(MAPPA + 'atolvasas.tsv') for a in x['naplo_azonok'].split(';')}
    jel = {x['naplo_azon']: x for x in tsv(MAPPA + 'jel_igen_eset.tsv')}
    ell = set()
    for ref in (ELOTTE, KIND):
        ell |= {a_ for a_, m in ell_azonok(git(ref, MAPPA + 'ellentmondas.tsv')) if m[-1] != 'uj'}
    ell_mind = {a_ for a_, _m in ell_azonok(olvas_fajl(os.path.join(GY, MAPPA, 'ellentmondas.tsv')))}
    ell_mind |= {a_ for a_, _m in ell_azonok(git(ELOTTE, MAPPA + 'ellentmondas.tsv'))}

    # az angol szakaszok a magyar `teljes` sorok idézett verseihez
    parok = collections.defaultdict(list)
    for c_t, c_k, lista_ in A_['vegso']:
        if c_t == EN:
            st, sz = (z.split('=')[1] for z in c_k.split('|'))
            for rs, re_, uj, _m in lista_:
                parok[(st,) + tuple(map(tuple, V.valtozo(nyers[(EN, c_k)]['szoveg'][rs:re_], uj)))].append(sz)

    def idezett(c, st, sz, regi, uj, cella, p):
        if c[0] == EN:
            return v.idezett(cella, p)
        cimek = [sz[2:]] if sz.startswith('sz') else parok.get((st,) + tuple(map(tuple, V.valtozo(regi, uj))), [])
        ki = []
        for z in cimek:
            d = veg.get((EN, 'strong=%s|sorszam=%s' % (st, z)))
            if d:
                ki += [h for h in v.idezett(d['szoveg'], len(d['szoveg']) // 2) if h not in ki]
        return ki or v.idezett(cella[max(p - 300, 0):p + 300], min(p, 300))

    eng_sorok = []
    sorok, bukik, sorszam = [], [], [max(int(a.rsplit('-', 1)[1]) for a in regi_np)]
    stat = collections.Counter()
    sorrend = sorted(A_['vegso'], key=lambda x: (x[0] != EN, min([int(regi_np[m['azon']]['azon'][-5:])
                                                                  for *_y, m in x[2] if m['azon'] in regi_np] or [10**6])))
    for c_t, c_k, lista_ in sorrend:
        c = (c_t, c_k)
        t, cella = nyers[c][MEZO[c_t]], veg[c][MEZO[c_t]]
        k = dict(z.split('=') for z in c_k.split('|'))
        st = k['strong']
        sz = k.get('sorszam') or k['jelentes_szam']
        e = 0
        for rs, re_, uj, meta in lista_:
            p = rs + e
            e += len(uj) - (re_ - rs)
            regi = t[rs:re_]
            if regi == uj:
                continue
            if cella[p:p + len(uj)] != uj:
                raise SystemExit('HIBA: %s: a napló nem egyezik a cellával' % meta['azon'])
            a = meta['azon']
            alap_ = None if a.startswith(('alef:', 'l8:', 'h5307:', 'par:', 'hely:', 'eng:', 'szj:', 'kcs:', 'vv:')) else regi_np.get(a) or regi_np[a[4:]]
            if a.startswith(('eng:', 'kcs:')):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz = 'hivatkozas', 'engedely'
                tanuk = ['ATEMELT::hivatkozas'] + [t_ for t_ in meta['tanuk'].split(' ;; ') if t_]
                indok = ('engedélyezett csere (%s): „%s” → „%s”; döntés: a kapitány, 2026-12-23'
                         % (meta['engedely'], regi, uj))
                if meta['engedely'] == 'kettozott_konyv':
                    indok += ' | ' + E.kett_indok(sys.modules[__name__], idezo, v, st, re.sub('^sz', '', sz), regi)
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/engedely.py | ts=2026-12-23' % st
            elif a.startswith('szj:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz = 'hivatkozas', 'hivatkozas'
                tanuk = ['ATEMELT::hivatkozas'] + meta['tanuk'].split(' ;; ')
                indok = 'igazolt hivatkozás-javítás saját tanúval („%s” → „%s”)' % (regi, uj)
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/engedely.py | ts=2026-12-23' % st
            elif a.startswith('vv:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz = 'hivatkozas', 'kiesesjel'
                tanuk = ['ATEMELT::kiesesjel', meta['tanuk']]
                indok = ('a „, ;” helyén kiesett idegen szó: „[…]” (a Sefaria ugyanott mutatja, %d szó, egy jel; %s); '
                         'döntés: a kapitány, 2026-12-23' % (meta['szavak'], meta['mod']))
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/vesszo_jel.py (Sefaria BDB) | ts=2026-12-23' % st
            elif a.startswith('par:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz = 'hivatkozas', 'harmadik'
                tanuk = [t_ for t_ in meta['tanuk'].split(' ;; ') if not t_.startswith('ATEMELT::')]
                indok = 'az angol–magyar pár egyeztetése (%s javítása a másik nyelvben), két tanúval' % a.split(':', 2)[2]
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/par_egyeztetes.py (TAHOT, Sefaria BDB) | ts=2026-12-23' % st
            elif a.startswith('h5307:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz, tanuk = 'hivatkozas', 'harmadik', meta['tanuk'].split(' ;; ')
                indok = ('harmadik alak két tanúval: a szócikk Sefaria-sora teljes („Ez 27:27 …; Je 25:27; 8:4”), a '
                         'kiesett darab visszaírva')
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py (TAHOT, Sefaria BDB) | ts=2026-12-23' % st
            elif a.startswith('l8:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz, tanuk = 'hivatkozas', 'kiesesjel', ['ATEMELT::kiesesjel']
                indok = ('jelöletlen kiesés: a nyelvnév után a „[…]” jel (F240 L8-D1 szabálya, az `en_jelol` is ezt adja)%s; '
                         'döntés: ' % ('; a beírt idegen szónak nem volt saját idézete (%s)' % a.split(':')[2]
                                       if a.split(':')[2].startswith('bdb_pr-') else '') + DONTES)
                prov = 'scope=%s | forras=eszkozok/bdb_rokon_kieses.py en_jelol | ts=2026-12-23' % st
                alap_st = st
            elif a.startswith('alef:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz = 'maqqef', 'kotojel'
                indok = ('a maqqéf helyén álló álef feloldása (maqqef_alef_javit, F241-KI16-B0-10); döntés: ' + DONTES)
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st
                alak = uj
                sef = idezo.idezet(st, lambda t_, l_, alak=alak: [(m.start(), m.end()) for m in
                                                                 re.finditer(re.escape(alak), t_)],
                                   lambda f, q, h, alak=alak: ''.join(alak.split()) in ''.join(q.split()))
                if not sef:
                    mss = AT.mssh(alak)
                    sef = idezo.idezet(st, lambda t_, l_: [(m.start(), m.end()) for m in
                                                          re.finditer('[\u0591-\u05f4]+', t_)
                                                          if AT.mssh(m[0])[:1] == mss[:1]][:20],
                                       lambda f, q, h, mss=mss: ' %s ' % ' '.join(mss) in ' %s ' % ' '.join(AT.mssh(q)))
                tanuk = ['ATEMELT::kotojel'] + (['SEFARIA_BDB::%s::igazol::%s' % sef] if sef else [])
                stat['álefes kötés, Sefaria-tétel %s' % ('van' if sef else 'nincs')] += 1
            elif a.startswith('hely:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz, tanuk = 'zarojel', 'egyeb', ['ATEMELT::egyeb']
                indok = 'a „[…]” jel a kiesett szó Sefaria szerinti helyére (szó és szám nem változik); döntés: ' + DONTES
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st
            elif a.startswith('jel:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok = 'hivatkozas'
                indok = 'a magyar „[…]” jel ki, mert az angol párja hamis jel: %s (%s)' % (meta['magyar_jel'], a[4:])
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st
                f_, q_ = kivetel_idezet(a[4:], jel.get(a[4:], {}))
                if meta.get('engedely'):
                    q_ = folyamatos_idezet(idezo, f_, q_) or q_
                tanuk = ['ATEMELT::hivatkozas', 'SEFARIA_BDB::%s::igazol::%s' % (f_, q_)]
                indok += ' | a Sefaria ugyanott folyamatos szöveget ír: „%s”' % q_
                osz = 'hivatkozas'
            else:
                azon = a
                ok = ok_norm(alap_['ok'])
                for b in meta.get('osszevont', []):
                    if b != a and not b.startswith('jel:'):
                        ok = '+'.join(dict.fromkeys(ok.split('+') + ok_norm(regi_np[b]['ok']).split('+')))
                indok = alap_['indok'].split(' | döntés: ')[0].split(' | részleges')[0]
                prov = alap_['proveniencia']
                forras = mai_np.get(a) or alap_
                ket = [x for x in forras['tanuk'].split(' ;; ') if x.startswith(('TAHOT::', 'SEFARIA_BDB::'))]
                if meta.get('tanuk'):
                    tanuk = meta['tanuk'].split(' ;; ')
                    osz = 'harmadik'
                    indok = 'harmadik alak két tanúval (átolvasás %s); a javasolt „%s” elvetve | %s' % (
                        meta['ig'], meta['rejected'], indok)
                    if meta['ig'] == 'ig-067/1':
                        indok += (' | a Sefaria nyomtatott száma itt „68:14” (nem létező hely), a hivatkozás-adata Isaiah '
                                  '66:14; a TAHOT Ézs 66:14 igazolja')
                elif uj.count(POT) != regi.count(POT):
                    tanuk, osz = ['ATEMELT::kiesesjel'], 'kiesesjel'
                elif (any(x.startswith('TAHOT::') for x in ket) and any(x.startswith('SEFARIA_BDB::') for x in ket)
                      and uj == alap_['uj']):
                    tanuk, osz = ket, 'ket_tanu'
                else:
                    osz = AT.ok_osztaly(ok)
                    tanuk = ['ATEMELT::' + osz]
                    if kell_igazolas(ok, regi, uj):
                        tanuk += igazolas(v, idezo, st, c, sz, a, regi, uj, cella, p, atolv.get(a),
                                          idezett, ket)
                        if uj.count(POT) == regi.count(POT) and (
                                not tanuk[1:] or hianyzik(tanuk[1:], regi, uj, cella) is not None):
                            potl = fed(idezo, st, regi, uj, cella[max(p - 80, 0):p + len(uj) + 80])
                            if potl and hianyzik(tanuk[1:] + potl, regi, uj, cella) is None:
                                tanuk += potl
                        hiany = hianyzik(tanuk[1:], regi, uj, cella) if tanuk[1:] else 'a sornak nincs saját tanúja'
                        if hiany:
                            bukik.append([a, 'angol' if c_t == EN else 'magyar', st, sz, osz, ok, regi, uj, hiany,
                                          'van' if tanuk[1:] else 'nincs'])
                if tanuk[0] == 'ATEMELT::egyeb' and set(AT.mssh(uj)) - set(AT.mssh(regi)):
                    tanuk += szigor_tetelek(v, idezo, st, regi, uj, cella[max(p - 250, 0):p + len(uj) + 250], tanuk)
                if (st, sz) == ('H1004', '17') or (st == 'H1004' and sz == 'sz17'):
                    # kézi hivatkozás-javítás (DT381): „Dávid háza” (H1004 + H1732) a TAHOT új verseiben; a puszta
                    # gyakori szó nem tanú, a kétszavas szerkezet az
                    for h_ in ('1Kir 12:20', '1Kir 12:26', '1Kir 13:2', '1Kir 14:8'):
                        if h_.split()[1] not in uj:
                            continue
                        w_ = v.vers[h_]
                        i_ = next(i for i in range(len(w_) - 1) if 1004 in w_[i][2] and 1732 in w_[i + 1][2])
                        q_ = ''.join(y[1] for y in w_[i_:i_ + 2]).strip()
                        if not idezo.jegyzek.idezet_megvan('TAHOT', h_, q_):
                            raise SystemExit('HIBA: H1004: %s' % h_)
                        tanuk = tanuk + ['TAHOT::%s::igazol::%s' % (h_, q_)]
                if meta.get('extra'):
                    tanuk = tanuk + [t_ for t_ in meta['extra'].split(' ;; ')
                                     if t_.startswith(('TAHOT::', 'SEFARIA_BDB::')) and t_ not in tanuk]
                if osz != 'harmadik' and osz != 'ket_tanu' and not a.startswith(('alef:', 'l8:', 'h5307:', 'par:', 'hely:', 'eng:', 'szj:', 'kcs:', 'vv:')):
                    if a in ell_mind:
                        indok += ' | a Sefaria-cikk a nyers alakot (is) írja; a helyet a vers, ill. a soronkénti átolvasás dönti el'
                    indok += ' | döntés: ' + DONTES
            stat[('marad', osz, c_t == EN)] += 1
            tanuk = rovidit(idezo, tanuk, regi, uj, cella)
            if meta.get('engedely'):
                fajta = meta['engedely']
                sefaria = [x for x in tanuk if x.startswith(('TAHOT::', 'SEFARIA_BDB::'))]
                meresre = sefaria if fajta in ('jel_folyamatos', 'ket_konyv', 'konyvcsere') else []
                baj_ = E.kapu_baj(sys.modules[__name__], v, c, t, st, regi, uj, fajta, meresre, idezo)
                if baj_:
                    raise SystemExit('HIBA: engedély: %s %s → %s: %s %s' % (st, regi, uj, baj_, meresre))
                eng_sorok.append(([c_t, c_k, MEZO[c_t], B.cella_hash(t),
                                   str(sum(1 for m_ in re.finditer('(?=%s)' % re.escape(regi), t) if m_.start() <= rs)),
                                   regi, uj, fajta, E.biz(fajta, meresre)], azon,
                                  E.hely_szoveg(idezo, st, meta, fajta, t, rs, regi, meresre, nyers, regi_np)
                                  + ''.join('; az öröklő %s: a TAHOT-versben a %s szócikk szava („%s”), a Sefaria-sor '
                                            'ugyanitt folytatja a számot' % (o_, st, next(
                                                w[1].strip() for w in v.vers[o_] if V.strong_kulcs(st) in w[2]))
                                            for o_ in meta.get('orok', []))))
            alap_sor = {'azon': azon, 'lanc': 'bdb_pr', 'fajta': 'csere', 'tabla': c_t, 'kulcs': c_k,
                        'mezo': MEZO[c_t], 'pozicio': str(p), 'regi': regi, 'uj': uj, 'ok': ok,
                        'tanuk': ' ;; '.join(tanuk), 'indok': ' '.join(indok.split()), 'proveniencia': prov,
                        'vonatkozik': ''}
            mid = jel_nelkul(regi, uj) if c_t == EN and uj.count(POT) > regi.count(POT) \
                and not AT.csak_jelet_ir(regi, uj) else regi
            if mid == regi:
                if c_t == EN and uj.count(POT) > regi.count(POT) and AT.csak_jelet_ir(regi, uj) and not a.startswith('vv:'):
                    alap_sor.update(ok='hivatkozas', tanuk='ATEMELT::kiesesjel')
                sorok.append(alap_sor)
                continue
            ok_b = b_ok(ok, regi, mid)
            o_b = AT.ok_osztaly(ok_b)
            tan_b = ['ATEMELT::' + o_b]
            if o_b in AT.IGAZOLANDO or AT.idegen_valtozas(regi, mid, ok_b):
                ket_ = [y for y in (mai_np.get(a) or alap_ or {}).get('tanuk', '').split(' ;; ')
                        if y.startswith(('TAHOT::', 'SEFARIA_BDB::'))]
                tan_b += ket_ + fed(idezo, st, regi, mid, t[max(rs - 80, 0):re_ + 80])
            sorok.append(dict(alap_sor, uj=mid, ok=ok_b, tanuk=' ;; '.join(tan_b),
                              indok=alap_sor['indok'] + ' | a „[…]” jel külön sorban'))
            sorszam[0] += 1
            sorok.append(dict(alap_sor, azon=B.azonosito('bdb_pr', sorszam[0]), regi=mid, ok='hivatkozas',
                              tanuk='ATEMELT::kiesesjel', indok='a kiesett szó helyén a „[…]” jel (%s mellől leválasztva); '
                              'döntés: %s' % (a, DONTES)))

    # a „[…] ()” 14 nyitva maradó jele (JEL_NYITVA): az indok megmondja; a szöveg nem változik
    jelolt_14 = collections.Counter()
    for r_ in sorok:
        if r_['tabla'] != EN and r_['tabla'] != HU:
            continue
        k_ = dict(z.split('=') for z in r_['kulcs'].split('|'))
        kulcs_ = (k_['strong'], k_.get('sorszam') or re.sub('^sz', '', k_['jelentes_szam']))
        if kulcs_ in JEL_NYITVA and r_['uj'].count(POT) > r_['regi'].count(POT) and '()' in r_['uj']:
            r_['indok'] += ' | ' + jel_indok(kulcs_)
            jelolt_14[kulcs_] += 1
    if set(jelolt_14) != set(JEL_NYITVA):
        raise SystemExit('HIBA: nyitva maradó jel napló sora hiányzik: %s' % sorted(set(JEL_NYITVA) - set(jelolt_14)))

    # származtatott és pótló sorok
    alap_sha = subprocess.run(['git', '-C', GY, 'rev-parse', ALAP], capture_output=True, check=True,
                              text=True).stdout.strip()
    allapot = B.Allapot(B.Tablak(GY, B.git_olvaso(GY, alap_sha)))
    ma = B.Tablak(gyoker)

    def uj_azon():
        return B.azonosito('bdb_pr', len(ki) + 1)
    ki, irt, terkep = [], set(), {}
    for r in sorok:
        regi_azon, r['azon'] = r['azon'], uj_azon()                # a beolvasztó folytonos sorszámot vár
        terkep[r['azon']] = regi_azon
        ki.append(r)
        ck = allapot.cellakulcs(r)
        if r['tabla'] == EN:
            irt.add(r['kulcs'])
        for d in allapot.lep(r):
            ki.append(B._szarmaztatott_sor(uj_azon(), 'bdb_pr', d))
            stat['forras_hash (motor)'] += 1
    # azok a szakaszok, amelyeknek minden javítása nyersre állt, de a fordításuk hash-e a javított szövegé volt: a
    # `forras_hash_potlas` csak a lánc által írt szakaszra szólhat, ezért a történet naplóba kerül (csere + visszavonás)
    rp = nyers_hely(regi_np, nyers)
    hu_t = ma.tabla(HU)
    for i in hu_t.adat_sorok():
        m_ = re.fullmatch('sz([0-9]+)', hu_t.cella(i, 'jelentes_szam'))
        if hu_t.cella(i, 'szotar') != 'BDB' or hu_t.cella(i, 'mezo') != 'forditas_hu' or not m_:
            continue
        kulcs = 'strong=%s|sorszam=%s' % (hu_t.cella(i, 'strong'), m_[1])
        d = veg[(EN, kulcs)]
        h0 = allapot.tablak.tabla(HU).cella(i, 'forras_hash')
        h1 = hu_t.cella(i, 'forras_hash')
        if kulcs in irt or h0 == h1:
            continue
        a, r_ = next((a, r_) for a, r_ in sorted(regi_np.items()) if r_['tabla'] == EN and r_['kulcs'] == kulcs
                     and nyers[(EN, kulcs)]['szoveg'][rp[a]:rp[a] + len(r_['regi'])] == r_['regi'])
        ok = ok_norm(r_['ok'])
        cs = {'azon': uj_azon(), 'lanc': 'bdb_pr', 'fajta': 'csere', 'tabla': EN, 'kulcs': kulcs, 'mezo': 'szoveg',
              'pozicio': str(rp[a]), 'regi': r_['regi'], 'uj': r_['uj'], 'ok': ok,
              'tanuk': 'ATEMELT::' + AT.ok_osztaly(ok),
              'indok': 'visszavont javítás (%s): a szakasz története a forras_hash pótlásához; döntés: %s' % (a, DONTES),
              'proveniencia': r_['proveniencia'], 'vonatkozik': ''}
        ki.append(cs)
        for d_ in allapot.lep(cs):
            ki.append(B._szarmaztatott_sor(uj_azon(), 'bdb_pr', d_))
        vv = dict(cs, azon=uj_azon(), fajta='visszavonas', regi=r_['uj'], uj=r_['regi'], tanuk='', vonatkozik=cs['azon'],
                  indok='a javítás nyersre állt: %s' % A_['ok_miert'][a])
        ki.append(vv)
        for d_ in allapot.lep(vv):
            ki.append(B._szarmaztatott_sor(uj_azon(), 'bdb_pr', d_))
        irt.add(kulcs)
        stat['visszavont csere+visszavonás pár'] += 1
    nem = []
    for tab, mezok, kulcsok in ((HU, ('forras_hash', 'megjegyzes'), HU_KULCS), (EN, ('belso_fejek',), ('strong', 'sorszam'))):
        a_, m_ = allapot.tablak.tabla(tab), ma.tabla(tab)
        for i0, i in zip(a_.adat_sorok(), m_.adat_sorok()):
            for mezo in mezok:
                x, y = a_.cella(i0, mezo), m_.cella(i, mezo)
                if x == y:
                    continue
                kulcs = '|'.join('%s=%s' % (o, m_.cella(i, o)) for o in kulcsok)
                if mezo == 'forras_hash':
                    sz_ = re.fullmatch('sz([0-9]+)', m_.cella(i, 'jelentes_szam'))
                    if not sz_ or 'strong=%s|sorszam=%s' % (m_.cella(i, 'strong'), sz_[1]) not in irt:
                        nem.append((kulcs, x, y))
                    ok = 'forras_hash_potlas'
                else:
                    ok = 'metaadat'
                ki.append({'azon': uj_azon(), 'lanc': 'bdb_pr', 'fajta': 'szarmaztatott', 'tabla': tab, 'kulcs': kulcs,
                           'mezo': mezo, 'pozicio': '0', 'regi': x, 'uj': y, 'ok': ok, 'tanuk': '',
                           'indok': 'a beolvasztás kísérő mezője (%s); döntés: %s' % (mezo, DONTES),
                           'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23'
                           % m_.cella(i, 'strong'), 'vonatkozik': ''})
                a_.ir(i0, mezo, y)
                stat[ok + ' ' + mezo] += 1
    for tab, mezok in ((EN, ('jel', 'szoveg', 'belso_fejek')), (HU, ('forditas_hu', 'forras_hash', 'megjegyzes'))):
        a_, m_ = allapot.tablak.tabla(tab), ma.tabla(tab)
        for mezo in mezok:
            if any(a_.cella(i0, mezo) != m_.cella(i, mezo) for i0, i in zip(a_.adat_sorok(), m_.adat_sorok())):
                raise SystemExit('HIBA: %s.%s nem épül újra' % (tab, mezo))
    print('forras_hash pótlás, amelynek a szakaszát a napló nem írta:', len(nem))
    fej = ('%s | lanc=bdb_pr | alap=%s | fogyasztó nem olvassa | uj_oszlop=%s:eredet | fejsor=%s'
           % (B.NAPLO_CIM, alap_sha, EN, EN))
    hosszu_ellenorzes([(s_['azon'], [s_['tanuk'], s_['indok']]) for s_ in ki], 'naplo.tsv')
    with open(os.path.join(gyoker, MAPPA, 'naplo.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join([fej, '\t'.join(B.NAPLO_OSZLOPOK)]
                          + ['\t'.join(s[o] for o in B.NAPLO_OSZLOPOK) for s in ki]) + '\n')
    ki_tsv(gyoker, 'kieg_fejlec.tsv', 'Kiegészítő sor a minőségőrnek (F241-KI23.9): új oszlop és fejsorok a táblában.',
           ['fajl', 'kulcs', 'iro', 'indok'],
           [[EN, '#fejlec', 'claude-sonnet-5-6', 'új `eredet` oszlop és gondozott fejsorok (F241-BDB1)']])
    vissza_ = {v_: k_ for k_, v_ in terkep.items()}
    ki_tsv(gyoker, 'engedelyezett_torlesek.tsv', 'Név szerint engedélyezett törlések (F241-KI23.9, a kapitány döntése, '
           '2026-12-23). | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23', list(E.OSZLOPOK),
           [s_[:9] + [vissza_[a_], h_] for s_, a_, h_ in eng_sorok])
    print('engedélylista:', len(eng_sorok), dict(collections.Counter(s_[7] for s_, _a, _h in eng_sorok)))
    for b_ in bukik:
        b_[0] = next(k_ for k_, v_ in terkep.items() if v_ == b_[0]) + ' (korábbi: %s)' % b_[0]
    ki_tsv(gyoker, 'azon_terkep.tsv', 'A végleges napló azonosítói és a korábbiak (F241-KI23.9). Az átolvasás, a vak '
           'minták, a nyitott és a tiltólista a korábbiakat használja.', ['vegleges_azon', 'korabbi_azon'],
           [list(x) for x in terkep.items()])
    bukik_fej = ['naplo_azon', 'nyelv', 'strong', 'szakasz', 'osztaly', 'ok', 'regi', 'uj', 'hiany', 'idezet']
    ki_tsv(gyoker, 'sajat_igazolas_hianya.tsv', 'Cserék, amelyeknek a saját tanúja nem fed le minden új elemet '
           '(F241-KI23.9).', bukik_fej, bukik)
    for x, y in sorted(stat.items(), key=str):
        print(x, y)
    print('saját igazolás hiányos:', len(bukik), dict(collections.Counter((b[4], b[9]) for b in bukik)))
    A_['vv_mashol'] = [x for x in vv_ki_(GY) if 'KI23.5' in x[5]]
    A_['eng_sorok'] = [(n_ + 3, s_) for n_, (s_, _a, _h) in enumerate(eng_sorok)]      # a fájlbeli sorszám
    listak(gyoker, A_, regi_np, nyers, veg, [dict(r, azon=terkep[r['azon']]) for r in sorok], ell, jel, atolv)
    ellentmondas_frissit(gyoker, terkep)
    with open(os.path.join(GY, MAPPA, 'nyitott_kotesek.tsv'), encoding='utf-8') as f:
        kot = f.read().split('\n')
    kot = [x for x in kot if '(álef áll a határon)' not in x]
    while kot and not kot[-1]:
        kot.pop()
    kot = [x for x in kot if '\trafe_maradt:' not in x]
    uj_kot = rafe_kotesek(v, gyoker, kot)
    kot += uj_kot + ['']
    print('rafe-s összetapadás a nyitott listára:', len(uj_kot))
    with open(os.path.join(gyoker, MAPPA, 'nyitott_kotesek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(kot))
    print('nyitott kötés:', sum(1 for x in kot if x and not x.startswith('#')) - 1)


def igazolas(v, idezo, st, c, sz, a, regi, uj, cella, p, x, idezett, ket):
    """A csere saját igazoló tételei; üres, ha nincs."""
    jel_ = []
    if x and x['dontes'] == 'javitott':
        s_ = re.search(r'S:([0-9a-f]+\.json)', x['tanu'])
        h = re.search(r'V:([^;]+)', x['tanu'])
        for resz in x['idezet'].split(' | '):
            cimke = resz[:2] if resz[:2] in ('S:', 'V:') else ''
            q = ' '.join((resz[2:] if cimke else resz).split()).strip('„” ')
            if not q or ';;' in q or '::' in q:
                continue
            hely = tk(h[1].strip()) if h else ''
            # a címke nélküli idézet lehet a versé vagy a szócikké: az számít, ahol a tanúkapu megtalálja
            if cimke != 'S:' and hely and idezo.jegyzek.idezet_megvan('TAHOT', hely, q):
                jel_.append('TAHOT::%s::igazol::%s' % (hely, q))
            elif cimke != 'V:' and s_ and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', s_[1], q):
                jel_.append('SEFARIA_BDB::%s::igazol::%s' % (s_[1], q))
        # ha a vers meg van nevezve, de az idézet nem szó szerinti: a szócikk szavának versbeli alakja
        if h and not any(t.startswith('TAHOT::') for t in jel_) and h[1].strip() in v.vers:
            k = V.strong_kulcs(st)
            q = versreszlet(v, x, h[1].strip(), k) or ('' if gyakori(v, st) else
                                                       next((w[1].strip() for w in v.vers[h[1].strip()] if k in w[2]), ''))
            if q and idezo.jegyzek.idezet_megvan('TAHOT', tk(h[1].strip()), q):
                jel_.append('TAHOT::%s::igazol::%s' % (tk(h[1].strip()), q))
    jel_ += [t for t in ket if t not in jel_]
    if jel_ and hianyzik(jel_, regi, uj, cella) is None:
        return jel_
    ra = D.resz(cella[:p] + regi + cella[p + len(uj):], p, regi, len(regi), v.konyv)[1]
    ua = D.resz(cella, p, uj, len(uj), v.konyv)[1]
    hr = {x_[2:] for x_ in ra if x_.startswith('R:')}
    hu_ = {x_[2:] for x_ in ua if x_.startswith('R:')} - hr
    verz = idezett(c, st, sz, regi, uj, cella, p)
    tamogatott = bool(x and x['dontes'] == 'javitott') or idezo.sef.helyen(st, cella, p, regi, uj) or \
        v.proba(st, verz, regi, uj, cella[max(p - 300, 0):p], cella[p + len(uj):p + len(uj) + 12])['eredmeny'] == 'uj'
    if not tamogatott:
        return jel_
    tet = idezo.tahot_tetelek(st, regi, uj, cella, verz, hu_, hr - hu_)
    for t in ([], tet):
        for n in range(1, len(t) + 1):
            if hianyzik(jel_ + t[:n], regi, uj, cella) is None:
                return jel_ + t[:n]
    sef = idezo.sefaria_tetel(st, regi, uj, cella, hu_)
    if sef:
        return jel_ + [sef]
    for n in range(len(tet) + 1):
        for extra in ([idezo.sefaria_tetel(st, regi, uj, cella, set())] if n == 0 else []):
            if extra and hianyzik(jel_ + [extra], regi, uj, cella) is None:
                return jel_ + [extra]
    return jel_ + tet


def jel_kivetelek(gyoker, kiv):
    """Az 50. szabály névszerinti listája: csak a kapu által ténylegesen jelzett helyek (nem illeszkedő sor sértés),
    mindegyik egy kivételhez kötve. A kapu kódja a mi águnké (eszkozok/bdb_rokon_kieses.py)."""
    sys.path.insert(0, os.path.join(GY, 'eszkozok'))
    import bdb_rokon_kieses as RK
    helyek = []
    for strong, n, t in RK.KK.gondozott_sorok(gyoker):
        for h in RK.en_helyek(t):
            if h[3] in ('arva', 'glossza', 'hamis_jelolt'):
                helyek.append((strong, str(n), 'angol', t, h[0]))
        for m in RK.EN_TAPADT_JELOLT.finditer(t):
            helyek.append((strong, str(n), 'angol', t, m.start()))
    for x in olvas_fajl(os.path.join(gyoker, HU)).split('\n'):
        m_ = x.rstrip('\r').split('\t')
        if m_[0] == 'BDB' and m_[7] != 'elavult':
            for m in RK._hu_arva_helyek(m_[6]):
                helyek.append((m_[1], re.sub(r'^sz(?=\d)', '', m_[3]), 'magyar', m_[6], m.start()))
    indok = {}
    for st, sz, ny, _alak, ok, idez in kiv:
        indok.setdefault((st, sz, ny), (ok, idez))
        indok.setdefault((st, ny), (ok, idez))
    ki, kivul = [], []
    for st, sz, ny, t, poz in helyek:
        alak = t[max(poz - 12, 0):poz + 28]
        ok = indok.get((st, sz, ny)) or (indok.get((st, ny)) if sz == 'teljes' else None)
        if ok:
            ki.append([st, sz, ny, alak, ok[0], ok[1]])
        else:
            kivul.append((st, sz, ny, alak))
    ki_tsv(gyoker, 'jel_kivetelek.tsv', 'Az 50. szabály név szerinti kivételei (F241-KI23.9): jel nélkül álló hely, '
           'ahol a forrásban nincs kiesett szó. Egy sor egy helyet ment. | forras=archivum/bdb_egyreteg/veglegesit.py',
           ['strong', 'szakasz', 'nyelv', 'alak', 'ok', 'idezet'], ki)
    print('50. szabály: jelzett hely', len(helyek), 'kivétellel fedett', len(ki), 'fedetlen', len(kivul), kivul[:8])


def nyers_hely(regi_np, nyers):
    """{azon: a csere helye a nyers cellában}."""
    cellak, ki = collections.defaultdict(list), {}
    for a, r in regi_np.items():
        cellak[(r['tabla'], r['kulcs'])].append(a)
    for l in cellak.values():
        e = 0
        for a in sorted(l, key=lambda a: int(regi_np[a]['pozicio'])):
            ki[a] = int(regi_np[a]['pozicio']) - e
            e += len(regi_np[a]['uj']) - len(regi_np[a]['regi'])
    return ki


def nyitott_jelek(veg, A_):
    """A 22 jel (a nyelvnév után áll, a kiesés helye odébb) és az 5 visszakerült jel, név szerint."""
    ki = []
    for (st, sz), (en_f, _hu) in sorted(JEL_HELY.items()):
        t = veg[(EN, 'strong=%s|sorszam=%s' % (st, sz))]['szoveg']
        alak = POT + ' ' + en_f
        if alak not in t:
            print('  nyitott jel: nincs a várt alak:', st, sz, alak)
        ki.append(['angol', st, sz, alak if alak in t else POT, en_f + ' ' + POT, 'jel_hely', 'a jel a nyelvnév után áll, '
                   'a kiesett szó helye a Sefaria szerint a megadott szavak után van (az 50. szabály csak a nyelvnév utáni '
                   'jelet fogadja el); nyitva', '-', '', ''])
    s = olvas_fajl(os.path.join(GY, MAPPA, 'valoszinu_hamis_jel.tsv')).rstrip('\n').split('\n')[2:]
    l8 = {m['azon']: uj for _t, _k, l in A_['vegso'] for _a, _z, uj, m in l}
    for x in s:
        st, sz, ok = x.split('\t')
        a = re.search(r'bdb_pr-\d+', ok)[0]
        if a not in l8:
            print('  visszakerült jel nincs a végső listában:', st, sz, a)
            continue
        uj = l8[a]
        ki.append(['angol', st, sz, uj, uj.replace(' ' + POT, '').replace(POT, ''), 'jel_hamis_gyanu',
                   'visszakerült jel, valószínűleg hamis: ' + ok, a, '', ''])
    return ki


def vv_ki_(gy):
    """A `vesszo_jel.tsv` sorai (a `lista` írja)."""
    return [x.split('\t') for x in olvas_fajl(os.path.join(gy, MAPPA, 'vesszo_jel.tsv')).rstrip('\n').split('\n')[2:]]


def nyitott_jel14(veg):
    ki = []
    for st, sz in JEL_NYITVA:
        ok = 'jel_pontatlan' if (st, sz) in JEL_PONTATLAN else 'jel_nem_igazolt'
        t = veg[(EN, 'strong=%s|sorszam=%s' % (st, sz))]['szoveg']
        if '[…] ()' not in t:
            raise SystemExit('HIBA: jel: %s %s: nincs „[…] ()”' % (st, sz))
        ki.append(['angol', st, sz, '[…] ()', '()', ok, jel_indok((st, sz)), '-', '', ''])
        # a magyar pár: a sz<n> sor, ennek híján a `teljes`; a nyelvnév a jel előtt
        alak = {'H5973': 'ᵑ7 szír […]', 'H5564': 'etióp […]'}.get(st, 'arab […]')
        sorai = {d['jelentes_szam']: d['forditas_hu'] for c, d in veg.items() if c[0] == HU and d['strong'] == st}
        jsz = 'sz' + sz if 'sz' + sz in sorai else 'teljes'
        if alak not in sorai.get(jsz, ''):
            raise SystemExit('HIBA: jel (magyar): %s %s: nincs „%s”' % (st, jsz, alak))
        ki.append(['magyar', st, sz if jsz != 'teljes' else 'teljes', alak, alak.replace(' […]', ''), ok,
                   jel_indok((st, sz)), '-', '', ''])
    for ny_, cella in (('angol', veg[(EN, 'strong=H8548|sorszam=8')]['szoveg']),
                       ('magyar', next(d['forditas_hu'] for c, d in veg.items() if c[0] == HU and d['strong'] == 'H8548'
                                       and 'Neh 10:35' in d['forditas_hu']))):
        if 'Neh 10:35' not in cella:
            raise SystemExit('HIBA: H8548: nincs „Neh 10:35”')
        sz_ = '8' if ny_ == 'angol' else next(d['jelentes_szam'].replace('sz', '') for c, d in veg.items()
                                              if c[0] == HU and d['strong'] == 'H8548' and 'Neh 10:35' in d['forditas_hu'])
        ki.append([ny_, 'H8548', sz_, 'Neh 10:35', 'Neh 10:34', 'versszam', 'a kettőzött „Neh” törölve; a 10:35 versszám '
                   'nyitva, javasolt 10:34, KI23.5', '-', 'Neh 10:34', ''])
    return ki


def nyitott_egyeb(veg):
    t = veg[(EN, 'strong=H0411|sorszam=2')]['szoveg']
    alak = 'Deut 93:3'
    if alak not in t:
        raise SystemExit('HIBA: H0411: nincs „%s”' % alak)
    return [['angol', 'H0411', '2', alak, '93:3', 'felirat_szam', 'a „93:3” a CIS-felirat száma, nem bibliai hely; a „Deut” '
             '(a magyarban „Zsolt”) egyaránt téves; nyitva', '-', '', '']]


def listak(gyoker, A_, regi_np, nyers, veg, sorok, ell, jel, atolv):
    """nyitott_cserek.tsv, jel_kivetelek.tsv, elutasitott_cserek.tsv, az összegző tábla."""
    elo = set()
    for _t, _k, l in A_['vegso']:
        for rs, re_, uj, m in l:
            elo.add(m['azon'])
            elo |= set(m.get('osszevont', []))
    harm_elvetett = {m['azon']: m for _t, _k, l in A_['vegso'] for *_y, m in l if m.get('rejected')}
    kulcs_of_ = lambda r: dict(z.split('=') for z in r['kulcs'].split('|'))
    nyitott, tilt = [], []
    mai_hely_ = nyers_hely(regi_np, nyers)
    for a, r in sorted(regi_np.items()):
        if a in elo and a not in harm_elvetett:
            continue
        k = kulcs_of_(r)
        nyelv = 'angol' if r['tabla'] == EN else 'magyar'
        sz = k.get('sorszam') or k['jelentes_szam'].replace('sz', '')
        if a in harm_elvetett:
            miert, forras = 'harmadik alak került be helyette', 'atolvasas.tsv %s' % harm_elvetett[a]['ig']
        else:
            miert = A_['ok_miert'][a]
            forras = ('vak minta' if a in A_['rontott'] else 'jel_igen_eset.tsv' if a in A_['kivetel']
                      else 'atolvasas.tsv' if a in atolv else 'ellentmondas.tsv' if a in ell
                      else 'sajat_igazolas_nelkul.tsv' if a in A_['forced'] else 'a döntés (2026-12-23)')
            if miert == 'mai':
                miert = 'nyersen maradt (a szerkesztő döntése, 2026-12-23)'
            if a in ell:
                miert += '; ellentmondó hely, a vers nem az új alakot igazolja'
        jav = A_['javasolt'].get(a)
        mai_alak = r['regi']
        if a in harm_elvetett:
            mai_alak = next(uj for _t, _k, l in A_['vegso'] for _a, _z, uj, m in l if m is harm_elvetett[a])
        megoldott = (VJ.VESSZO.search(r['regi']) and not VJ.VESSZO.search(r['uj']) and any(
            m['azon'].startswith('vv:') and rs < mai_hely_[a] + len(r['regi']) and mai_hely_[a] < re_
            for t_, k_, l in A_['vegso'] if (t_, k_) == (r['tabla'], r['kulcs']) for rs, re_, _u, m in l))
        if not megoldott:
            nyitott.append([nyelv, k['strong'], sz, mai_alak, r['uj'], r['ok'], miert, a,
                            jav[0] if jav else '', jav[1] if jav else ''])
        tilt.append([r['tabla'], r['kulcs'], MEZO[r['tabla']], r['regi'], r['uj'], miert, forras, a])
    for st_, jsz, mai_, elv, a_, ok_ in A_.get('magyar_nyers', []):
        nyitott.append(['magyar', st_, jsz.replace('sz', ''), mai_, elv, 'hivatkozas',
                        ('a Sefaria idézete maga is szóhiányos („comp. Arabic swallow”), a jel marad' if st_ == 'H1639' else
                         'a jelkivétel magyar oldala: a törlésnek nincs saját idézete, a jel marad (%s)' % ok_), a_,
                        '', ''])
    # ahol a nyitott helyet más (két tanús, pár-, jel-) csere is érinti, a `mai_alak` a mai szakasz
    mai_hely = nyers_hely(regi_np, nyers)
    intervallum = {(t_, k_): l for t_, k_, l in A_['vegso']}
    for x in nyitott:
        a = x[7]
        r = regi_np[a]
        c = (r['tabla'], r['kulcs'])
        mai = veg[c][MEZO[c[0]]]
        cella_ = ' '.join(y for y in (veg[c].get('jel', ''), mai) if y)
        if x[3] in cella_ or (x[0] == 'magyar' and r['tabla'] == EN):
            continue
        t = nyers[c][MEZO[c[0]]]
        rs_, re2 = mai_hely[a], mai_hely[a] + len(r['regi'])
        lista_ = [y for y in intervallum.get(c, [])]
        for y in lista_:
            if y[0] < re2 and rs_ < y[1]:
                rs_, re2 = min(rs_, y[0]), max(re2, y[1])
        eltol = lambda q: q + sum(len(y[2]) - (y[1] - y[0]) for y in lista_ if y[1] <= q)
        x[3] = mai[eltol(rs_):eltol(re2)]
        x[6] += ' (a helyet más javítás is érinti)'
    nyitott += nyitott_jelek(veg, A_) + nyitott_egyeb(veg) + nyitott_jel14(veg)
    for _all, ny_, st_, kulcs_, korny, megj in A_['vv_mashol']:
        sz_ = re.sub('^sz', '', kulcs_)
        if ny_ == 'en':
            cella = veg[(EN, 'strong=%s|sorszam=%s' % (st_, sz_))]['szoveg']
        else:
            cella = next(d['forditas_hu'] for c, d in veg.items() if c[0] == HU and d['strong'] == st_
                         and d['jelentes_szam'] == kulcs_)
        m_ = min(VJ.VESSZO.finditer(korny), key=lambda m: abs(m.start() - 30))   # a környezet a hely előtt 30 jel
        alak = korny[korny.rfind(' ', 0, m_.start()) + 1:m_.end()]
        if alak not in cella:
            raise SystemExit('HIBA: kiesés-hely: %s %s: nincs „%s”' % (st_, kulcs_, alak))
        nyitott.append(['angol' if ny_ == 'en' else 'magyar', st_, sz_, alak, alak, 'kieses_hely', megj, '-', '', ''])
    nyitott += [['angol' if ny_ == 'en' else 'magyar', st_, sz_, regi_, uj_, 'konyvcsere', 'a két tanú (Sefaria ugyanott + '
                 'TAHOT célvers) nincs meg: nyers, nyitva' + ('; gazda: KI23.5' if st_ == 'H1962' else ''), '-', '', '']
                for ny_, st_, sz_, regi_, uj_, _baj in A_['kcs_nyers']]
    ki_tsv(gyoker, 'nyitott_cserek.tsv', 'Elvetett, nyitott BDB-cserék (F241-KI23.9): a mai alak a nyers, ill. a két '
           'tanúval beírt harmadik alak. | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23',
           ['nyelv', 'strong', 'szakasz', 'mai_alak', 'elvetett_alak', 'osztaly', 'ok', 'naplo_azon', 'javasolt_alak',
            'tanu_idezet'], nyitott)
    # ha ugyanaz a csere ugyanabban a cellában máshol jogos (pl. „Hab” → „Psa” egy zsoltárlistában), az elvetett sor a
    # helyet a nyers szöveg következő szavaival együtt nevezi meg
    elok = {(s['tabla'], s['kulcs'], s['mezo'], s['regi'], s['uj']) for s in sorok}
    hely = nyers_hely(regi_np, nyers)
    bovitve = 0
    for x in tilt:
        a = x.pop()
        t = nyers[(x[0], x[1])][x[2]]
        veg_ = hely[a] + len(x[3])
        regi_, uj_ = x[3], x[4]
        while tuple(x[:3]) + (regi_, uj_) in elok and veg_ < len(t):
            m = re.compile(r'\s*\S+').match(t, veg_)
            regi_, uj_, veg_ = regi_ + m[0], uj_ + m[0], m.end()
        if regi_ != x[3]:
            x[3], x[4] = regi_, uj_
            x[5] += ' (a hely a következő szavakkal együtt azonosítva)'
            bovitve += 1
    # a rövid, a cellában többször álló tiltott alak a hely következő szavaival együtt egyértelmű (a kapu a
    # környezettel vet össze)
    for x in tilt:
        t = nyers[(x[0], x[1])][x[2]]
        if len(x[3]) < 16 and t.count(x[3]) > 1:
            a_ = next((a for a, r in regi_np.items() if (r['tabla'], r['kulcs']) == (x[0], x[1]) and r['regi'] == x[3]
                       and r['uj'] == x[4]), None)
            if a_ is None:
                continue
            veg_ = hely[a_] + len(x[3])
            kezd = hely[a_]
            while t.count(t[kezd:veg_]) > 1:
                m = re.compile(r'\s*\S+').match(t, veg_)
                if not m:
                    break
                veg_, x[3], x[4] = m.end(), x[3] + m[0], x[4] + m[0]
                if '(a hely a következő' not in x[5]:
                    x[5] += ' (a hely a következő szavakkal együtt azonosítva)'
                    bovitve += 1
    szoveg = {}
    for x in tilt:
        szoveg.setdefault((x[0], x[1], x[2]), nyers[(x[0], x[1])][x[2]])
    for _kor in range(12):
        rows = [dict(zip(AT.TILTO_OSZLOPOK, x)) for x in tilt]
        talalt = tilto_el(rows, sorok)
        if not talalt:
            break
        for t_, _azonok in talalt:
            x = tilt[rows.index(t_)]
            t = szoveg[(x[0], x[1], x[2])]
            a_ = next(a for a, r in regi_np.items() if (r['tabla'], r['kulcs']) == (x[0], x[1])
                      and x[3].startswith(r['regi']) and t[hely[a]:hely[a] + len(x[3])] == x[3])
            veg_ = hely[a_] + len(x[3])
            m = re.compile(r'\s*\S+').match(t, veg_)
            if not m:
                raise SystemExit('HIBA: tiltólista: nem bővíthető: %s' % x)
            x[3], x[4] = x[3] + m[0], x[4] + m[0]
            if '(a hely a következő' not in x[5]:
                x[5] += ' (a hely a következő szavakkal együtt azonosítva)'
                bovitve += 1
    print('tiltólista: környezettel bővített sor', bovitve, 'maradt találat', len(tilto_el(
        [dict(zip(AT.TILTO_OSZLOPOK, x)) for x in tilt], sorok)))
    # a jelkivételek magyar oldala: a jel visszaírása tiltott; a hely a cellában egyértelmű szakasszal
    for c_t, c_k, l in A_['vegso']:
        for rs, re_, uj, m in l:
            if not m['azon'].startswith('jel:'):
                continue
            t, mai = nyers[(c_t, c_k)][MEZO[c_t]], veg[(c_t, c_k)][MEZO[c_t]]
            j_ = t.find(POT, rs)
            q = max(t.rfind(' ', 0, max(j_ - 1, 0)) + 1, 0)
            while q and mai.count(t[q:j_].rstrip()) > 1:
                q = t.rfind(' ', 0, q - 1) + 1
            elott = t[q:j_].rstrip()
            tilt.append([c_t, c_k, MEZO[c_t], elott, elott + ' ' + POT, 'jel kivétel (a magyar oldal): ' + m['magyar_jel'],
                         'jel_igen_eset.tsv'])
    # a kapu a nyers és a végső szöveg nettó eltérését méri: ahol a helyen két tanús harmadik alak áll, amely a
    # tiltott változás egy részét is elvégzi, a listasor nem mérhető; az ilyen sor lekerül, név szerint feljegyezve
    harmas = [(t_, k_, rs, re_, m) for t_, k_, l in A_['vegso'] for rs, re_, _u, m in l
              if (m.get('tanuk') and not m['azon'].startswith('vv:'))
              or (m.get('engedely') and m['azon'].startswith('eng:'))]
    marad_, lekerul, elter = [], [], []
    for x in tilt:
        t, mai = nyers[(x[0], x[1])][x[2]], veg[(x[0], x[1])][x[2]]
        hh = AT.tilto_el(dict(zip(AT.TILTO_OSZLOPOK, x)), t, mai)
        if hh is None:
            raise SystemExit('HIBA: tiltólista: a `regi` nem áll a nyersben: %s' % x)
        kezd = [m_.start() for m_ in re.finditer(re.escape(x[3]), t)]
        erint = [m for t_, k_, rs, re_, m in harmas for p_ in kezd
                 if (t_, k_) == (x[0], x[1]) and rs < p_ + len(x[3]) and p_ < re_]
        if hh and erint:
            st_ = x[1].split('|')[0].split('=')[-1] if x[0] == EN else x[1].split('|')[1].split('=')[1]
            ok_ = x[5]
            tanus = [m['tanuk'] for m in erint if not m.get('engedely')
                     and 'TAHOT::' in m.get('tanuk', '') and 'SEFARIA_BDB::' in m['tanuk']]
            if ok_.startswith('saját igazolás nélkül') and tanus:
                ok_ = 'harmadik alak áll a helyen, két tanúval: ' + tanus[0]
            elif any(m.get('engedely') for m in erint):
                ok_ = 'engedélyezett csere áll a helyen (%s); korábbi ok: %s' % (
                    next(m['engedely'] for m in erint if m.get('engedely')), ok_)
            eng_ = '-'
            if any(m.get('engedely') for m in erint):
                sajat = [(n_, s_) for n_, s_ in A_['eng_sorok'] if s_[:3] == x[:3]]
                if len(sajat) != 1:
                    elter.append((st_, x[1], x[3], x[4], [(n_, s_[5], s_[6]) for n_, s_ in sajat]))
                else:
                    eng_ = '%d: %s → %s (%s)' % (sajat[0][0], sajat[0][1][5], sajat[0][1][6], sajat[0][1][7])
            lekerul.append([st_, 'angol' if x[0] == EN else 'magyar', x[3], x[4], ok_, eng_])
        else:
            marad_.append(x)
    tilt = marad_
    for y in elter:
        print('  TILTÓLISTA-ELTÉRÉS (nem pontosan egy engedélysor):', y)
    if elter and '--elter-mehet' not in sys.argv:
        raise SystemExit('HIBA: tiltólista: %d levett sorhoz nem pontosan egy engedélysor tartozik' % len(elter))
    ki_tsv(gyoker, 'listak/tilto_lekerult.tsv', 'A tiltólistáról lekerült sorok: a helyen két tanús harmadik alak áll '
           '(F241-KI23.9).', ['strong', 'nyelv', 'tiltott_regi', 'tiltott_uj', 'ok', 'engedelysor'], lekerul)
    print('tiltólistáról lekerült (harmadik alak áll a helyen):', len(lekerul), [(y[0], y[1]) for y in lekerul])
    ki_tsv(gyoker, 'elutasitott_cserek.tsv', 'Tiltólista (F241-KI23.9): elvetett cserék; egy sem lehet élő naplósor.',
           ['tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'forras'], tilt)
    tiltott = {tuple(x[:5]) for x in tilt}
    metszet = [s for s in sorok if (s['tabla'], s['kulcs'], s['mezo'], s['regi'], s['uj']) in tiltott]
    print('tiltólista:', len(tilt), 'metszet az élő cserékkel:', len(metszet), [s['azon'] for s in metszet[:8]])

    kiv = []
    for a, ok in sorted(A_['kivetel'].items()):
        r = regi_np[a]
        k = kulcs_of_(r)
        x = jel.get(a, {})
        kiv.append([k['strong'], k['sorszam'], 'angol', r['uj'], ok, x.get('sefaria_idezet', '')])
    for kulcs, a, ok, idez in A_['magyar_ki']:
        k = dict(z.split('=') for z in kulcs.split('|'))
        kiv.append([k['strong'], k['jelentes_szam'].replace('sz', ''), 'magyar', idez, ok,
                    jel.get(a, {}).get('sefaria_idezet', '')])
    ki_tsv(gyoker, 'jel_kivetelek_mind.tsv', 'A „[…]” jel minden kivétele (F241-KI23.9): a jel nem került vissza, a '
           'magyarból kikerült; az 50. szabály mentességi listája a jel_kivetelek.tsv.',
           ['strong', 'szakasz', 'nyelv', 'alak', 'ok', 'idezet'], kiv)
    jel_kivetelek(gyoker, kiv)

    # magyar jel nélkül maradt helyek
    hu_nelkul = []
    for a, x in sorted(jel.items()):
        if a in elo and x['a_magyarban_all_e_jel'] != 'igen':
            hu_nelkul.append([x['strong'], x['szakasz'], a, x['kornyezet']])
    ki_tsv(gyoker, 'jel_magyar_nelkul.tsv', 'Visszaírt angol jelek, amelyeknek a magyarban nincs párja (F241-KI23.9).',
           ['strong', 'szakasz', 'naplo_azon', 'angol_kornyezet'], hu_nelkul)

    # összegző tábla
    st = collections.defaultdict(collections.Counter)

    def oszt(ok, regi, uj):
        o = AT.ok_osztaly(ok_norm(ok))
        return o
    mai_azon = {r['azon'] for r in naplo_sorok(git(KIND, MAPPA + 'naplo.tsv'))}
    nem_igazolt = 0
    for s in sorok:
        ny = 'angol' if s['tabla'] == EN else 'magyar'
        if 'NEM IGAZOLT' in s['indok']:
            nem_igazolt += 1
            continue
        if s['tanuk'].startswith('ATEMELT::kiesesjel'):
            st[('kiesesjel', ny)]['jel kivétel' if s['uj'].count(POT) < s['regi'].count(POT)
                                  else 'marad' if s['azon'] in mai_azon else 'jel visszaírva'] += 1
        else:
            o = oszt(s['ok'], s['regi'], s['uj'])
            st[(o, ny)]['harmadik' if s['indok'].startswith('harmadik alak') else 'marad'] += 1
    for a, r in regi_np.items():
        if a in elo:
            continue
        ny = 'angol' if r['tabla'] == EN else 'magyar'
        if a in A_['kivetel']:
            st[('kiesesjel', ny)]['jel kivétel'] += 1
        else:
            st[(oszt(r['ok'], r['regi'], r['uj']), ny)]['nyers'] += 1
    for kulcs, _a, _ok, _i in A_['magyar_ki']:
        pass
    oszlopok = ('marad', 'nyers', 'harmadik', 'jel visszaírva', 'jel kivétel')
    md = ['## A végleges állapot (2026-12-23)', '',
          'scope=naplo.tsv, nyitott_cserek.tsv, jel_kivetelek.tsv | forras=archivum/bdb_egyreteg/veglegesit.py | '
          'ts=2026-12-23', '',
          '| osztály | nyelv | megmaradt | nyersre | harmadik alakkal javított | jel visszaírva | jel kivétel |',
          '|---|---|---|---|---|---|---|']
    ossz = collections.Counter()
    for (o, ny), c in sorted(st.items()):
        md.append('| %s | %s | %s |' % (o, ny, ' | '.join(str(c[k]) for k in oszlopok)))
        for k in oszlopok:
            ossz[(ny, k)] += c[k]
    for ny in ('angol', 'magyar'):
        md.append('| **összes** | %s | %s |' % (ny, ' | '.join('**%d**' % ossz[(ny, k)] for k in oszlopok)))
    md += ['', 'Nem igazolt „[…]” jel (nincs Sefaria-szócikk, a D79 alapján marad; a táblázat nem számolja, nyitva, '
           'KI23.5): %d naplósor, %d hely (%s).' % (nem_igazolt, len(JEL_IGAZOLATLAN),
                                                  ', '.join('%s sz%s' % x for x in JEL_IGAZOLATLAN))]
    md += ['', 'A magyar „jel kivétel” oszlop a magyarból kivett jelet hordozó naplósorokat számolja. Visszaírt angol '
           'jel magyar pár nélkül: %d (`jel_magyar_nelkul.tsv`). Tiltólista: `elutasitott_cserek.tsv` (%d sor).'
           % (len(hu_nelkul), len(tilt)), '', 'Az alábbi szakaszok a korábbi állapotok mérései.', '']
    with open(os.path.join(GY, MAPPA, 'naplo_osszegzes.md'), encoding='utf-8') as f:
        s_ = f.read()
    s_ = git(KIND, MAPPA + 'naplo_osszegzes.md')
    cim, _, tobbi = s_.partition('\n')
    with open(os.path.join(gyoker, MAPPA, 'naplo_osszegzes.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(cim + '\n\n' + '\n'.join(md) + tobbi)
    print('\n'.join(md[4:]))


if __name__ == '__main__':
    if os.environ.get('PYTHONHASHSEED') != '0':     # a tanúidézet választása halmaz-sorrendfüggő: a napló így ismételhető
        os.environ['PYTHONHASHSEED'] = '0'
        os.execv(sys.executable, [sys.executable] + sys.argv)
    if sys.argv[1] == 'naplo':
        naplo(sys.argv[sys.argv.index('--gyoker') + 1])
    elif sys.argv[1] == 'lista':
        lista()
    elif sys.argv[1] == 'beir':
        beir(sys.argv[sys.argv.index('--gyoker') + 1])
