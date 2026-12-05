"""F241.Z16 (DT-F241z16b, DT-F241z16c): a Jób 41, a 4Móz 30 és a Hós 12 sorainak felvétele a javító bemenetbe —
konkordancia/Karoli_versmegfeleltetes_javitas.tsv (a F146 / DT-F146b Jóel-mintája szerint).

Halmaz: a naplok/F146_mt_felmeres.tsv `elteres` + `rendben` sorai e három fejezetben (Károli = KJV ≠ MT):
Jób 41:1–34 → MT 40:25–32, 41:1–26 (34 sor); 4Móz 30:1–16 → MT 30:2–17 (16 sor); Hós 12:1–14 → MT 12:2–15 (14 sor).
Tanú (a F146 mérése, a tábla igehely_mt-je és a Macula `karoli` oszlopa nélkül): a TAHOT_kivonat.tsv Károli-kulcsú
Strong-sora ↔ a Macula_heber_<könyv>.tsv MT-kulcsú (`ref`) sora; itt ráadásul a két határvers első héber szava
(a Károli-oldalon a TAHOT, az MT-oldalon a Macula) egyezésként ellenőrizve (`tanu()`).
Sor: igehely_kjv = a tábla KJV-párja (= Károli-szám); igehely_mt = a mért MT-vers; osztaly = KEZI;
forras = macula_mt_f146; megjegyzes = a felülírt sor régi értéke + a mérés; proveniencia soronként.
A „régi” tábla RÖGZÍTETT: a 485bdbf5 commit táblája. Őr: a bemenet meglévő sorai bájtra változatlanok; pontosan
64 új adatsor és 1 új fejléc-jegyzet; ha a cél már a kimenet → „változatlan”, nem ír.
Futtatás: python naplok/F241_Z16_versmegf.py [--kimenet FÁJL]. TSV split('\\t') / '\\t'.join(), a csv modul nélkül.
"""
import argparse
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.path.join(ROOT, 'konkordancia')
JAVITAS = os.path.join(K, 'Karoli_versmegfeleltetes_javitas.tsv')
FELMERES = os.path.join(ROOT, 'naplok', 'F146_mt_felmeres.tsv')
BASE = '485bdbf5'
FORRAS = 'macula_mt_f146'
TS = '2026-12-05'
# fejezet -> (sorok száma, Macula-fájl, döntés)
FEJEZETEK = {
    ('Jób', '41'): (34, 'Macula_heber_Job.tsv', 'DT-F241z16b'),
    ('4Móz', '30'): (16, 'Macula_heber_Numeri.tsv', 'DT-F241z16c'),
    ('Hós', '12'): (14, 'Macula_heber_Hoseas.tsv', 'DT-F241z16c'),
}
N = sum(v[0] for v in FEJEZETEK.values())
JELOLO = '# F241.Z16 ('
JEGYZET = ('# F241.Z16 (DT-F241z16b, DT-F241z16c): + %d sor, a Jób 41:1–34 → MT 40:25–41:26, a 4Móz 30:1–16 → MT 30:2–17 '
           'és a Hós 12:1–14 → MT 12:2–15 (osztaly=KEZI kitöltött igehely_mt-vel, Károli = KJV ≠ MT); '
           'proveniencia: scope=gepi:Jób 41, 4Móz 30, Hós 12 | forras=naplok/F146_mt_felmeres.tsv (TAHOT_kivonat.tsv + '
           'Macula_heber_*.tsv ref) + a határversek első héber szava (naplok/F241_Z16_versmegf.py tanu) | ts=%s' % (N, TS))
# a határversek: Károli-vers -> MT-vers (az első héber szó tanúja)
HATAR = [('Jób 41:1', 'JOB 40:25'), ('Jób 41:9', 'JOB 41:1'), ('4Móz 30:1', 'NUM 30:2'), ('Hós 12:1', 'HOS 12:2')]
MACULA = {'Jób': 'Macula_heber_Job.tsv', '4Móz': 'Macula_heber_Numeri.tsv', 'Hós': 'Macula_heber_Hoseas.tsv'}


