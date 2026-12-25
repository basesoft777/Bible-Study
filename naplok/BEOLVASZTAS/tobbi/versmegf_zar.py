"""KI23.3 (kapitányi döntés, 2026-12-23): a versmegfeleltetés zárfájljának (versmegf_zar.tsv) előállítója.

A zár a konkordancia/Karoli_versmegfeleltetes_javitas.tsv minden sorához a fő tábla teljes sorának SHA-1-ét rögzíti, hogy
a sorok a javítótábla kiürítése után is védve legyenek (az őr: eszkozok/versmegf_javitas.py, `naplo_or` (d) pont).

Módok (python naplok/BEOLVASZTAS/tobbi/versmegf_zar.py [--ellenoriz]):
  (nincs)       előállítás; csak nem üres javítótáblával; meglévő, eltérő tartalmú zárfájlt nem ír felül
  --ellenoriz   nem ír: nem üres javítótáblánál a zárfájl = a friss előállítás, bájtra; üresnél a fő tábla = zár + napló

Ha egy javítótábla-kulcsot élő csere-naplósor ír, a zár a javítótábla szerinti sort rögzíti (a visszavonás oda áll vissza).
Olvasás split('\t'), írás '\t'.join (a csv modul tilos).
"""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(ITT))), 'eszkozok'))
import versmegf_javitas as V  # noqa: E402

# Rögzített időbélyeg: a döntés dátuma, nem a futásé; így a kimenet determinisztikus.
TS = '2026-12-23'


class ZarHiba(Exception):
    pass


def general(javitas=None, tabla=None, naplo=None):
    """-> a zárfájl teljes szövege; üres javítótáblánál vagy a táblától eltérő javítósornál ZarHiba."""
    jav = V.betolt(V.JAVITAS if javitas is None else javitas)
    if not jav:
        raise ZarHiba('a javítótábla üres: a zár nem állítható elő (a meglévő zárfájl marad érvényben)')
    if len(jav) != V.ZAR_DB:
        raise ZarHiba('a javítótábla %d sora a várt %d helyett' % (len(jav), V.ZAR_DB))
    _fej, _oszlop, adat = V._bont(V.rows(V.TABLA if tabla is None else tabla))
    elo = V._naplo_elo(V.NAPLO if naplo is None else naplo)
    sorok, eltero = [], []
    for k in sorted(jav):
        sor = '\t'.join((k,) + jav[k])
        if k not in elo and adat.get(k) != sor:
            eltero.append(k)
        sorok.append('\t'.join([k, jav[k][3], V.sor_hash(sor)]))
    if eltero:
        raise ZarHiba('a fő tábla %d sora eltér a javítótáblától (%s …): hibás állapotot nem zárolunk'
                      % (len(eltero), ', '.join(eltero[:5])))
    fej = ['# GENERÁLT: naplok/BEOLVASZTAS/tobbi/versmegf_zar.py — kézzel nem szerkesztendő.',
           '# proveniencia: scope=Karoli_versmegfeleltetes_javitas.tsv minden sora (%d) | forras=konkordancia/'
           'Karoli_versmegfeleltetes.tsv + konkordancia/Karoli_versmegfeleltetes_javitas.tsv | ts=%s' % (len(sorok), TS),
           '\t'.join(V.ZAR_FEJ)]
    return '\n'.join(fej + sorok) + '\n'


def _olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read()


def ir(ut=None, javitas=None):
    """Előállítja a zárfájlt. -> True, ha írt; False, ha már azonos; eltérő meglévő fájlnál ZarHiba."""
    ut = V.ZAR if ut is None else ut
    szoveg = general(javitas)
    if os.path.exists(ut):
        if _olvas(ut) == szoveg:
            return False
        raise ZarHiba('a meglévő zárfájl eltér a friss előállítástól, nem írom felül: %s' % ut)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    return True


def ellenoriz(ut=None, javitas=None):
    """Nem ír. -> az ellenőrzés módját leíró szöveg; eltérésnél ZarHiba vagy V.HalmazOrHiba."""
    ut = V.ZAR if ut is None else ut
    javitas = V.JAVITAS if javitas is None else javitas
    V.zar_betolt(ut)
    jav = V.betolt(javitas)
    if not jav:
        V.naplo_or(V.rows(V.TABLA), javitas=jav, zar=ut)
        return 'a javítótábla üres; a fő tábla egyezik a zárral (és a naplóval)'
    if _olvas(ut) != general(javitas):
        raise ZarHiba('a zárfájl eltér a friss előállítástól: %s' % ut)
    return 'a zárfájl bájtra azonos a friss előállítással'


def main(argv):
    if argv not in ([], ['--ellenoriz']):
        print('használat: python naplok/BEOLVASZTAS/tobbi/versmegf_zar.py [--ellenoriz]', file=sys.stderr)
        return 2
    try:
        if argv:
            print('zár rendben (%d sor): %s' % (V.ZAR_DB, ellenoriz()))
        else:
            print('zárfájl %s: %s' % ('elkészült' if ir() else 'már naprakész, nem írtam', V.ZAR))
    except (ZarHiba, V.HalmazOrHiba) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
