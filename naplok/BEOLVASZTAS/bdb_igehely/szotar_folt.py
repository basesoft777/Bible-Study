"""szotar_folt.py — a `folt/szotar_hu_javitas.patch`: a KI23.5 cseréivel tárgytalanná vált BDB-javítósorok (F241; írás nélkül).

  python naplok/BEOLVASZTAS/bdb_igehely/szotar_folt.py UTANA_GYOKER

`UTANA_GYOKER`: olyan másolat, amelyben a cserék beírása és a `hu_illeszt.py` lefutott. A javítósorok névsora zárt (a gazda,
2026-12-24); a szkript soronként a másolat szakaszszövegén ellenőrzi, mi lett a javítás hatásával, és a
`folt/szotar_hu_javitas_igazolas.tsv`-be írja:
  benne      a csere ugyanazt írta be, a sor törölhető
  felulirta  a csere a helyen mást ír (kéttanús igehely), a javítósor alakja téves hely volt: a sor törölhető
  igazitva   a csere a javítósor hibás alakján belül változtatott: a `hibas_alak` az új szöveghez igazodik, a `javitott_alak`
             és így a megjelenített szöveg változatlan; az új kulcs az `adat/javitosor_ok.tsv`-ben okhoz kötve (E49)
  benne      (névsor nélkül is) a sor ma illik, a csere után nem, és a `javitott_alak`-ja az adatban áll: törölhető"""
import os
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT, REPO, ir, tsv
from tilto_folt import diff, olvas

TABLA = 'adat/szotar_hu_javitas.tsv'
HU = 'adat/bdb_szakasz_hu.tsv'
OK_TABLA = 'adat/javitosor_ok.tsv'
def nfd(s):
    """A tábla a ש pontos alakját több helyen egy kódponton (U+FB2B) hordozza: a helyet azonosító alak felbontva vetődik egybe."""
    return unicodedata.normalize('NFD', s)


# (strong, sorszam, hibás alak) -> a helyet a csere után azonosító alak (a csere új szövege a környezetével)
SOROK = {('H1330', '2', 'Jer 8:13'): 'בתולת ישׂראל Jer 18:13',
         ('H1612', '2', 'Én 8:9'): 'הַגֶּפֶן Én 7:9',
         ('H2389', '5', '2Móz 31:11'): 'חֲזָקָה 2Móz 32:11',
         ('H8085', '27', '1Móz 21:7'): 'אֶל-jával, 1Móz 21:17',
         ('H8085', '27', '5Móz 3:36'): 'אֶל személlyel 5Móz 3:26'}
# a csere itt a két héber szó sorrendjét cserélte meg a hibás alakon belül (az első szó a csere előtti sorrendben)
IGAZIT = {('H8415', '9'): 'הָאָרֶץ'}
# az igazított sor oka: a feloldatlan „Ol We” szövegkritikai rövidítés (mint a G0647 és a G3857 „We”-sora)
IGAZIT_OK = {('H8415', '9'): 'szotari_jel'}


def szakasz(gyoker):
    return {(d['strong'], d['sorszam']): d['szoveg_hu'] for d in tsv(os.path.join(gyoker, *HU.split('/')))}


def futtat(utana):
    elotte, uj = szakasz(REPO), szakasz(utana)
    T0 = olvas(TABLA)
    sorok = T0.split('\n')
    fej = next(s for s in sorok if s.startswith('szotar\t')).split('\t')
    ki, igazolas, talalt, ok_sorok = [], [], set(), []
    for s in sorok:
        d = dict(zip(fej, s.split('\t')))
        if d.get('szotar') != 'BDB' or s == '\t'.join(fej):
            ki.append(s)
            continue
        k, hibas, jav = (d['strong'], d['kulcs']), d['hibas_alak'], d['javitott_alak']
        o, n = elotte.get(k, ''), uj.get(k, '')
        if k + (hibas,) in SOROK:
            hely = SOROK[k + (hibas,)]
            assert o.count(hibas) == 1 and n.count(hibas) == 0 and nfd(n).count(nfd(hely)) == 1, (k, hibas, n.count(hibas))
            allapot = 'benne' if jav in hely else 'felulirta'
            igazolas.append([k[0], k[1], hibas, jav, hely, allapot])
            talalt.add(k + (hibas,))
            continue
        if k in IGAZIT and n.count(hibas) != 1:
            szavak = hibas.split(' ')
            i = next(i for i, w in enumerate(szavak) if nfd(w) == nfd(IGAZIT[k]))
            szavak[i], szavak[i + 1] = szavak[i + 1], szavak[i]
            uh = ' '.join(szavak)
            assert o.replace(hibas, jav).count(jav) == 1 and n.count(uh) == 1, (k, n.count(uh))
            # a megjelenített szöveg a csere előtti és utáni adaton azonos
            assert n.replace(uh, jav) == o.replace(hibas, jav), (k, 'a megjelenített szöveg eltér')
            d['hibas_alak'] = uh
            s = '\t'.join(d[x] for x in fej)
            ok_sorok.append('\t'.join([TABLA, '|'.join(['BDB', k[0], k[1], uh]), IGAZIT_OK[k]]))
            igazolas.append([k[0], k[1], hibas, jav, uh, 'igazitva'])
            talalt.add(k)
        elif o.count(hibas) == 1 and n.count(hibas) != 1:
            assert jav in n, (k, hibas, jav)
            igazolas.append([k[0], k[1], hibas, jav, jav, 'benne'])
            continue
        ki.append(s)
    hiany = (set(SOROK) | set(IGAZIT)) - talalt
    assert not hiany, hiany
    with open(os.path.join(ITT, 'folt', 'szotar_hu_javitas.patch'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(diff(TABLA, T0, '\n'.join(ki)))
        ok0 = olvas(OK_TABLA)
        assert ok0.endswith('\n')
        # a törölt és az igazított sor régi kulcsának kötése kikerül (a már az alapon is árva kötés marad)
        kulcsa = lambda s: '|'.join(s.split('\t')[:4])
        elment = {kulcsa(s) for s in sorok} - {kulcsa(s) for s in ki}
        ok1 = [s for s in ok0.splitlines(True) if not (s.split('\t')[0] == TABLA and s.split('\t')[1] in elment)]
        print('ok-kötés: törölt %d, új %d' % (len(ok0.splitlines()) - len(ok1), len(ok_sorok)))
        f.write(diff(OK_TABLA, ok0, ''.join(ok1) + ''.join(x + '\n' for x in ok_sorok)))
    ir('folt/szotar_hu_javitas_igazolas.tsv', 'a törölt és igazított BDB-javítósorok', [TABLA, HU],
       ['strong', 'sorszam', 'hibas_alak', 'javitott_alak', 'a_csere_utan', 'allapot'], igazolas)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('használat: python szotar_folt.py UTANA_GYOKER')
    futtat(sys.argv[1])
