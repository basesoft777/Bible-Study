#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bdb_konyvketto_javit.py — F240 (LXXBDB) L3: a kettőzött könyvnév a BDB-szövegben („angels Psalm Psa 97:7”).

A forrás (`konkordancia/BDB_teljes_unabridged.tsv`) a BDB könyvjelét (ψ, Jb, Ez …) szóként adja, utána a hivatkozás
saját könyvrövidítése áll; az F34 (`bdb_psi_javit.py`) a rossz könyvet `Psa`-ra javította, a „Psalm Psa …” kettőzést
nyitva hagyta (`naplok/F34_M0_felmeres.md`, „M1-es opció”). A fordítás ezt viszi tovább („angyalok Zsolt Zsolt 97:7”),
és a jelentés-fejléc a kettőzés első tagjánál vág („c. angyalok Zsolt”).

A javítás egy helyen, a forrásban történik (pozícióhoz kötött törlés), és onnan halad tovább:
  1. az angol forrás: a hivatkozás előtti kettőzött könyvszó törlése (a `MARAD` lista kivételével: személynév vagy
     tartalmi szó, pl. „friend of Job Job 2:11”, „in late Psalms Psa 149:1”);
  2. a szakaszszöveg a gondozott `adat/bdb_szakaszok.tsv` (`szakasz_bemenet.szakaszok`): ott a javítás közvetlenül,
     `eredet` jelöléssel történik (ez az eszköz a táblát nem írja);
F241-KI23.9: a nyers TSV archívum lett: az eszköz már csak a gondozott szöveget méri, az `--ir` megáll. Az alábbi lépések
az egykori (F240) lánc leírása.
  3. a magyar fordítás (`adat/forditasok.tsv` BDB-sorai): ugyanazon a helyen a kettőzött könyvszó törlése, és a
     `forras_hash` frissítése a változott angol szövegre — fizetős újrafordítás nélkül (a minta: `bdb_psi_javit.py`,
     DT-F34c). Csak az a sor kap új hash-t, amelynek régi hash-e a régi angol szövegé volt (friss sor);
  4. `bdb_jelolt/hu_illeszt.py` → `adat/bdb_szakasz_hu.tsv` (a hívó futtatja).
Csere-napló: `naplok/LXXBDB_konyvketto_csere.tsv`. Kapu: `ellenoriz.py` 47. szabály (`kettozes_maradek`).

Futtatás a repó gyökeréből:
    python eszkozok/bdb_konyvketto_javit.py            # mérés a gondozott szövegen
