"""Thayer-lekérdezés az ANTROP-001 „Vitatott pont” mondatához (B47, a szerkesztő 2026-12-09-i döntése).
A konkordancia/Thayer_teljes.tsv G5590 (ψυχή) és G4151 (πνεῦμα) szócikkéből kiírja azokat a szakaszokat, amelyek
(a) a hármas tagolást (trichotomy / threefold) és a 1Th 5:23, Heb 4:12 helyet, (b) a két szó különbség nélküli /
felcserélhető használatát (synonym, interchang, indiscriminat, promiscu, without distinction, same) említik.
Hívás: python thayer_antrop.py <repó-gyökér>"""
import datetime
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = sys.argv[1]
UT = 'konkordancia/Thayer_teljes.tsv'
STRONGOK = ('G5590', 'G4151')
MINTAK = {
    'a_harmas': r'trichotom|threefold|tripartite|1Th 5:23|Heb 4:12',
    'b_kulonbseg_nelkul': r'synonym|interchang|indiscriminat|promiscu|without distinction|indifferent|'
                          r'used of the same|equivalent|distinguish',
}

szocikk = {}
with open('%s/%s' % (GYOKER, UT), encoding='utf-8') as f:
    for sor in f:
        m = sor.rstrip('\n').split('\t')
        if m[0] in STRONGOK:
            szocikk[m[0]] = m[2]

ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
for strong in STRONGOK:
    szoveg = szocikk.get(strong, '')
    print('=== %s (szócikk hossza: %d karakter)' % (strong, len(szoveg)))
    for nev, minta in MINTAK.items():
        talalatok = list(re.finditer(minta, szoveg, re.I))
        print('--- %s: %d találat' % (nev, len(talalatok)))
        for t in talalatok:
            print('  [%d] …%s…' % (t.start(), szoveg[max(0, t.start() - 220):t.end() + 220].replace('\n', ' ')))
print('# proveniencia: scope=G5590+G4151 (a teljes szócikk) | forras=%s | minta: %s | ts=%s' % (
    UT, '; '.join('%s=%s' % kv for kv in MINTAK.items()), ts))
