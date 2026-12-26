"""kivetel_csere.py — a kivételek (H3334, H0423) döntések szerint írható sorai a beolvasztó Csere-TSV-jében.

  python kivetel_csere.py --gyoker <próbamásolat>     # csere/ki23_7_kivetelek.tsv, csere/ki23_7_nyitva.tsv
Tanúk: a Sefaria-BDB archívum szó szerinti idézete és a héber vers (TAHOT). Ahol a vers nem tanúsíthatja az új alakot, a sor
nyitva marad. A többi kivétel a KI23.5 cseréiben már benne van (`kivetelek.tsv`: „már kész”)."""
import argparse
import datetime
import hashlib
import os
import re
import subprocess
import sys
import unicodedata

from kozos import ITT, fajl_hash, szotarak

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
p.add_argument('--alap', help='a fejléc alap-commitja (alapesetben a --gyoker HEAD-je)')
a = p.parse_args()
COMMIT = subprocess.run(['git', '-C', a.gyoker, 'rev-parse', '--verify', (a.alap or 'HEAD') + '^{commit}'],
                        capture_output=True, check=True).stdout.decode().strip()
EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
S4 = '1f667c827313d2f7ae58dd22fe3d0d99.json'
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
# (strong, szakasz, angol (régi, új), magyar (régi, új), Sefaria-idézet, hely, TAHOT-idézet, indok)
TETEL = [
    ('H3334', '4', ('הַחַיִּים בִּצְרוֺר צְרוּרָה נֶפֶשׁ ׳י,', 'י׳, נֶפֶשׁ צְרוּרָה בִּצְרוֺר הַחַיִּים'),
     ('הַחַיִּים בִּצְרוֺר צְרוּרָה נֶפֶשׁ ׳י által megőrzött életről,', 'י׳ által megőrzött életről, נֶפֶשׁ צְרוּרָה בִּצְרוֺר הַחַיִּים'),
     'נֶפֶשׁ צְרוּרָה בִּצְרוֹר הַחַיִּים', '1Sám 25:29', 'צְרוּרָ֣ה',
     'a megfordult idézet helyreállítása; a י׳ az angol mondathoz tartozik (Sefaria: preserved by י׳, …)'),
    ('H3334', '8', ('לוֺ, לְעֶזְרָה', 'לְעֶזְרָה לוֺ,'), ('לוֺ, לְעֶזְרָה', 'לְעֶזְרָה לוֺ,'),
     'לְעֶזְרָה לוֹ', '2Krón 28:21', 'עֶזְרָ֖ה', 'csak a sorrend (az ᵐ5 jel helye nem változik)'),
]
# a H0423 sz2 sorrendje külön listában megy (csere/h0423_szorend.tsv): a mért sorrend-tanú sora a KI23.5 táblájába kell
NYITVA = [('H3334', '8', 'לִצָרָה pontozása', 'a döntés szerint nyitva'),
          ('H8415', '10, 11', 'átcsúszott utaló', 'a szerkesztő: „Maradjon elrejtve”'),
          ('H6340', '7', 'átcsúszott utaló', 'a szerkesztő: „Maradjon elrejtve”'),
          ('H3051', '16', 'Ezra 7:4, 6 → Dan 7:4, 6 (és az együtt írandó helyek)', 'a 639ac83c5-ös KI23.5-listán fej_lep-re várt; a 8d0ada9f7-es lista már tartalmazza (itt nem próbált)'),
          ('H8130', '2', 'etióp jel helye', 'a Sefaria egyedül csak a D62-ben felsorolt sorokra elég, a jel áthelyezése nem ilyen; kapitányi döntés, 2026-12-25'),
          ('H5265', '10', 'szórend', 'a TAHOT sorrendje eltér, a D62 3. pontja szerint az ellentmondó tanú kizár; kapitányi döntés, 2026-12-25'),
          ('H6808', '2', 'a „compare also );” / „vö. is );” mögül kiesett arab szó (Sefaria: „cf. also صَغِىَ”)', 'névvel nyitva; kapitányi döntés, 2026-12-25'),
          ('H6307', '3', 'magyar: hamis „[…]” jel („az arab […] földrajz”)', 'a jel téves (dd1db877a), a törlés a mai kapun tanú nélkül nem írható; kiadás utánra')]