I/O: split('\\t') / '\\t'.join (csv modul nélkül); írás előtt sor-összevetés.
"""
import argparse
import collections
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORRAS = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')
FORD = os.path.join(GYOKER, 'adat', 'forditasok.tsv')
NAPLO = os.path.join(GYOKER, 'naplok', 'LXXBDB_konyvketto_csere.tsv')

REF = ('Gen|Exod|Lev|Num|Deut|Josh|Judg|Ruth|1Sam|2Sam|1Kin|2Kin|1Chr|2Chr|Ezra|Neh|Esth?|Job|Psa|Prov|Eccl|Song|Isa|'
       'Jer|Lam|Ezek|Dan|Hosea|Joel|Amos|Obad|Jonah|Mic|Nah|Hab|Zeph|Hag|Zech|Mal')
# a könyvjel szóként (a BDB rövidítésének feloldása); a ref előtt a kettőzés első tagja
KONYVSZO = {'Psa': ('Psalm', 'Psalms', 'Paslm', 'Psalmist'), 'Gen': ('Genesis',), 'Ezek': ('Ez',)}
EN_RX = re.compile(r'(?<![\w`^])((?:Psalms?|Paslm|Psalmist|Genesis|Ez|' + REF + r')) (' + REF + r') (\d+:\d+)')
EN_RX_FORDITOTT = re.compile(r'(?<![\w`^])(' + REF + r') (Genesis) (\d+:\d+)')    # „Gen Genesis 32:33”

HU = {'Gen': '1Móz', 'Exod': '2Móz', 'Lev': '3Móz', 'Num': '4Móz', 'Deut': '5Móz', 'Josh': 'Józs', 'Judg': 'Bír', 'Ruth': 'Ruth',
      '1Sam': '1Sám', '2Sam': '2Sám', '1Kin': '1Kir', '2Kin': '2Kir', '1Chr': '1Krón', '2Chr': '2Krón', 'Ezra': 'Ezsd',
      'Neh': 'Neh', 'Est': 'Eszt', 'Esth': 'Eszt', 'Job': 'Jób', 'Psa': 'Zsolt', 'Prov': 'Péld', 'Eccl': 'Préd', 'Song': 'Én',
      'Isa': 'Ézs', 'Jer': 'Jer', 'Lam': 'JSir', 'Ezek': 'Ez', 'Dan': 'Dán', 'Hosea': 'Hós', 'Joel': 'Jóel', 'Amos': 'Ámós',
      'Obad': 'Abd', 'Jonah': 'Jón', 'Mic': 'Mik', 'Nah': 'Náh', 'Hab': 'Hab', 'Zeph': 'Sof', 'Hag': 'Hag', 'Zech': 'Zak',
      'Mal': 'Mal'}
HU_KONYVSZO = {'Zsolt': ('Zsoltár', 'Zsoltárok', 'Zsolt')}

# (Strong, könyv, fejezet:vers) → indok: a hivatkozás előtti szó itt személynév vagy tartalmi szó, nem kettőzés (marad)
MARAD = {
    ('H0453', 'Job', '32:2'): 'személynév: „the young friend of Job” + hivatkozás',
    ('H0464', 'Job', '2:11'): 'személynév: „friend of Job”',
    ('H1419', 'Job', '1:3'): 'személynév a felsorolásban: „Moses …, David …, Job”',
    ('H2344', 'Job', '29:18'): 'személynév: „of days of Job”',
    ('H3224', 'Job', '42:14'): 'személynév: „daughter of Job”',
    ('H3519', 'Job', '19:9'): 'személynév: „of Job”',
    ('H4598', 'Job', '1:20'): 'személynév a felsorolásban (Sámuel, Ezsdrás, a tenger fejedelmei, Jób köntöse)',
    ('H5650', 'Job', '1:8'): 'személynév a felsorolásban („my servant” … Caleb, Job)',
    ('H5707', 'Job', '16:19'): 'személynév: „for Job”',
    ('H6942', 'Job', '1:5'): 'személynév: „sons of Job”',
    ('H1162', 'Ruth', '2:1'): 'személynév: „who married Ruth”',
    ('H5744', 'Ruth', '4:17'): 'személynév: „son of Boaz and Ruth”',
    ('H1954', 'Hosea', '1:1'): 'személynév: „the prophet Hosea”',
    ('H4578', 'Jonah', '2:1'): 'személynév: „fish that swallowed Jonah”',
    ('H2374', 'Amos', '7:12'): 'személynév a látók felsorolásában',
    ('H6602', 'Joel', '1:1'): 'személynév: „father of prophet Joel”',
    ('H2623', 'Psa', '149:1'): 'tartalmi szó: „in late Psalms” (késői zsoltárokban)',
    ('H1420', 'Psa', '71:21'): 'tartalmi szó: „of Psalmist” (a zsoltáríróé)',
}
# F241-KI23.9: helyhez kötött kivételek — (Strong, a `bdb_szakaszok` sorszáma, az alak) → a Sefaria-idézet. Itt a két szó nem
# kettőzés, hanem személynév + könyvrövidítés. Csak ez a hely mentesül: más sorszám, Strong vagy alak bukik.
MARAD_HELY = {
    ('H1605', '3', 'Ruth Ruth 2:16'): 'személynév + könyvrövidítés; Sefaria: „reapers Ruth Ru 2:16”',
    ('H3384', '22', 'Job Job 8:10'): 'személynév + könyvrövidítés; Sefaria: „the ancients Job Jb 8:10”',
    ('H8581', '7', 'Job Job 19:19'): 'tartalmi szó: az első „Job” a mondat szereplője, nem kettőzött könyvnév; Sefaria: „Job Jb 19:19”',
}
EZRA_SZEMELY = 'személynév: Ezsdrás (a kortársa, társa, kódexe, ideje)'


def tsv(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    return sorok


def sha1(t):
    return hashlib.sha1(t.encode('utf-8')).hexdigest()


def gondozott_sorok(gyoker=GYOKER):
    """A gondozott BDB-szöveg (`adat/bdb_szakaszok.tsv`) soronként: (Strong, sorszám, „jel szoveg”). A kapuk (47., 49., 50.)
    ezt mérik; a nyers TSV archívum."""
    with open(os.path.join(gyoker, 'adat', 'bdb_szakaszok.tsv'), encoding='utf-8', newline='') as f:
        fej = None
        for sor in f:
            if sor.startswith('#'):
                continue
            p = sor.rstrip('\r\n').split('\t')
            if fej is None:
                fej = {n: i for i, n in enumerate(p)}
                continue
            yield p[fej['strong']], p[fej['sorszam']], ' '.join(y for y in (p[fej['jel']], p[fej['szoveg']]) if y)


def ir_tiltas(eszkoz):
    """Az `--ir` ág megállása: a nyers TSV archívum, a javítás a gondozott táblában történik."""
    sys.exit('%s: az --ir kivezetve. A nyers konkordancia/BDB_teljes_unabridged.tsv archívum, nem írható. A javítás a '
             'gondozott adat/bdb_szakaszok.tsv táblában történik, a közös beolvasztóval (eszkozok/beolvaszto/beolvaszt.py).'
             % eszkoz)


def en_jeloltek(strong, t, szakasz=None):
    """[(pozíció, régi, új, könyv, c:v, döntés, ok)] egy angol szövegben; `szakasz`: a sor sorszáma (`MARAD_HELY`)."""
    ki = []
    for rx, forditott in ((EN_RX, False), (EN_RX_FORDITOTT, True)):
        for m in rx.finditer(t):
            a, b, cv = m.group(1), m.group(2), m.group(3)
            if forditott:
                konyv, torlendo, poz = a, b, m.start(2) - 1           # „Gen Genesis 32:33” → „Gen 32:33”
                regi = m.group(0)
                uj = '%s %s' % (a, cv)
            else:
                if not (a == b or a in KONYVSZO.get(b, ())):
                    continue
                konyv, torlendo, poz = b, a, m.start(1)
                regi = m.group(0)
                uj = '%s %s' % (b, cv)
            k = (strong, konyv, cv)
            if (strong, szakasz, regi) in MARAD_HELY:
                ki.append((m.start(), regi, uj, konyv, cv, 'marad', MARAD_HELY[(strong, szakasz, regi)]))
            elif k in MARAD:
                ki.append((m.start(), regi, uj, konyv, cv, 'marad', MARAD[k]))
            elif konyv == 'Ezra' and a == 'Ezra':
                ki.append((m.start(), regi, uj, konyv, cv, 'marad', EZRA_SZEMELY))
            else:
                ki.append((m.start(), regi, uj, konyv, cv, 'javit',
                           'a könyvjel szóként maradt a hivatkozás előtt (ψ → „Psalm”, „Jb” → „Job” …; F34 M1)'))
    return sorted(ki)


def en_javit(t, jel):
    """A javítandó helyek cseréje hátulról előre."""
    for poz, regi, uj, *_r, d, _ok in sorted(jel, reverse=True):
        if d != 'javit':
            continue
        assert t[poz:poz + len(regi)] == regi, (poz, regi)
        t = t[:poz] + uj + t[poz + len(regi):]
    return t


def hu_rx(konyv_hu):
    szavak = HU_KONYVSZO.get(konyv_hu, (konyv_hu,))
    return re.compile(r'(?<![\w])(%s) (%s) ' % ('|'.join(map(re.escape, szavak)), re.escape(konyv_hu)))


def hu_javit(szoveg, javitando, marad_versek):
    """A magyar szöveg kettőzéseinek törlése. `javitando`: {(HU könyv, c:v)} az angol javítás helyei; ezen felül minden
    „Zsoltár(ok) Zsolt c:v” (a fordító az angol „Psalm 40:18”-ból is kettőzött), a `marad_versek` kivételével."""
    db = 0
    konyvek = {k for k, _ in javitando} | {'Zsolt'}
    for kh in sorted(konyvek):
        rx = re.compile(hu_rx(kh).pattern + r'(\d+:\d+)')
        def csere(m):
            nonlocal db
            cv = m.group(3)
            if (kh, cv) in marad_versek:
                return m.group(0)
            if (kh, cv) in javitando or (kh == 'Zsolt' and m.group(1) in ('Zsoltár', 'Zsoltárok')):
                db += 1
                return '%s %s' % (m.group(2), cv)
            return m.group(0)
        szoveg = rx.sub(csere, szoveg)
    return szoveg, db


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true', help='kivezetve: megáll, a javítás helyét megnevezve')
    a = ap.parse_args()
    if a.ir:
        ir_tiltas('bdb_konyvketto_javit.py')
    javitando, marad = [], 0
    for strong, n, t in gondozott_sorok():
        for _poz, regi, uj, _k, _cv, d, _ok in en_jeloltek(strong, t, n):
            if d == 'javit':
                javitando.append((strong, n, regi, uj))
            else:
                marad += 1
    print('angol (gondozott): %d kettőzés javítandó; marad: %d' % (len(javitando), marad))
    for x in javitando[:40]:
        print('  %s sz%s: „%s” → „%s”' % x)


if __name__ == '__main__':
    main()
