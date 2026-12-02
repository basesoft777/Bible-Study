#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
akadaly_szemle.py -- gépi akadály-jelentés az integrátornak (F252, DT1020 kiegészítője „Saját integrátori ütem”; Fable-tanácsadó 3. rész).

Három forrásból, az utolsó `--nap` napra (alap: 1):
  1. a gép sorának várakozási naplója (`gepsor.py`, `~/.pardes/gepsor_naplo.tsv`): jegyek, várt és futott perc, módonként és
     worktree-nként; a vég nélküli (megszakadt vagy még futó) jegyek;
  2. a session-átiratok kontextus-bontása (`kontextus_bontas.py`, `~/.claude/projects`): ágonként a sessionök száma (a csere = sessionök
     száma − 1), sessiononként a záró kontextus és a csere valószínű oka (≥ 250 ezer: kontextus; különben: más, az átadó mondja meg),
     a várakozó fordulók és a legtöbbet visszaadó eszköz;
  3. a `gh` (GitHub CI): az elbukott futások, az ismétlődők (ugyanaz a workflow ugyanazon az ágon legalább kétszer).
Az integrátor csak olvas és javasol; a jelentés nem dönt. A `gh` hibája nem állítja meg (a szakasz „nem elérhető”).
Az első sor a mért lelet számmal (BRIEF_SABLON „Jelentés”).

Használat:
    python eszkozok/akadaly_szemle.py [--nap 1] [--ag 218c] [--ki naplok/AKADALY_SZEMLE_<dátum>.md]
