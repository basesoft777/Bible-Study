"""F241 (KI23.13): a mérésből és a kézi ítéletből a javító bemenet `ket_tanu_f241` sorainak előállítása.

Bemenet: meres.tsv (a javítás ELŐTTI mérés) `mindketto_uj` sorai + itelet.tsv `iras` sorai (az ítélet felülírja a mérést;
a `marad` és a `nyitott` ítéletű vers kimarad). Kimenet: a konkordancia/Karoli_versmegfeleltetes_javitas.tsv vége.
Idempotens: a már ott lévő `ket_tanu_f241` sorokat és a saját `#` sort cseréli, minden más sor bájtra változatlan.
Az igehely_kjv a tábla mai értéke (hiányzó sornál a mérés talált KJV-verse). A `elozo:` a felülírt táblasor
régi értéke; ha a táblasor már F241-es (újrafuttatás), a javító bemenet meglévő sorából veszi.
Futtatás: python naplok/BEOLVASZTAS/versszam/bemenet_general.py
TSV-olvasás split('\\t'), írás '\\t'.join (a csv modul nélkül).
"""
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
TABLA = os.path.join(ROOT, 'konkordancia', 'Karoli_versmegfeleltetes.tsv')
JAVITAS = os.path.join(ROOT, 'konkordancia', 'Karoli_versmegfeleltetes_javitas.tsv')
FORRAS = 'ket_tanu_f241'
TS = '2026-12-22'
FEJSOR_ELO = '# F241 KI23.13'
ESZKOZ_MERO = 'naplok/BEOLVASZTAS/versszam/versszam_meres.py'
ESZKOZ = 'naplok/BEOLVASZTAS/versszam/bemenet_general.py'


def sorok(path):
    with open(path, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\r\n')
            if s and not s.startswith('#'):
                yield s.split('\t')


def rekordok(path):
    it = sorok(path)
    fej = next(it)
    out = {}
    for p in it:
        assert len(p) == len(fej), (path, p[0])
        out[p[0]] = dict(zip(fej, p))
    return out


def main():
    meres = rekordok(os.path.join(ITT, 'meres.tsv'))
    itelet = rekordok(os.path.join(ITT, 'itelet.tsv'))
    tabla = rekordok(TABLA)
    with open(JAVITAS, encoding='utf-8', newline='') as f:
        regi_szoveg = f.read()
    assert regi_szoveg.endswith('\n') and '\r' not in regi_szoveg
    regi = regi_szoveg[:-1].split('\n')
    regi_f241 = {s.split('\t')[0]: s.split('\t') for s in regi
                 if not s.startswith('#') and s.split('\t')[4:5] == [FORRAS]}
    marad_sorok = [s for s in regi if not s.startswith(FEJSOR_ELO)
                   and (s.startswith('#') or s.split('\t')[4:5] != [FORRAS])]
    foglalt = {s.split('\t')[0] for s in marad_sorok if not s.startswith('#')}

    cel = {k: d['a_mt'] for k, d in meres.items() if d['kategoria'] == 'mindketto_uj' and k not in itelet}
    cel.update({k: d['itelet_mt'] for k, d in itelet.items() if d['dontes'] == 'iras'})

    uj, stat = [], Counter()
    for kk in sorted(cel):
        mt = cel[kk]
        konyv, kar = kk.rsplit(' ', 1)
        d, sor = meres.get(kk), tabla.get(kk)
        if sor and sor['forras'] != FORRAS:
            kjv = sor['igehely_kjv']
            elozo = 'elozo: %s|%s|%s|%s|%s' % tuple(sor[o] for o in ('igehely_kjv', 'igehely_mt', 'osztaly', 'forras',
                                                                     'megjegyzes'))
        elif sor:
            kjv = sor['igehely_kjv']
            elozo = regi_f241[kk][5].split(' · ')
            vege = next(i for i, x in enumerate(elozo) if x.startswith(('F241: ', 'összevont', 'kézi ítélet')))
            elozo = ' · '.join(elozo[:vege])
        else:
            kjv = re.search(r'talált KJV (\d+:\d+)', d['megj']).group(1)
            elozo = 'potolt: nincs_sor'
        assert kjv and mt and mt != kar, (kk, kjv, mt)
        megj = [elozo]
        ossz = re.findall(r'[AB]:\d+:\d+\+(\d+:\d+)=', d['osszevonas']) if d else []
        ossz = sorted({m.group(2) for m in re.finditer(r'[AB]:(%s)\+(\d+:\d+)=' % mt, d['osszevonas'])}) if ossz else []
        if ossz:
            megj.append('összevont vers: MT %s+%s, a cellában az első MT-vers, a második: %s'
                        % (mt, '+'.join(ossz), ', '.join(ossz)))
        if kk in itelet:
            megj.append('kézi ítélet (naplok/BEOLVASZTAS/versszam/itelet.tsv): %s' % itelet[kk]['indok'])
            prov = ('scope=manual | forras=naplok/BEOLVASZTAS/versszam/itelet.tsv+Karoli_1908.tsv | eszkoz=%s | ts=%s'
                    % (ESZKOZ, TS))
            stat['itelet'] += 1
        else:
            megj.append('F241: a két szövegtanú (TAHOT, KJV-Strong) azonos MT-verset ad')
            prov = ('scope=gepi:%s %s | forras=TAHOT_kivonat.tsv+KJV_Strongs_teljes.tsv+Macula_heber_*.tsv(ref) | eszkoz=%s '
                    '| ts=%s' % (konyv, kar.split(':')[0], ESZKOZ_MERO, TS))
            stat['meres'] += 1
        assert kk not in foglalt, 'a javító bemenetben már van más forrású sor: %s' % kk
        mezok = [kk, kjv, mt, 'KEZI', FORRAS, ' · '.join(megj), prov]
        assert not any('\t' in x or '\n' in x for x in mezok)
        uj.append('\t'.join(mezok))
    fejsor = (FEJSOR_ELO + ' (D60): + %d sor, az ÓSZ igehely_mt két szövegtanús mérése (%d gépi, %d kézi ítéletű sor), '
              'osztaly=KEZI kitöltött igehely_mt-vel; az igehely_kjv változatlan (pótolt sornál a talált KJV-vers); '
              'proveniencia: scope=ÓSZ | forras=naplok/BEOLVASZTAS/versszam/meres.tsv + itelet.tsv | eszkoz=%s | ts=%s'
              % (len(uj), stat['meres'], stat['itelet'], ESZKOZ, TS))
    ki = '\n'.join(marad_sorok + [fejsor] + uj) + '\n'
    # őr: a nem F241-es sorok bájtra változatlanok
    assert [s for s in ki[:-1].split('\n') if not s.startswith(FEJSOR_ELO) and s.split('\t')[4:5] != [FORRAS]] == [
        s for s in regi if not s.startswith(FEJSOR_ELO) and s.split('\t')[4:5] != [FORRAS]]
    with open(JAVITAS, 'w', encoding='utf-8', newline='\n') as f:
        f.write(ki)
    print('F241-sor: %d (%s); változott a fájl: %s' % (len(uj), dict(stat), ki != regi_szoveg))


if __name__ == '__main__':
    main()