def tanu():
    """A határversek első héber szava: TAHOT (Károli-kulcs) == Macula (MT-kulcs). -> [(karoli, mt, szo)]."""
    elso_tahot = {}
    kell = {k for k, _ in HATAR}
    with open(os.path.join(K, 'TAHOT_kivonat.tsv'), encoding='utf-8') as f:
        for s in f:
            p = s.rstrip('\n').split('\t')
            if p[0] in kell and p[0] not in elso_tahot and p[1] not in ('H9001', 'H9002', 'H9003'):
                elso_tahot[p[0]] = p[1]
    ki = []
    for karoli, mt in HATAR:
        elso_mac = None
        with open(os.path.join(K, MACULA[karoli.split(' ')[0]]), encoding='utf-8') as f:
            for s in f:
                p = s.rstrip('\n').split('\t')
                if len(p) > 7 and p[1].split('!')[0] == mt and p[7]:
                    elso_mac = p[7]
                    break
        assert elso_tahot.get(karoli) == elso_mac, ('a határvers tanúja nem egyezik', karoli, mt, elso_tahot.get(karoli), elso_mac)
        ki.append((karoli, mt, elso_mac))
    return ki


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kimenet', default=JAVITAS)
    a = ap.parse_args()
    for karoli, mt, szo in tanu():
        print('tanú: Károli %s első héber szava = MT %s első szava (%s)' % (karoli, mt, szo))
    regi_tabla = subprocess.run(['git', 'show', '%s:konkordancia/Karoli_versmegfeleltetes.tsv' % BASE], cwd=ROOT,
                                capture_output=True, check=True).stdout.decode('utf-8').split('\n')
    tabla = {}
    for s in regi_tabla:
        if s and not s.startswith('#'):
            p = s.split('\t')
            tabla[p[0]] = p
    uj = {}
    with open(FELMERES, encoding='utf-8') as f:
        for s in f:
            p = s.rstrip('\n').split('\t')
            if s.startswith('#') or (p[0], p[1]) not in FEJEZETEK:
                continue
            assert p[11] == 'elteres' and p[13] == 'rendben' and p[8] == '1-1', p
            _, macula, dontes = FEJEZETEK[(p[0], p[1])]
            kk, kjv, mt, ja = p[3], p[5], p[6], p[9]
            r = tabla[kk]
            assert r[3] == 'KJV' and r[2] == '' and r[1] == kjv == kk.split(' ')[1], kk
            uj[kk] = '\t'.join([
                kk, kjv, mt, 'KEZI', FORRAS,
                'elozo: %s · mért MT %s (J=%s, 1-1; a fejezet határversének első héber szava egyezik)' % ('|'.join(r[1:6]), mt, ja),
                'scope=gepi:%s (blokk: Károli c-1..c+1 ↔ MT c-2..c+2) | forras=TAHOT_kivonat.tsv+%s(ref) '
                '| eszkoz=naplok/F146_mt_felmeres.py+naplok/F241_Z16_versmegf.py | dontes=%s | ts=%s'
                % (kk.rsplit(':', 1)[0], macula, dontes, TS)])
    for (konyv, fej), (n, _, _) in FEJEZETEK.items():
        assert sum(1 for k in uj if k.startswith('%s %s:' % (konyv, fej))) == n, (konyv, fej)
    assert len(uj) == N, len(uj)

    with open(JAVITAS, encoding='utf-8', newline='') as f:
        be = f.read().split('\n')
    if be and be[-1] == '':
        be = be[:-1]
    fej = [s for s in be if s.startswith('#') and not s.startswith(JELOLO)]
    oszlop = [s for s in be if not s.startswith('#')][0]
    adat = {s.split('\t')[0]: s for s in be if not s.startswith('#') and s != oszlop}
    for k, v in adat.items():
        if k in uj:
            assert v == uj[k], 'eltérő meglévő sor: %s' % k
    ki_adat = {k: v for k, v in adat.items() if k not in uj}
    ki_adat.update(uj)
    ki = fej + [JEGYZET, oszlop] + [ki_adat[k] for k in sorted(ki_adat)]

    # őr: a meglévő sorok bájtra változatlanok, sorrendjük is; pontosan N új sor
    regi_marad = [s for s in be if not s.startswith(JELOLO) and s.split('\t')[0] not in uj]
    uj_marad = [s for s in ki if not s.startswith(JELOLO) and s.split('\t')[0] not in uj]
    assert regi_marad == uj_marad, 'a meglévő sorok változtak'
    assert len(ki) == len(regi_marad) + N + 1

    tartalom = '\n'.join(ki) + '\n'
    if os.path.exists(a.kimenet):
        with open(a.kimenet, encoding='utf-8', newline='') as f:
            if f.read() == tartalom:
                print('változatlan: %s (%d sor)' % (a.kimenet, len(ki)))
                return
    with open(a.kimenet, 'w', encoding='utf-8', newline='\n') as f:
        f.write(tartalom)
    print('írva: %s (%d sor; ebből %d új sor; a meglévő %d sor bájtra változatlan)' % (a.kimenet, len(ki), N, len(regi_marad)))


if __name__ == '__main__':
    main()
