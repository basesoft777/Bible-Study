"""F241.Z16: a naplok/F241_Z16_mondatok.tsv olvasható alakja — naplok/F241_Z16_mondatok.md.

Az integrátor a lapon olvassa át merge előtt (a döntésfájl 2026-12-05-i sora). Az új mondat (a main-en nem létező
kulcs) `dontes=var`; a módosított mondat `dontes=modositas`. Futtatás: python naplok/F241_Z16_mondatok_md.py
TSV split('\\t'), a csv modul nélkül.
"""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BE = os.path.join(GYOKER, 'naplok', 'F241_Z16_mondatok.tsv')
KI = os.path.join(GYOKER, 'naplok', 'F241_Z16_mondatok.md')


def _uj(regi):
    return not regi or regi == '(új kulcs)'


def _cella(s):
    return (s or '—').replace('|', '\\|').replace('\n', ' ')


def main():
    with open(BE, encoding='utf-8') as f:
        sorok = [s.rstrip('\n').split('\t') for s in f if s.strip()]
    fej, adat = sorok[0], sorok[1:]
    assert fej == ['tetel', 'tabla', 'kulcs', 'regi', 'uj', 'hol'], fej
    ki = ['# F241.Z16 — a javítókör új és módosított mondatai',
          '',
          '*Generált: `python naplok/F241_Z16_mondatok_md.py` a `naplok/F241_Z16_mondatok.tsv`-ből (a csere-eszköz, '
          '`naplok/F241_Z16_csere.py` írja). A „régi” a main 4592d666 szövege; az új mondat (`dontes=var`) az integrátor '
          'átolvasására vár, a módosított (`dontes=modositas`) a régi helyén áll.*',
          '',
          '%d mondat: %d új, %d módosított.' % (len(adat), sum(1 for s in adat if _uj(s[3])), sum(1 for s in adat if not _uj(s[3]))),
          '',
          '| # | tétel | hol látszik | tábla · kulcs | régi | új | döntés |',
          '|---|---|---|---|---|---|---|']
    for i, (tetel, tabla, kulcs, regi, uj, hol) in enumerate(adat, start=1):
        ki.append('| %d | %s | %s | %s · `%s` | %s | %s | %s |' % (
            i, _cella(tetel), _cella(hol), tabla, kulcs.replace('|', '\\|'), _cella(regi), _cella(uj),
            'var' if _uj(regi) else 'modositas'))
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki) + '\n')
    print('írva: %s (%d mondat)' % (KI, len(adat)))


if __name__ == '__main__':
    main()