Az integrátor ütemezett futása (napi kétszer): a PR leírása adja a parancsot és a feladat szövegét.
"""
import argparse
import json
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import gepsor  # noqa: E402
import kontextus_bontas  # noqa: E402

CSERE_KONTEXTUS = 250000


def _perc(mp):
    return (mp or 0) / 60.0


def sor_szakasz(naplo_sorok, hatar):
    """A gép sora: (szöveges sorok, összes várt perc, jegyszám)."""
    ossz = {k: v for k, v in gepsor.naplo_osszesit(naplo_sorok).items() if (v['belep'] or '') >= hatar}
    if not ossz:
        return ['- A várakozási naplóban nincs jegy az időszakban (a régi kódú példányok nem naplóznak).'], 0.0, 0
    vart = sum(_perc(v['vart_mp']) for v in ossz.values())
    sorok = ['- %d jegy; várakozás összesen %.0f perc, a leghosszabb %.0f perc; futás összesen %.0f perc.'
             % (len(ossz), vart, max(_perc(v['vart_mp']) for v in ossz.values()), sum(_perc(v['futott_mp']) for v in ossz.values()))]
    modok = {}
    wt = {}
    for v in ossz.values():
        m = modok.setdefault(v['mod'], [0, 0.0])
        m[0] += 1
        m[1] += _perc(v['vart_mp'])
        w = wt.setdefault(os.path.basename(v['worktree'] or '?'), [0, 0.0])
        w[0] += 1
        w[1] += _perc(v['vart_mp'])
    sorok.append('- Módonként: ' + '; '.join('%s %d jegy, %.0f perc várás' % (k, n, p) for k, (n, p) in sorted(modok.items())))
    sorok.append('- Worktree-nként (a legtöbbet várók): ' + '; '.join(
        '%s %d jegy, %.0f perc' % (k, n, p) for k, (n, p) in sorted(wt.items(), key=lambda kv: -kv[1][1])[:5]))
    vegtelen = [v for v in ossz.values() if v['indul'] and not v['vege']]
    if vegtelen:
        sorok.append('- Vég nélküli jegy (megszakadt vagy még fut): ' + '; '.join(
            '%s %s' % (os.path.basename(v['worktree'] or '?'), v['leiras']) for v in vegtelen[:5]))
    return sorok, vart, len(ossz)


def session_szakasz(bontasok, lanc=None):
    """Sessionök és cserék ágonként (`lanc` megadásakor, pl. a 218c-gazda ágankénti sessionjei, egy láncként): (szöveges sorok, cserék
    száma, kontextus miatti cserék száma)."""
    if not bontasok:
        return ['- Nincs átirat az időszakban.'], 0, 0
    agak = {}
    for b in bontasok:
        agak.setdefault(('lánc: ' + lanc) if lanc else (b['ag'] or '?'), []).append(b)
    sorok = []
    csere = kontextus_csere = 0
    for ag, bl in sorted(agak.items(), key=lambda kv: -len(kv[1])):
        bl.sort(key=lambda b: b['kezdet'] or '')
        n = len(bl) - 1
        csere += n
        okok = []
        for b in bl[:-1]:
            if b['csucs_kontextus'] >= CSERE_KONTEXTUS:
                kontextus_csere += 1
                okok.append('%d ezer (kontextus)' % (b['csucs_kontextus'] // 1000))
            else:
                okok.append('%d ezer (más ok: az átadó szerint)' % (b['csucs_kontextus'] // 1000))
        var = sum(b['varakozo_fordulok'] for b in bl)
        o = kontextus_bontas.osszesit(bl)
        fo = max(o['eszkozok'].items(), key=lambda kv: kv[1]['bajt'])[0] if o['eszkozok'] else '-'
        sorok.append('- `%s`: %d session, %d csere%s; várakozó forduló %d; a legtöbbet visszaadó eszköz: %s'
                     % (ag, len(bl), n, (' (záró csúcs: ' + ', '.join(okok) + ')') if okok else '', var, fo))
    return sorok, csere, kontextus_csere


def gh_bukasok(nap, futtat=None):
    """Az elbukott CI-futások listája ([{workflowName, headBranch, createdAt, displayTitle}]) vagy None (a gh nem elérhető)."""
    futtat = futtat or (lambda argv: subprocess.run(argv, capture_output=True, encoding='utf-8', timeout=60))
    try:
        r = futtat(['gh', 'run', 'list', '--status', 'failure', '--limit', '200',
                    '--json', 'workflowName,headBranch,createdAt,displayTitle'])
        if r.returncode != 0:
            return None
        adat = json.loads(r.stdout or '[]')
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    hatar = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(time.time() - nap * 86400))
    return [x for x in adat if isinstance(x, dict) and (x.get('createdAt') or '') >= hatar]


def ci_szakasz(bukasok):
    """(szöveges sorok, ismétlődő bukások száma)."""
    if bukasok is None:
        return ['- A `gh` nem elérhető: a CI-szakasz kimaradt.'], 0
    csop = {}
    for x in bukasok:
        csop.setdefault((x.get('workflowName'), x.get('headBranch')), []).append(x)
    ism = sorted(((k, v) for k, v in csop.items() if len(v) >= 2), key=lambda kv: -len(kv[1]))
    sorok = ['- %d elbukott CI-futás; ismétlődő (azonos workflow és ág, ≥ 2): %d.' % (len(bukasok), len(ism))]
    for (wf, ag), v in ism[:8]:
        sorok.append('  - `%s` / `%s`: %d× (utolsó: %s)' % (ag, wf, len(v), max(x.get('displayTitle') or '' for x in v)[:80]))
    return sorok, len(ism)


def jelentes(nap=1.0, ag=None, naplo_ut=None, atirat_konyvtar=None, gh_fn=None, most=None):
    most = time.time() if most is None else most
    hatar = time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(most - nap * 86400))
    sor_sorok, vart, jegy = sor_szakasz(gepsor.naplo_olvas(naplo_ut or gepsor.naplo_utvonal()), hatar)
    bl = kontextus_bontas.atiratok(atirat_konyvtar or os.path.join(os.path.expanduser('~'), '.claude', 'projects'), ag, nap, most)
    s_sorok, csere, k_csere = session_szakasz(bl, ag)
    c_sorok, ism = ci_szakasz((gh_fn or gh_bukasok)(nap))
    elso = ('Akadály-szemle (%s, utolsó %g nap%s): a gép sorában %d jegy %.0f perc várakozással; %d session-csere, ebből %d kontextus '
            'miatt; %d ismétlődő CI-bukás.' % (time.strftime('%Y-%m-%d %H:%M', time.localtime(most)), nap,
                                              ', ág: ' + ag if ag else '', jegy, vart, csere, k_csere, ism))
    return '\n'.join([elso, '', '## A gép sora'] + sor_sorok + ['', '## Sessionök és cserék'] + s_sorok +
                     ['', '## Ismétlődő CI-bukások'] + c_sorok +
                     ['', '*Gépi jelentés (`eszkozok/akadaly_szemle.py`); az integrátor olvas és javasol, a jelentés nem dönt.*']) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description='Gépi akadály-jelentés (F252).')
    ap.add_argument('--nap', type=float, default=1.0)
    ap.add_argument('--ag', help='csak ezek az ágak a session-szakaszban (regex)')
    ap.add_argument('--ki', help='a jelentés fájlba (különben a kimenetre)')
    a = ap.parse_args(argv)
    szoveg = jelentes(a.nap, a.ag)
    if a.ki:
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        print(szoveg.split('\n', 1)[0])
    else:
        print(szoveg, end='')
    return 0


if __name__ == '__main__':
    sys.exit(main())
