"""F241 (KI23.13): a mérésből és a kézi ítéletből a `ket_tanu_f241` sorok előállítása a bemenet.tsv-be.

Bemenet: meres.tsv (a javítás ELŐTTI mérés) `mindketto_uj` sorai + itelet.tsv `iras` és `nyitott` sorai (az ítélet
felülírja a mérést; a `marad` ítéletű vers kimarad) + az alap-tábla a gitből (ALAP). A `nyitott` vers (Neh 7:68) üres
igehely_mt-vel, KEZI osztállyal kerül be: az üres cella ott nem jelent azonos számot. Kimenet: bemenet.tsv, a javítótábla
oszlopaival; determinisztikus. A javítótáblát (konkordancia/Karoli_versmegfeleltetes_javitas.tsv) nem írja: a javítás
kizárólag a fő táblában él, a csere-naplóval (versszam_naplo.py).
Az igehely_kjv az alap-tábla értéke (hiányzó sornál a mérés talált KJV-verse); a `elozo:` a felülírt sor régi értéke.
Futtatás: python naplok/BEOLVASZTAS/versszam/bemenet_general.py
TSV-olvasás split('\\t'), írás '\\t'.join (a csv modul nélkül).
"""
import os
import re
import subprocess
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
ALAP = 'c4d20be550e54bd626a1459f6803895a1d177405'
TABLA_REL = 'konkordancia/Karoli_versmegfeleltetes.tsv'
BEMENET = os.path.join(ITT, 'bemenet.tsv')
FEJ = ['igehely_karoli', 'igehely_kjv', 'igehely_mt', 'osztaly', 'forras', 'megjegyzes', 'proveniencia']
FORRAS = 'ket_tanu_f241'
TS = '2026-12-22'
ESZKOZ_MERO = 'naplok/BEOLVASZTAS/versszam/versszam_meres.py'
ESZKOZ = 'naplok/BEOLVASZTAS/versszam/bemenet_general.py'
NYITOTT_MEGJ = {'Neh 7:68': 'NYITOTT: a vers (lovak, öszvérek) a Macula WLC-szövegében nincs meg; az MT 7:68 a Károli 7:69; '
                            'az üres igehely_mt itt nem azonosat jelent (naplok/BEOLVASZTAS/versszam/itelet.tsv)'}
SZINT = {'kozvetlen': 'közvetlen', 'kozrefogott': 'közrefogott', 'osszevonas': 'összevonás'}


def rekordok(szoveg):
    """TSV-szöveg (a `#` sorok nélkül) -> {első mező: {oszlop: érték}}."""
    sorok = [s.split('\t') for s in szoveg.split('\n') if s and not s.startswith('#')]
    fej, out = sorok[0], {}
    for p in sorok[1:]:
        assert len(p) == len(fej) and p[0] not in out, p[0]
        out[p[0]] = dict(zip(fej, p))
    return out


def fajl(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read()


def alap_tabla():
    r = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (ALAP, TABLA_REL)], capture_output=True, check=True)
    return r.stdout.decode('utf-8')


def meres_indok(d):
    """A gépi sor megjegyzése; ha valamelyik tanú csak közrefogott, a tényleges döntési szintekkel."""
    megj = 'F241: a két szövegtanú (TAHOT, KJV-Strong) azonos MT-verset ad'
    if 'kozrefogott' in (d['a_szint'], d['b_szint']):
        megj += ' (TAHOT: %s; KJV-Strong: %s)' % (SZINT[d['a_szint']], SZINT[d['b_szint']])
    return megj


def sorok_eloallit(meres, itelet, tabla):
    cel = {k: d['a_mt'] for k, d in meres.items() if d['kategoria'] == 'mindketto_uj' and k not in itelet}
    cel.update({k: d['itelet_mt'] for k, d in itelet.items() if d['dontes'] in ('iras', 'nyitott')})
    assert {k for k, d in itelet.items() if d['dontes'] == 'nyitott'} == set(NYITOTT_MEGJ)
    uj, stat = [], Counter()
    for kk in sorted(cel):
        mt = cel[kk]
        konyv, kar = kk.rsplit(' ', 1)
        d, sor = meres.get(kk), tabla.get(kk)
        if sor:
            kjv = sor['igehely_kjv']
            elozo = 'elozo: %s|%s|%s|%s|%s' % tuple(sor[o] for o in ('igehely_kjv', 'igehely_mt', 'osztaly', 'forras',
                                                                     'megjegyzes'))
        else:
            kjv = re.search(r'talált KJV (\d+:\d+)', d['megj']).group(1)
            elozo = 'potolt: nincs_sor'
        assert kjv and (kk in NYITOTT_MEGJ) == (not mt) and mt != kar, (kk, kjv, mt)
        megj = [elozo]
        ossz = sorted({m.group(1) for m in re.finditer(r'[AB]:%s\+(\d+:\d+)=' % mt, d['osszevonas'])}) if d and mt else []
        if ossz:
            megj.append('összevont vers: MT %s+%s, a cellában az első MT-vers, a második: %s'
                        % (mt, '+'.join(ossz), ', '.join(ossz)))
        if kk in itelet:
            megj.append(NYITOTT_MEGJ.get(kk) or
                        'kézi ítélet (naplok/BEOLVASZTAS/versszam/itelet.tsv): %s' % itelet[kk]['indok'])
            prov = ('scope=manual | forras=naplok/BEOLVASZTAS/versszam/itelet.tsv+Karoli_1908.tsv | eszkoz=%s | ts=%s'
                    % (ESZKOZ, TS))
            stat['nyitott' if kk in NYITOTT_MEGJ else 'itelet'] += 1
        else:
            megj.append(meres_indok(d))
            prov = ('scope=gepi:%s %s | forras=TAHOT_kivonat.tsv+KJV_Strongs_teljes.tsv+Macula_heber_*.tsv(ref) | eszkoz=%s '
                    '| ts=%s' % (konyv, kar.split(':')[0], ESZKOZ_MERO, TS))
            stat['meres'] += 1
        mezok = [kk, kjv, mt, 'KEZI', FORRAS, ' · '.join(megj), prov]
        assert not any('\t' in x or '\n' in x for x in mezok)
        uj.append('\t'.join(mezok))
    return uj, stat


def main():
    uj, stat = sorok_eloallit(rekordok(fajl(os.path.join(ITT, 'meres.tsv'))),
                              rekordok(fajl(os.path.join(ITT, 'itelet.tsv'))), rekordok(alap_tabla()))
    fejlec = [
        '# F241 KI23.13 (D60): %d sor, az ÓSZ igehely_mt két szövegtanús mérése (%d gépi, %d kézi ítéletű, %d nyitott sor), '
        'a versszam_naplo.py bemenete; nem javítótábla' % (len(uj), stat['meres'], stat['itelet'], stat['nyitott']),
        '# proveniencia: scope=ÓSZ, %d Károli-vers | forras=meres.tsv + itelet.tsv + %s:%s | eszkoz=%s | ts=%s'
        % (len(uj), ALAP[:9], TABLA_REL, ESZKOZ, TS),
    ]
    with open(BEMENET, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fejlec + ['\t'.join(FEJ)] + uj) + '\n')
    print('bemenet.tsv: %d sor (%s)' % (len(uj), dict(stat)))


if __name__ == '__main__':
    main()
