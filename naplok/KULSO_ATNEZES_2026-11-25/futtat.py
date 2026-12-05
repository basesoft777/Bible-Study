"""Külső (nem Anthropic) előkészítő átnézés a generátor gyökérjavításához (11-28 előtt).

Két feladat, OpenRouteren, a GPT-6 Sol modellel (a 11-24-i célhűség-próba szerint az Astrával
azonos eredményű, ötödannyi áron; más gyártó, mint a Claude):
  kod      — kódátnézés a 2. (nincs közös hely) és a 3. (nyers bemenet) gyökérre: helylista
  velemeny — vak második vélemény a TEREMT-001 57 „valószínű” mechanizmus-besorolására

Használat (a repó gyökeréből vagy bárhonnan):
  python futtat.py kod --proba        # csak összeállít és becsül, API-hívás nincs
  python futtat.py velemeny --proba
  python futtat.py kod --eles         # éles hívás (a szerkesztő jóváhagyása és feltöltés után)

Adatvédelem: a kérés provider-beállítása `data_collection: deny` és `zdr: true` (nem tároló,
nem tanító szolgáltató); ha nincs ilyen szolgáltató, a hívás hibával áll meg, nem esik vissza.
A kulcs az OPENROUTER_API_KEY környezeti változóból jön, soha nem íródik ki.
A kimenet javaslat a generátor gazdájának, adatba közvetlenül nem kerül (CLAUDE.md, „nincs közvetlen út”).
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

REPO = r'E:\Claude\Bible-Study\nostalgic-torvalds-bd6c3d'
MAIN = '8ac27ef92cc59e0dd5bfc3ba94639030b7bbbdd8'   # origin/main, 2026-11-25 (a kód rögzített állapota)
ITT = os.path.dirname(os.path.abspath(__file__))
JEGYZET = os.path.dirname(ITT)
MODELL = 'openai/gpt-6-sol'
AR = (2.00, 10.00)          # USD / 1M token (bemenet, kimenet), OpenRouter /models, 2026-11-25
MAX_KI = 16000


def git_show(ut):
    return subprocess.run(['git', '-C', REPO, 'show', f'{MAIN}:{ut}'], capture_output=True,
                          check=True).stdout.decode('utf-8')


def git_ls(konyvtar):
    ki = subprocess.run(['git', '-C', REPO, 'ls-tree', '-r', '--name-only', MAIN, konyvtar],
                        capture_output=True, check=True).stdout.decode('utf-8')
    return [s for s in ki.splitlines() if s]


def mechanizmus_sorok():
    with open(os.path.join(JEGYZET, 'TEREMT001_generatorhibak_mechanizmus.tsv'), encoding='utf-8') as f:
        sorok = [s.rstrip('\n').split('\t') for s in f if s.strip()]
    fej, adat = sorok[0], sorok[1:]
    return fej, adat


def osszeallit_kod():
    prompt = open(os.path.join(ITT, 'prompt_kodatnezes.md'), encoding='utf-8').read()
    reszek = [prompt, '\n\n# MELLÉKLET A — a generátor kódja (eszkozok/lapgen, tesztek nélkül)\n']
    fajlok = [f for f in git_ls('eszkozok/lapgen') if f.endswith('.py') and 'teszt' not in f.lower()]
    for f in fajlok:
        reszek.append(f'\n=== FÁJL: {f} ===\n{git_show(f)}')
    reszek.append('\n\n# MELLÉKLET B — adat/lapgen_sablonok.tsv\n' + git_show('adat/lapgen_sablonok.tsv'))
    fej, adat = mechanizmus_sorok()
    i_mech, i_leir = fej.index('mechanizmus'), fej.index('rovid_leiras')
    pelda = [s[i_leir] for s in adat if s[i_mech] in ('M-KÉTFORRÁS', 'M-RÁRAKÓDÁS', 'M-NYERS', 'M-ADAT-ÁTVITEL')]
    reszek.append('\n\n# MELLÉKLET C — példák a hibák leírásából (2. és 3. gyökér)\n' + '\n'.join('- ' + p for p in pelda))
    return ''.join(reszek), len(fajlok)


def osszeallit_velemeny():
    prompt = open(os.path.join(ITT, 'prompt_masodik_velemeny.md'), encoding='utf-8').read()
    fej, adat = mechanizmus_sorok()
    i_id, i_leir, i_biz = fej.index('tetel_azonosito'), fej.index('rovid_leiras'), fej.index('bizonyossag')
    tetelek = [s for s in adat if s[i_biz] == 'valoszinu']
    # vak: csak az azonosító és a leírás megy ki, az első besorolás nem
    sorok = ['tetel_azonosito\tleiras'] + ['\t'.join([s[i_id], s[i_leir]]) for s in tetelek]
    return prompt + '\n\n# TÉTELEK\n' + '\n'.join(sorok), len(tetelek)


def becsles(szoveg):
    be = len(szoveg) / 3.5
    return be, (be / 1e6) * AR[0] + (MAX_KI / 1e6) * AR[1]


def hivas(szoveg):
    kulcs = os.environ.get('OPENROUTER_API_KEY')
    if not kulcs:
        raise SystemExit('HIBA: nincs OPENROUTER_API_KEY')
    torzs = {'model': MODELL, 'max_tokens': MAX_KI,
             'messages': [{'role': 'user', 'content': szoveg}],
             'provider': {'data_collection': 'deny', 'zdr': True, 'allow_fallbacks': False},
             'usage': {'include': True}}
    kerdes = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',
                                    data=json.dumps(torzs).encode('utf-8'),
                                    headers={'Authorization': 'Bearer ' + kulcs, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(kerdes, timeout=1800) as v:
        return json.loads(v.read().decode('utf-8'))


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ('kod', 'velemeny') or sys.argv[2] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    feladat, mod = sys.argv[1], sys.argv[2]
    if feladat == 'kod':
        szoveg, db = osszeallit_kod()
        leiras = f'{db} kódfájl + sablontábla + példák'
    else:
        szoveg, db = osszeallit_velemeny()
        leiras = f'{db} tétel (vak)'
    be, usd = becsles(szoveg)
    print(f'{feladat}: {leiras}; kb. {be/1000:.0f} ezer bemeneti token; becsült költség legfeljebb {usd:.2f} USD ({MODELL})')
    if mod == '--proba':
        return
    ts = time.strftime('%Y-%m-%dT%H-%M-%S')
    valasz = hivas(szoveg)
    ki = valasz['choices'][0]['message']['content']
    hasznalat = valasz.get('usage', {})
    with open(os.path.join(ITT, f'{feladat}_kimenet_{ts}.md'), 'w', encoding='utf-8') as f:
        f.write(f'<!-- proveniencia: scope={feladat} | forras=OpenRouter {valasz.get("model")} '
                f'(kért: {MODELL}), provider={valasz.get("provider")}, kód: origin/main@{MAIN[:8]} | ts={ts} -->\n')
        f.write(ki)
    with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
        f.write('\t'.join([ts, feladat, MODELL, str(valasz.get('model')), str(valasz.get('provider')),
                           str(hasznalat.get('prompt_tokens')), str(hasznalat.get('completion_tokens')),
                           str(hasznalat.get('cost'))]) + '\n')
    print(f'kész: {feladat}_kimenet_{ts}.md; futott modell: {valasz.get("model")}; költség: {hasznalat.get("cost")} USD')


if __name__ == '__main__':
    main()
