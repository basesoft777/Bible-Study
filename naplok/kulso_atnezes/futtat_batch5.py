"""Más gyártójú független átnézés a #887 KÉSZ diffjén (F243.8): Gemini 4 Hydrogen, batch.
Nem Anthropic, és nem a tervező GPT-6 Sol. A futtat_batch4.py öt kérdése + a kódból hivatkozott
CLAUDE.md-címsorok + a négy kis kapu (eszkozok/ellenorzes/kis_kapuk.py) és a méretkapu.

  python futtat_batch5.py bekuld [--proba]
  python futtat_batch5.py begyujt

Adatvédelem: a futtat_batch.py PROVIDER-beállítása (data_collection: deny, zdr, visszaesés nélkül).
Csak repóbeli fájl megy ki (a diff, az érintett fájlok új állapota, egy grep-kivonat); IRANY.md és
memóriafájl nem. A kulcs nem íródik ki.
"""
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat_batch as fb

REPO = r'E:\Claude\Bible-Study\heuristic-stonebraker-f3959f'
AG = 'origin/claude/f243-karcsusitas-7e4237'
ALAP = 'origin/main'
MODELL = 'google/gemini-4-hydrogen'
AR = (0.75, 3.75)
FELADAT = 'f243_kesz_diff'
ITT = fb.ITT


def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, check=True).stdout.decode('utf-8')


def szoveg_epit():
    fej = git('rev-parse', AG).strip()
    diff = git('diff', f'{ALAP}...{AG}')
    fajlok = [f for f in git('diff', '--name-only', f'{ALAP}...{AG}').split() if f]
    # a jelentést a diff már teljesen tartalmazza (új fájl); a nagy fájlokból a teljes új állapot kell
    mell = ''.join(f'\n\n# FÁJL (új állapot, {AG}@{fej[:8]}): {f}\n' + git('show', f'{AG}:{f}')
                   for f in fajlok if f not in ('naplok/F243_jelentes.md', 'eszkozok/ellenorzes/tesztek/test_kis_kapuk.py'))
    regi_claude = git('show', f'{ALAP}:CLAUDE.md')
    hiv = git('grep', '-n', '-E', 'CLAUDE\\.md[^a-zA-Z]{0,4}[„"]', AG, '--', '.', ':!CLAUDE.md', ':!naplok/*',
              ':!archivum/*', ':!DONTESEK.md', ':!NYITOTT_FELADATOK.md', ':!*CHANGELOG*')
    hiv = '\n'.join(s.replace(AG + ':', '', 1)[:300] for s in hiv.splitlines())
    prompt = (
        'Magyarul válaszolj. Független átnéző vagy (nem te írtad sem a tervet, sem a kódot). Egy kutatási projekt mindig '
        'betöltött szabályfájlját (CLAUDE.md) 192 sorról 96 sorra rövidítették: a részlet a MUNKAMENET.md-be, CSAPDAK.md-be, '
        'BRIEF_SABLON.md-be költözött; néhány szöveges szabály helyett gépi kapu áll. Ez a KÉSZ változás (git diff), nem terv. '
        'Mellékelve: a teljes diff, az érintett fájlok új állapota, a régi CLAUDE.md, és egy grep-kivonat: a repó minden olyan sora, '
        'amely a CLAUDE.md egy szakaszára idézőjeles címmel hivatkozik.\n\n'
        'Feladat: keresd meg, mi romlik el a változás UTÁN a gyakorlatban. Különösen: (1) olyan menet (brief nélküli, gyors sávos, '
        'közvetlen kérés, subagent, integrátor), amely az új CLAUDE.md alapján nem tudja meg, hogy egy áthelyezett szabályt meg kell '
        'nyitnia; (2) elveszett szabály (a régi CLAUDE.md-ben volt, sehová nem került, és nem is indokoltan kivezetett); (3) törött '
        'hivatkozás a CLAUDE.md régi szakaszaira — a grep-kivonat minden sorát vesd össze az új CLAUDE.md címsoraival, és azt is, hogy a '
        'hivatkozott címsor alatt ma is az a szabály áll-e, amelyre a hivatkozás mutat; ugyanígy a MUNKAMENET.md, CSAPDAK.md, '
        'BRIEF_SABLON.md új címsoraira mutató hivatkozások létezését; (4) ellentmondás az új CLAUDE.md és a többi fájl között; '
        '(5) jogosultsági rés (ki dönthet, ki merge-elhet, mi a szerkesztőé). '
        '(6) A négy új kis kapu (eszkozok/ellenorzes/kis_kapuk.py: K1 csv-szabály, K2 UTF-8 wrapper, K3 generalt_proba/--kimenet, '
        'K4 egy kéz/K1-próza, K5 ha van), a CLAUDE.md méretkapuja, a gitleaks-lépés és a push_elott.py bekötése: hamis pozitív, hamis '
        'negatív (mit enged át, amit a törölt/rövidített szöveges szabály tiltott), Windows/CRLF, üres diff, törölt vagy átnevezett fájl, '
        'kivétel-jelölő visszaélése, a CI-ben ténylegesen lefut-e (draft PR, push, alap-ág), és hogy a kapu valóban az egész törölt '
        'szabályt védi-e, vagy csak egy részét.\n\n'
        'Kimenet: számozott táblázat `# | súlyosság (blokkoló/fontos/apró) | lelet | bizonyíték (fájl és szó szerinti idézet) | javaslat`, '
        'majd legfeljebb 5 sor összegzés. Ha egy pontban nem találsz hibát, írd ki. Ne találj ki fájlt vagy sort; csak a mellékelt '
        'szövegből idézz.')
    return fej, (prompt + '\n\n# A KÉSZ DIFF (git diff origin/main...ág)\n' + diff
                 + '\n\n# A RÉGI CLAUDE.md (origin/main)\n' + regi_claude
                 + '\n\n# GREP-KIVONAT: CLAUDE.md-szakaszra mutató hivatkozások az ágon\n' + hiv + mell)


