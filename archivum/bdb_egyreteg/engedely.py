#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): a név szerint engedélyezett törlések (a kapitány döntése, 2026-12-23) és a saját tanúik.

A `veglegesit.py lista` ezeket törlő cserének írja be; a `naplo` az `engedelyezett_torlesek.tsv`-t ebből állítja elő.
Minden tétel puszta törlés: az `uj` a `regi`-ből karakterek kihagyásával áll elő.
"""
import importlib.util
import json
import os
import re
import sys

KAPU = os.path.expanduser('~/wt-ki23-9-kapu/eszkozok/beolvaszto/atemelt.py')     # csak olvasva
_kapu = []
ISMETLES = 'ismétlés'
HAMIS_BIZONYITEK = 'D79: ismert hamis jel (dontes_elokeszites.md)'
OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'cella_hash', 'elofordulas', 'regi', 'uj', 'fajta', 'bizonyitek', 'naplo_azon',
            'hely_ellenorzes')

EN, HU = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'

# (nyelv, strong, szakasz|None, regi, uj, fajta, (megmaradó vers, TAHOT-vers, héber váz) | None)
# `kettozott_konyv`: ugyanaz a könyv kétszer; `ket_konyv`: két különböző könyv, a megmaradót tanú igazolja. A héber váz
# csak ott áll, ahol a versben nem a szócikk Strong-száma, hanem a mellette idézett szóalakja a tanú (utaló sorok).
TORLES = [
    ('en', 'H0047', '4', 'Psalm Psa 78:25', 'Psa 78:25', 'kettozott_konyv', None),
    ('en', 'H2658', '3', 'Job Job 39:21', 'Job 39:21', 'kettozott_konyv', None),
    ('en', 'H2898', '14', 'Psalm Psa 31:20', 'Psa 31:20', 'kettozott_konyv', None),
    ('en', 'H3467', '11', 'Psalm Psa 44:7', 'Psa 44:7', 'kettozott_konyv', None),
    ('en', 'H3491', '5', 'Job Job 41:21', 'Job 41:21', 'kettozott_konyv', None),
    ('en', 'H5384', '2', 'Gen Genesis 32:33', 'Gen 32:33', 'kettozott_konyv', None),
    ('en', 'H5930', '3', 'Neh Neh 10:34', 'Neh 10:34', 'kettozott_konyv', None),
    ('en', 'H8128', '4', 'Dan Dan 3:28', 'Dan 3:28', 'kettozott_konyv', None),
    ('en', 'H8128', '8', 'Dan Dan 2:21', 'Dan 2:21', 'kettozott_konyv', None),
    ('en', 'H8548', '8', 'Neh Neh 10:35', 'Neh 10:35', 'kettozott_konyv', None),
    ('en', 'H8581', '7', 'Job Job 19:19', 'Job 19:19', 'kettozott_konyv', None),
    ('hu', 'H0040', None, 'zsoltár Zsolt 34:1', 'Zsolt 34:1', 'kettozott_konyv', None),
    ('hu', 'H0982', None, 'Psalm Zsolt 33:21', 'Zsolt 33:21', 'kettozott_konyv', None),
    ('hu', 'H3781', None, 'Paslm Zsolt 74:6', 'Zsolt 74:6', 'kettozott_konyv', None),
    ('hu', 'H4383', None, 'Paslm Zsolt 119:165', 'Zsolt 119:165', 'kettozott_konyv', None),
    ('en', 'H0040', '4', 'Psalm Gen 34:1', 'Psalm 34:1', 'ket_konyv', ('Zsolt 34:1', 'Zsolt 34:1', None)),
    ('en', 'H0319', '3', 'Psalm Eccl 139:9', 'Psalm 139:9', 'ket_konyv', ('Zsolt 139:9', 'Zsolt 139:9', None)),
    ('en', 'H0430', '6', 'Psalm Job 97:7', 'Psalm 97:7', 'ket_konyv', ('Zsolt 97:7', 'Zsolt 97:7', None)),
    ('en', 'H0689', '3', 'Amos Deut 8:8', 'Amos 8:8', 'ket_konyv', ('Ám 8:8', 'Ámós 8:8', 'אר')),
    ('en', 'H0974', '7', 'Psalm Zech 26:2', 'Psalm 26:2', 'ket_konyv', ('Zsolt 26:2', 'Zsolt 26:2', None)),
    ('en', 'H0974', '8', 'Psalm Jer 95:9', 'Psalm 95:9', 'ket_konyv', ('Zsolt 95:9', 'Zsolt 95:9', None)),
    ('en', 'H0982', '11', 'Psalm Amos 33:21', 'Psalm 33:21', 'ket_konyv', ('Zsolt 33:21', 'Zsolt 33:21', None)),
    ('en', 'H1310', '3', 'Joel 1Sam 4:13', 'Joel 4:13', 'ket_konyv', ('Jóel 4:13', 'Jóel 3:13', None)),
    ('en', 'H1740', '4', 'Songs 2Chr 4:6', '2Chr 4:6', 'ket_konyv', ('2Krón 4:6', '2Krón 4:6', None)),
    ('en', 'H2505', '17', 'Joel 1Chr 4:2', 'Joel 4:2', 'ket_konyv', ('Jóel 4:2', 'Jóel 3:2', None)),
    ('en', 'H2595', '7', 'Psalm 2Sam 57:5', 'Psalm 57:5', 'ket_konyv', ('Zsolt 57:5', 'Zsolt 57:5', None)),
    ('en', 'H2617', '23', 'Psalm Isa 89:50', 'Psalm 89:50', 'ket_konyv', ('Zsolt 89:50', 'Zsolt 89:50', None)),
    ('en', 'H2742', '5', 'Joel Dan 4:14', 'Joel 4:14', 'ket_konyv', ('Jóel 4:14', 'Jóel 3:14', None)),
    ('en', 'H3092', '12', 'Joel 1Chr 4:2', 'Joel 4:2', 'ket_konyv', ('Jóel 4:2', 'Jóel 3:2', None)),
    ('en', 'H3336', '5', 'Psalm Hab 103:14', 'Psalm 103:14', 'ket_konyv', ('Zsolt 103:14', 'Zsolt 103:14', None)),
    ('en', 'H3781', '2', 'Paslm Jer 74:6', 'Paslm 74:6', 'ket_konyv', ('Zsolt 74:6', 'Zsolt 74:6', None)),
    ('en', 'H3782', '4', 'Paslm Isa 107:12', 'Paslm 107:12', 'ket_konyv', ('Zsolt 107:12', 'Zsolt 107:12', None)),
    ('en', 'H3782', '5', 'Paslm Isa 109:24', 'Paslm 109:24', 'ket_konyv', ('Zsolt 109:24', 'Zsolt 109:24', None)),
    ('en', 'H3782', '5', 'Paslm Neh 31:11', 'Paslm 31:11', 'ket_konyv', ('Zsolt 31:11', 'Zsolt 31:11', None)),
    ('en', 'H3782', '15', 'Paslm Prov 64:9', 'Paslm 64:9', 'ket_konyv', ('Zsolt 64:9', 'Zsolt 64:9', None)),
    ('en', 'H3856', '6', 'Prov Gen 26:18', 'Prov 26:18', 'ket_konyv', ('Péld 26:18', 'Péld 26:18', None)),
    ('en', 'H4196', '17', 'Songs 2Chr 4:1', '2Chr 4:1', 'ket_konyv', ('2Krón 4:1', '2Krón 4:1', None)),
    ('en', 'H4383', '6', 'Paslm Lev 119:165', 'Paslm 119:165', 'ket_konyv', ('Zsolt 119:165', 'Zsolt 119:165', None)),
    ('en', 'H4649', '14', 'Isa 1Chr 16:4', 'Isa 16:4', 'ket_konyv', ('Ézs 16:4', 'Ézs 16:4', 'מצ')),
    ('en', 'H4709', '2', 'exceptHos Josh 5:1', 'exceptHos 5:1', 'ket_konyv', ('Hós 5:1', 'Hós 5:1', None)),
    ('en', 'H5327', '8', 'Lev Jer 1:16', 'Lev 1:16', 'ket_konyv', ('3Móz 1:16', '3Móz 1:16', 'נצתה')),
    ('en', 'H5920', '4', 'Psalm 1Sam 2:10', '1Sam 2:10', 'ket_konyv', ('1Sám 2:10', '1Sám 2:10', 'עלו')),
    ('en', 'H6981', '3', 'Chron Judg 9:19', 'Chron 9:19', 'ket_konyv', ('1Krón 9:19', '1Krón 9:19', None)),
    ('en', 'H7655', '4', 'pluralEzra Dan 7:14', 'pluralEzra 7:14', 'ket_konyv', ('Ezsd 7:14', 'Ezsd 7:14', None)),
    ('en', 'H6985', '2', 'Ez 1 Chronicles 16:47', 'Ez 16:47', 'ket_konyv', ('Ez 16:47', 'Ez 16:47', None)),
]

# az igazolt hivatkozás visszaállítása (minőségőr M1): a korábbi javításból csak a számcsere, saját tanúval (a könyvszó
# alakja nyers marad, mert a cseréje elemet törölne). (strong, szakasz, regi, uj, megmaradó vers, TAHOT-vers)
SZAMOK = [
    ('H3678', '7', '2Chron 23:30;', '2Chron 23:20;', '2Krón 23:20', '2Krón 23:20'),
    ('H6133', '2', 'Leviticus 23:47', 'Leviticus 25:47', '3Móz 25:47', '3Móz 25:47'),
    ('H6659', '8', '2Chron 27:11.', '2Chron 27:1.', '2Krón 27:1', '2Krón 27:1'),
    ('H7903', '3', 'Leviticus 18:33,', 'Leviticus 18:23,', '3Móz 18:23', '3Móz 18:23'),
    ('H8393', '4', '2Chron 32:38;', '2Chron 32:28;', '2Krón 32:28', '2Krón 32:28'),
    ('H8622', '2', '2Chron 24:33;', '2Chron 24:23;', '2Krón 24:23', '2Krón 24:23'),
]


def puszta_torles(regi, uj):
    """Az `uj` a `regi`-ből karakterek kihagyásával áll elő."""
    i = iter(regi)
    return len(uj) < len(regi) and all(c in i for c in uj)


def kapu():
    if not _kapu:
        sys.dont_write_bytecode = True
        sp = importlib.util.spec_from_file_location('kapu_atemelt', KAPU)
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        _kapu.append(m)
    return _kapu[0]


def biz(fajta, tanu):
    if fajta == 'kettozott_konyv':
        return ISMETLES
    if fajta == 'jel_hamis':
        return HAMIS_BIZONYITEK
    return ' ;; '.join(tanu)


def kapu_baj(cella, st, regi, uj, fajta, tanu, idezo):
    """A kapu saját mérése a listasorra (None: elfogadja)."""
    e = {'fajta': fajta, 'regi': regi, 'uj': uj, 'bizonyitek': biz(fajta, tanu)}
    return kapu().engedely_baj(e, st, [tuple(t.split('::', 3)) for t in tanu] or None, idezo.jegyzek.idezet_megvan)


def szavak(t):
    return [w for w in re.findall(r'[A-Za-z\u00c0-\u017f]{3,}|[\u05d0-\u05ea][\u0591-\u05f4]+|\d+:\d+', t)]


def kozos(kornyezet, idezet, kihagy=()):
    """A nyers szöveg hely körüli darabjának az idézetben is álló szavai."""
    q = idezet
    ki = [w for w in dict.fromkeys(szavak(kornyezet)) if w in q and w not in kihagy]
    return ki


def cimszo(idezo, st, fajl):
    for _r, (f, e) in idezo.sef.cikkek(st).items():
        if f == fajl:
            return e.get('headword', '?')
    return None


def tanuk(L, idezo, v, st, ref, tahot_vers, vaz, kornyezet=''):
    """A megmaradó könyv saját tanúi: a TAHOT-vers a szócikk szavával, ill. a Sefaria ugyanott (a nyers hely körüli
    legalább egy további szóval vagy igehellyel)."""
    ki = []
    if tahot_vers in v.vers:
        k = L.V.strong_kulcs(st)
        szo = [w[1] for w in v.vers[tahot_vers]
               if (any(x.endswith(vaz) for x in L.AT.mssh(w[1])) if vaz else k in w[2])]
        if szo and idezo.jegyzek.idezet_megvan('TAHOT', L.tk(tahot_vers), szo[0].strip()):
            ki.append('TAHOT::%s::igazol::%s' % (L.tk(tahot_vers), szo[0].strip()))
    cv = ref.rsplit(' ', 1)[1].split(':')[1]
    sajat = {ref.rsplit(' ', 1)[1]}
    q = idezo.idezet(st, lambda t_, l_: [(a, z) for a, z, h in l_ if h == ref],
                     lambda f, q_, hv: ref in hv and cv in re.findall(r'\d+', q_) and bool(kozos(kornyezet, q_, sajat)))
    if q and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', *q):
        ki.append('SEFARIA_BDB::%s::igazol::%s' % q)
    return ki


IDEZETT_ALAK = {t[1] for t in TORLES if t[6] and t[6][2]}
MAS_CIKK = {'H9003': ('\u05d1', 'בְּ, a ב elöljáró címszava'),
            'H2063': ('\u05d6\u05d4', 'זֶה; a BDB a זֹאת alakot ebben a cikkben tárgyalja')}


def hely_szoveg(idezo, st, meta, fajta, nyers_t, rs, regi, tanu, nyers, regi_np):
    """A `hely_ellenorzes` oszlop: miből látszik, hogy az idézet ennek a szócikknek ugyanerről a helyéről való. A közös
    szavak gépi gyűjtése; ha nincs közös szó, a sor nem írható meg (megáll)."""
    if fajta not in ('jel_folyamatos', 'ket_konyv'):
        return '-'
    hu_kornyezet, sz = '', ''
    if meta['azon'].startswith('jel:'):
        r = regi_np[meta['azon'][4:]]
        en = nyers[(r['tabla'], r['kulcs'])]['szoveg']
        jel = r['uj'].find('[…]')
        helyek = [i for i in (m.start() for m in re.finditer(re.escape(r['regi']), en))]
        if not helyek:
            raise SystemExit('HIBA: hely: az angol pár nincs meg: %s' % meta['azon'])
        p = min(helyek, key=lambda i: abs(i - int(r['pozicio'])))
        alap = en[max(p - 90, 0):p + len(r['regi']) + 90]
        sz = r['kulcs'].rsplit('=', 1)[1]
        hu_kornyezet = ' '.join(nyers_t[max(rs - 50, 0):rs + len(regi) + 30].split())
        kihagy = ()
    else:
        alap = nyers_t[max(rs - 70, 0):rs] + ' ' + nyers_t[rs + len(regi):rs + len(regi) + 70]
        kihagy = ()
    reszek = []
    for t in tanu:
        nev, hely, _i, idezet = t.split('::', 3)
        if nev == 'SEFARIA_BDB':
            c = cimszo(idezo, st, hely)
            if c is None and st in MAS_CIKK:       # kézzel ellenőrzött eset: a Sefaria-keresés nem rendel hozzá fájlt
                with open(os.path.join(os.environ['PARDES_TANU_BDB'], hely), encoding='utf-8') as f:
                    fej = [e['headword'] for e in json.load(f) if e.get('parent_lexicon') == 'BDB Dictionary']
                if MAS_CIKK[st][0] in [re.sub('[\u0591-\u05c7\u00b2\u00b3\u00b9]', '', h) for h in fej]:
                    c = MAS_CIKK[st][1]
            if c is None:
                raise SystemExit('HIBA: hely: %s nem a %s szócikke' % (hely, st))
            k = kozos(alap, idezet, kihagy)
            if not k:
                raise SystemExit('HIBA: hely: nincs közös szó: %s %s | %s | %s' % (st, meta['azon'], alap, idezet))
            reszek.append('a %s Sefaria-fájl a %s („%s”) szócikke; az idézet és a nyers angol hely közös szavai: %s'
                          % (hely[:12], st, c, ', '.join(k[:8])))
        else:
            reszek.append('TAHOT %s: „%s” %s' % (hely, idezet, 'a sorban idézett alak (a %s sor utaló bejegyzése)' % st
                          if st in IDEZETT_ALAK else 'a %s szócikk szava (a versben a %s Strong-szám)' % (st, st)))
    if fajta == 'ket_konyv':
        fej = [e.get('headword') for _r, (_f, e) in sorted(idezo.sef.cikkek(st).items(), key=lambda x: str(x[0]))]
        reszek.insert(0, 'a %s%s gondozott nyers cellája, a hely: „%s”'
                      % (st, ' („%s”)' % fej[0] if fej else '', ' '.join(nyers_t[max(rs - 45, 0):rs + len(regi) + 15].split())))
    if hu_kornyezet:
        reszek.append('az angol pár a sz%s szakasz jelhelye (%s); a magyar jel ugyanez a hely: „%s”'
                      % (sz, meta['azon'][4:], hu_kornyezet))
    return 'igazolt: ' + '; '.join(reszek)