def alakja(szoveg, regi):
    """A `regi` tényleges alakja a cellában (a pontozás jelsorrendjétől függetlenül)."""
    if regi in szoveg:
        return regi
    minta = ''.join('[ש\ufb2a\ufb2b]' + '[\u0591-\u05c7]*' if c == 'ש' else re.escape(c) + '[\u0591-\u05c7]*' if 'א' <= c <= 'ת'
                    else '' if '\u0591' <= c <= '\u05c7' else re.escape(c)
                    for c in ''.join(unicodedata.normalize('NFD', x) if 'א' <= x <= '\ufb4f' else x for x in regi))
    m = re.search(minta, szoveg)
    return m.group(0) if m else regi


def atrendez(regi, sablon_regi, uj):
    """Az `uj` héber szavai a cella saját bájtjaival (a `regi` szavaiból, mássalhangzó-váz szerint párosítva)."""
    vaz = lambda w: re.sub('[^א-ת]', '', unicodedata.normalize('NFD', w))  # noqa: E731
    sajat = {}
    for w in regi.split():
        sajat[vaz(w)] = w.strip(',')
    return ' '.join(x.replace(x.strip(','), sajat.get(vaz(x), x.strip(','))) if len(vaz(x)) > 1 else x for x in uj.split(' '))


sha = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()  # noqa: E731
en = {(r['strong'], r['sorszam']): r['szoveg'] for r in szotarak(a.gyoker, EN)}
hu = {(r['strong'], r['jelentes_szam']): r for r in szotarak(a.gyoker, FO) if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu'}
sorok = []
for st, sz, e, h, sef, hely, tah, indok in TETEL:
    r = hu[(st, 'sz' + sz)]
    for tabla, kulcs, mezo, par, s in (
            (EN, 'strong=%s|sorszam=%s' % (st, sz), 'szoveg', e, en[(st, sz)]),
            (FO, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=sz%s|mezo=forditas_hu' % (st, r['entry_id'], sz), 'forditas_hu', h,
             r['forditas_hu'])):
        if alakja(s, par[1]) in s and alakja(s, par[0]) not in s:
            print('%s %s: már kész' % (tabla, kulcs))
            continue
        regi = alakja(s, par[0])
        par = (regi, atrendez(regi, par[0], par[1]))
        if s.count(par[0]) != 1:
            sys.exit('HIBA: %s %s: a régi alak %d-szer áll' % (tabla, kulcs, s.count(par[0])))
        sorok.append([tabla, kulcs, mezo, '1/1', par[0], par[1], 'szorend',
                      'SEFARIA_BDB::%s::igazol::%s ;; TAHOT::%s::igazol::%s' % (S4, sef, hely, tah),
                      'KI23.7 %s: %s' % (st, indok),
                      'scope=KI23.7 kivétel %s sz%s | forras=%s@%s | ts=%s' % (st, sz, tabla, fajl_hash(a.gyoker, tabla)[:12], datetime.date.today()),
                      'hibas::%s::gepi' % hely, sha(s)])
for nev, fej, l in (('ki23_7_kivetelek.tsv', FEJ, sorok), ('ki23_7_nyitva.tsv', ['strong', 'szakasz', 'mi', 'ok'], NYITVA)):
    with open(os.path.join(ITT, 'csere', nev), 'w', encoding='utf-8', newline='\n') as f:
        if fej is FEJ:
            f.write('# F241-KI23.7 kivétel-cserék; alap-commit: %s; lánc: ki23_7\n' % COMMIT)
            f.write('# proveniencia: scope=H3334 sz4, sz8 | forras=kivetel_csere.py + %s, %s | ts=%s\n' % (EN, FO, datetime.date.today()))
        f.write('\t'.join(fej) + '\n' + ''.join('\t'.join(x) + '\n' for x in l))
print('csere: %d sor, nyitva: %d tétel' % (len(sorok), len(NYITVA)))
