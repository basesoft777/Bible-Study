"""F241 (KI23.13): az üres igehely_mt-jű táblasorok közül azok listája, amelyeknél az azonosság igazolt.

Igazolt: a mérés (versszam_meres.py, a mai táblán) legalább egy tanúja az azonos számot adja és a másik nem mond ellent,
VAGY az itelet.tsv `marad` ítélete. Kimenet: ures_igazolt.tsv (egy oszlop). A nem igazolt üres sorok a „nyitottak”.
Futtatás: python naplok/BEOLVASZTAS/versszam/ures_igazolt.py
"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

import versszam_meres as M  # noqa: E402

KIMENET = os.path.join(M.ITT, 'ures_igazolt.tsv')


def main():
    ss = M.meres(M.TABLA)[0]
    itelet = M.itelet()
    ures = [s for s in ss if s['kat'] != 'hianyzo_sor' and not s['mt_mai']]
    ig, nyitott, stat = [], [], {'tanu': 0, 'itelet': 0}
    for s in ures:
        n = '%d:%d' % s['k']
        a, b = s['a_mt'], s['b_mt']
        if n in (a, b) and a in (n, '') and b in (n, ''):
            stat['tanu'] += 1
            ig.append(s['hely'])
        elif itelet.get(s['hely'], ('', ''))[1] == 'marad':
            stat['itelet'] += 1
            ig.append(s['hely'])
        else:
            nyitott.append(s)
    with open(M.TABLA, 'rb') as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    fej = ['# az üres igehely_mt-jű, igazoltan azonos számozású Károli-versek (a Neh 7:68 és a többi nyitott kimarad)',
           '# proveniencia: scope=ÓSZ, %d üres sorból %d igazolt | forras=Karoli_versmegfeleltetes.tsv (sha256=%s) + mérés '
           '(TAHOT_kivonat.tsv, KJV_Strongs_teljes.tsv, Macula_heber_*.tsv) + itelet.tsv | '
           'eszkoz=naplok/BEOLVASZTAS/versszam/ures_igazolt.py | ts=%s' % (len(ures), len(ig), sha, M.TS),
           '# az összevont verseknél az azonosság csak az első MT-versre áll, a lista: osszevont_versek.tsv',
           'igehely_karoli']
    with open(KIMENET, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fej + ig) + '\n')
    print('üres sor %d = igazolt %d (tanú %d, ítélet %d) + nyitott %d' % (len(ures), len(ig), stat['tanu'],
                                                                     stat['itelet'], len(nyitott)))
    for s in nyitott:
        print('  nyitott: %s | A=%s %s | B=%s %s | %s' % (s['hely'], s['a_mt'] or '-', s['a_szint'], s['b_mt'] or '-',
                                                        s['b_szint'], s['megj']))


if __name__ == '__main__':
    main()