def bekuld(proba):
    fej, szoveg = szoveg_epit()
    be = len(szoveg) / 3.0
    ki_max = 100000  # 2. futás: az 1. (40 000) mind gondolkodásra ment, üres kimenet
    print(f'{len(szoveg)} karakter; kb. {be / 1000:.0f} ezer bemeneti token; legfeljebb '
          f'{be / 1e6 * AR[0] + ki_max / 1e6 * AR[1]:.2f} USD (batch, {MODELL}); ág feje {fej[:8]}')
    if proba:
        return
    req = [fb.keres(FELADAT + '_1', szoveg, ki_max)]
    req[0]['body']['reasoning'] = {'effort': 'medium'}
    v = fb.http('POST', '/batches', {'endpoint': '/v1/chat/completions', 'model': MODELL, 'requests': req})
    with open(fb.BATCHEK, 'a', encoding='utf-8') as f:
        f.write('\t'.join([v['id'], FELADAT, time.strftime('%Y-%m-%dT%H:%M:%S'), v.get('status', '')]) + '\n')
    with open(os.path.join(ITT, FELADAT + '_fej.txt'), 'w', encoding='utf-8') as f:
        f.write(fej + '\n')
    print('beküldve:', v['id'], v.get('status'))


def begyujt():
    fej = open(os.path.join(ITT, FELADAT + '_fej.txt'), encoding='utf-8').read().strip()
    for s in open(fb.BATCHEK, encoding='utf-8').read().splitlines():
        bid, feladat = s.split('\t')[:2]
        if feladat != FELADAT:
            continue
        kesz = os.path.join(ITT, f'{feladat}_batch_{bid[-8:]}')
        if os.path.exists(kesz):
            print('már begyűjtve:', kesz)
            continue
        v = fb.http('GET', f'/batches/{bid}')
        allapot = v.get('status')
        if allapot not in ('completed', 'failed', 'expired', 'cancelled'):
            rc = v.get('request_counts') or {}
            print(f'{feladat} {bid}: {allapot} ({rc.get("completed")}/{rc.get("total")})')
            continue
        os.makedirs(kesz, exist_ok=True)
        osszes = 0.0
        for r in v.get('results') or []:
            body = (r.get('response') or {}).get('body') or {}
            u = body.get('usage') or {}
            osszes += float(u.get('cost') or 0)
            tartalom = ((body.get('choices') or [{}])[0].get('message') or {}).get('content') or ''
            with open(os.path.join(kesz, r['custom_id'] + '.txt'), 'w', encoding='utf-8') as f:
                f.write(f'# proveniencia: scope={r["custom_id"]} | forras=OpenRouter batch {bid}, modell={body.get("model")}, '
                        f'provider={body.get("provider")}, kód: {AG}@{fej[:8]} | ts={time.strftime("%Y-%m-%dT%H:%M:%S")} | '
                        f'usage={u}\n')
                f.write(tartalom)
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([time.strftime('%Y-%m-%dT%H-%M-%S'), feladat + '_batch', MODELL, bid, allapot,
                               '', '', f'{osszes:.6f}']) + '\n')
        print(f'{feladat} {bid}: {allapot}; {osszes:.4f} USD; kimenet: {kesz}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['bekuld']:
        bekuld('--proba' in a)
    elif a[:1] == ['begyujt']:
        begyujt()
    else:
        raise SystemExit(__doc__)
