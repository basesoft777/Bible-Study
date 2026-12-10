#!/usr/bin/env python3
"""A BDB könyvnév- és versfeloldásának maradéka a magyar szövegben (F241 D19, a gazda 8 okcsoportja; F286 H:1335, H:1480, H:1804).

Az F46 könyvfeloldási naplója (`naplok/BDB_KONYVFELOLDAS_csere.tsv`) minden gyanús BDB-hivatkozásra javaslatot tett, de a
forrásszöveget csak a `csere` döntésű sorokban javította; a `kezi` és a döntés nélküli (`—`) sorok javaslata a fordításba
(`adat/bdb_szakasz_hu.tsv`) a hibás hivatkozással ment át („kapuk 1Sám 3:26”, „Péld 57:1”). Ez a szkript ezekből a sorokból
a `adat/szotar_hu_javitas.tsv` (SEMA 2.77, B78) javítósorait készíti, csak a gépileg igazolt esetekre:

  - a javasolt hely egyetlen hivatkozás (nem „/” vagy több jelölt);
  - a TAHOT (`konkordancia/TAHOT_kivonat.tsv`, Károli-számozás) szerint a Strong a javasolt helyen áll (±1 vers, a héber és
    a Károli versszámozás eltérése miatt), a forrás szerinti helyen pedig nem (pontosan);
  - a forrás-alak magyar megfelelője a Strong magyar szövegében pontosan egyszer áll (egy sorban).

A javított alak a BDB számozását tartja (a lap a szöveg többi hivatkozásával együtt feloldja). Kimenet: a javítósorok a
szabványos kimeneten; `--ir`: a táblához fűzve (a már meglévő kulcs kimarad). TSV: split('\\t') / '\\t'.join.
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

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAPLO = os.path.join(GYOKER, 'naplok', 'BDB_KONYVFELOLDAS_csere.tsv')
HU = os.path.join(GYOKER, 'adat', 'bdb_szakasz_hu.tsv')
TAHOT = os.path.join(GYOKER, 'konkordancia', 'TAHOT_kivonat.tsv')
JAVITAS = os.path.join(GYOKER, 'adat', 'szotar_hu_javitas.tsv')

# a BDB-forrás angol könyvnevei (rövid és teljes alak) → magyar rövidítés
KONYV = {}
for hu, alakok in [
        ('1Móz', 'Gen Genesis'), ('2Móz', 'Exod Ex Exodus'), ('3Móz', 'Lev Leviticus'), ('4Móz', 'Num Numbers'),
        ('5Móz', 'Deut Deuteronomy'), ('Józs', 'Josh Joshua'), ('Bír', 'Judg Judges'), ('Ruth', 'Ruth'),
        ('1Sám', '1Sam 1_Samuel'), ('2Sám', '2Sam 2_Samuel'), ('1Kir', '1Kin 1Ki 1_Kings'), ('2Kir', '2Kin 2Ki 2_Kings'),
        ('1Krón', '1Chr 1_Chronicles'), ('2Krón', '2Chr 2_Chronicles'), ('Ezsd', 'Ezra'), ('Neh', 'Neh Nehemiah'),
        ('Eszt', 'Esth Est Esther'), ('Jób', 'Job'), ('Zsolt', 'Psa Psalm Psalms Ps'), ('Péld', 'Prov Proverbs'),
        ('Préd', 'Eccl Ecclesiastes'), ('Én', 'Song Cant'), ('Ézs', 'Isa Isaiah'), ('Jer', 'Jer Jeremiah'),
        ('JSir', 'Lam Lamentations'), ('Ez', 'Ezek Ezekiel'), ('Dán', 'Dan Daniel'), ('Hós', 'Hos Hosea'),
        ('Jóel', 'Joel'), ('Ámós', 'Amos'), ('Abd', 'Obad Obadiah'), ('Jón', 'Jonah'), ('Mik', 'Mic Micah'),
        ('Náh', 'Nah Nahum'), ('Hab', 'Hab Habakkuk'), ('Sof', 'Zeph Zephaniah'), ('Hag', 'Hag Haggai'),
        ('Zak', 'Zech Zechariah'), ('Mal', 'Mal Malachi')]:
    for a in alakok.split():
        KONYV[a.replace('_', ' ')] = hu
HIV_RX = re.compile(r'^(.+?)\s+(\d+):(\d+)$')


def tsv(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return [s.rstrip('\r').split('\t') for s in f.read().split('\n') if s and not s.startswith('#')]


def hu_hiv(angol):
    m = HIV_RX.match(angol.strip())
    if not m or m.group(1) not in KONYV:
        return None
    return KONYV[m.group(1)], int(m.group(2)), int(m.group(3))


def tahot_index():
    idx = collections.defaultdict(set)
    for s in tsv(TAHOT)[1:]:
        m = HIV_RX.match(s[0])
        if m:
            idx[(m.group(1), int(m.group(2)), int(m.group(3)))].add(s[1])
    return idx


def sorok():
    naplo = tsv(NAPLO)
    fej = naplo[0]
    hu = collections.defaultdict(list)
    for s in tsv(HU)[1:]:
        hu[s[0]].append(s)
    tahot = tahot_index()
    ki, kihagyott = [], collections.Counter()
    for s in naplo[1:]:
        r = dict(zip(fej, s))
        d = r.get('dt_f46', '')
        if d.startswith('csere') or 'elvetve' in d:
            continue
        jav = r.get('javasolt_forras_alak', '').strip()
        if not jav or jav == '—' or '/' in jav:
            kihagyott['nincs egyértelmű javaslat'] += 1
            continue
        fo, ja = hu_hiv(r['forras_alak']), hu_hiv(jav)
        if not fo or not ja:
            kihagyott['nem feloldható könyvnév'] += 1
            continue
        st = r['strong']
        if st in tahot[fo]:
            kihagyott['a Strong a forrás helyén is áll'] += 1
            continue
        if not any(st in tahot[(ja[0], ja[1], ja[2] + d)] for d in (0, -1, 1)):
            kihagyott['a TAHOT nem igazolja a javaslatot'] += 1
            continue
        alak = '%s %d:%d' % fo
        rx = re.compile(r'(?<![\w:])' + re.escape(alak) + r'(?![\d])')
        talalat = [(x, list(rx.finditer(x[11]))) for x in hu.get(st, []) if rx.search(x[11])]
        if len(talalat) != 1 or len(talalat[0][1]) != 1:
            kihagyott['a magyar szövegben nem pontosan egyszer áll'] += 1
            continue
        uj = '%s %d:%d' % ja
        szoveg, m = talalat[0][0][11], talalat[0][1][0]
        if szoveg.count(alak) != 1:
            # a B78 betöltője sima részszöveget számol („Hós 10:2” a „Hós 10:22”-ben is): a záró jellel együtt egyértelmű
            koveto = szoveg[m.end():m.end() + 1]
            alak, uj = alak + koveto, uj + koveto
            if not koveto or szoveg.count(alak) != 1:
                kihagyott['a magyar szövegben nem pontosan egyszer áll'] += 1
                continue
        indok = ('a BDB-forrás itt a(z) „%s” helyet idézi, ahol a TAHOT szerint a %s nem áll; az F46 könyvfeloldási naplója '
                 '(%s. pozíció, %s) a(z) „%s” helyet javasolja, és a TAHOT ott igazolja a szót: a könyvnév vagy a versszám '
                 'feloldása hibás' % (r['forras_alak'], st, r['pozicio'], r['hibatipus'], jav))
        ki.append(['BDB', st, talalat[0][0][1], alak, uj, 'F241-D19-BDBHIV', indok,
                   'F241 D19 (a gazda 8 mechanikus döntése, az integrátor a PR-ban hagyja jóvá)',
                   'manual | scope=F241 D19 BDB-hivatkozás | forras=naplok/BDB_KONYVFELOLDAS_csere.tsv × '
                   'konkordancia/TAHOT_kivonat.tsv; eszkozok/bdb_jelolt/f46_hu_javit.py | ts=2026-12-10'])
    for st, alak, uj, indok in KEZI:
        talalat = [x for x in hu.get(st, []) if x[11].count(alak) == 1]
        if len(talalat) != 1:
            raise SystemExit('HIBA: a kézi sor alakja nem pontosan egy sorban áll: %s %r' % (st, alak))
        ki.append(['BDB', st, talalat[0][1], alak, uj, 'F241-D19-BDBHIV', indok,
                   'F241 D19 (a gazda 8 mechanikus döntése, az integrátor a PR-ban hagyja jóvá)',
                   'manual | scope=F241 D19 BDB-hivatkozás (kézi sor) | forras=naplok/BDB_KONYVFELOLDAS_csere.tsv × '
                   'konkordancia/TAHOT_kivonat.tsv | ts=2026-12-10'])
    return ki, kihagyott


# Az F46 naplóban egyértelmű javaslat nélküli, de a TAHOT-tal (vagy a napló Macula-próbájával) igazolt helyek.
# (strong, hibás magyar alak, javított alak, indok)
KEZI = [
    ('H0779', '1Sám 26:29', '1Sám 26:19',
     'az 1Sám 26-ban nincs 29. vers; az F46 napló (914. pozíció) két jelöltet ad (26:19, 26:20), a TAHOT szerint az אָרַר '
     'csak az 1Sám 26:19-ben áll'),
    ('H7843', 'Péld 57:1; Péld 58:1; Péld 59:1', 'Zsolt 57:1; Zsolt 58:1; Zsolt 59:1',
     'a Példabeszédeknek nincs 57–59. fejezete; az „altashét” a Zsolt 57–59 feliratában áll: az F46 napló (4771., 4782., '
     '4793. pozíció) a Psa feloldást javasolja, és a Macula (MT) igazolja'),
    ('H7843', '= 18:25 (a versben kétszer)', '= 2Kir 18:25 (a versben kétszer)',
     'a BDB „Is 36:10 = 2 K 18:25” párhuzamából a könyvnév kiesett, így a 18:25 az Ézsaiáshoz kötődött; a TAHOT szerint a '
     'שָׁחַת a 2Kir 18:25-ben áll'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    ki, kihagyott = sorok()
    for s in ki:
        print('\t'.join(s))
    print('javítósor: %d; kihagyva: %s' % (len(ki), dict(kihagyott)), file=sys.stderr)
    if a.ir:
        with open(JAVITAS, encoding='utf-8', newline='') as f:
            regi = f.read()
        kulcsok = {tuple(s.split('\t')[:4]) for s in regi.split('\n') if s and not s.startswith('#')}
        uj = [s for s in ki if tuple(s[:4]) not in kulcsok]
        if not regi.endswith('\n'):
            raise SystemExit('HIBA: a tábla nem sorvéggel zárul')
        with open(JAVITAS, 'w', encoding='utf-8', newline='') as f:
            f.write(regi + ''.join('\t'.join(s) + '\n' for s in uj))
        print('a táblához fűzve: %d sor' % len(uj), file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
