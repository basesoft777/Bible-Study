"""Külső előkészítés OpenRouter Batch API-n (GPT-6 Sol), a szerkesztő 2026-11-25-i szavára:
„1/2 is menjen , de minden batch módon”.

  sablon      — a sablontábla (adat/lapgen_sablonok.tsv) átírásának tervezete, 4 kötegben
  karcsusitas — külső szem a CLAUDE.md karcsúsítására

  python futtat_batch.py bekuld sablon|karcsusitas [--proba]
  python futtat_batch.py begyujt          # a nyitott batchek állapota; lezártnál kimenet + napló

Adatvédelem: provider `data_collection: deny`, `zdr: true`, visszaesés nélkül. Az IRANY.md-ből a
„Rád vár” szakasz (személynevek, pénzügyek) NEM megy ki; a memóriafájlok sem. A kulcs nem íródik ki.
A kimenet tervezet: a repóba csak a szerkesztő jóváhagyása után, a generátor gazdáján át kerül.
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

REPO = r'E:\Claude\Bible-Study\nostalgic-torvalds-bd6c3d'
MAIN = '8ac27ef92cc59e0dd5bfc3ba94639030b7bbbdd8'
ITT = os.path.dirname(os.path.abspath(__file__))
JEGYZET = os.path.dirname(ITT)
MODELL = 'openai/gpt-6-sol'
AR = (1.00, 5.00)   # batch-ár USD / 1M token, OpenRouter /models, 2026-11-25
API = 'https://openrouter.ai/api/v1'
BATCHEK = os.path.join(ITT, 'batchek.tsv')
PROVIDER = {'data_collection': 'deny', 'zdr': True, 'allow_fallbacks': False}


def git_show(ut):
    return subprocess.run(['git', '-C', REPO, 'show', f'{MAIN}:{ut}'], capture_output=True,
                          check=True).stdout.decode('utf-8')


def olvas(nev):
    return open(os.path.join(ITT, nev), encoding='utf-8').read()


def keres(cid, szoveg, max_ki):
    return {'custom_id': cid,
            'body': {'messages': [{'role': 'user', 'content': szoveg}], 'max_tokens': max_ki,
                     'provider': PROVIDER, 'usage': {'include': True}}}


def sablon_keresek():
    prompt = olvas('prompt_sablontabla.md')
    tabla = [s for s in git_show('adat/lapgen_sablonok.tsv').splitlines() if s.strip()]
    megj = [s for s in tabla if s.startswith('#')]
    fej = [s for s in tabla if not s.startswith('#')][0]
    sorok = [s for s in tabla if not s.startswith('#')][1:]
    nevtabla = git_show('adat/olvasoi_nevtabla.tsv')
    peldak = []
    with open(os.path.join(JEGYZET, 'TEREMT001_generatorhibak_mechanizmus.tsv'), encoding='utf-8') as f:
        f_fej = f.readline().rstrip('\n').split('\t')
        for s in f:
            m = s.rstrip('\n').split('\t')
            if len(m) == len(f_fej) and m[f_fej.index('mechanizmus')] in ('M-BELSŐSZÓ', 'M-SABLON-ILLESZTÉS', 'M-KÉSZÍTŐI-MONDAT'):
                peldak.append('- ' + m[f_fej.index('rovid_leiras')])
    n = 4
    meret = (len(sorok) + n - 1) // n
    ki = []
    for i in range(n):
        resz = sorok[i * meret:(i + 1) * meret]
        szoveg = (prompt + '\n\n# Példák a próbalap hibáiból\n' + '\n'.join(peldak)
                  + '\n\n# Olvasói névtábla (a megjelenítendő nevek forrása)\n' + nevtabla
                  + f'\n\n# A SABLONTÁBLA {i + 1}/{n}. része ({len(resz)} sor)\n' + '\n'.join(megj + [fej] + resz))
        ki.append(keres(f'sablon_{i + 1}', szoveg, 40000))
    return ki


def karcsusitas_keresek():
    irany = git_show('IRANY.md')
    if '## Rád vár' in irany:
        eleje, _, utana = irany.partition('## Rád vár')
        maradek = utana.split('\n*Frissítés', 1)
        irany = eleje + '## Rád vár\n(kihagyva: személynevek, pénzügyek)\n' + ('*Frissítés' + maradek[1] if len(maradek) > 1 else '')
    szoveg = (olvas('prompt_karcsusitas.md') + '\n\n# CLAUDE.md\n' + git_show('CLAUDE.md')
              + '\n\n# IRANY.md\n' + irany + '\n\n# F243_RENDSZER_KARCSU_BRIEF.md\n' + git_show('F243_RENDSZER_KARCSU_BRIEF.md'))
    return [keres('karcsusitas_1', szoveg, 20000)]


def http(modszer, ut, adat=None):
    kulcs = os.environ.get('OPENROUTER_API_KEY')
    if not kulcs:
        raise SystemExit('HIBA: nincs OPENROUTER_API_KEY')
    k = urllib.request.Request(API + ut, method=modszer,
                               data=json.dumps(adat).encode('utf-8') if adat is not None else None,
                               headers={'Authorization': 'Bearer ' + kulcs, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(k, timeout=600) as v:
            return json.loads(v.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        raise SystemExit(f'HTTP {e.code}: {e.read().decode("utf-8", "replace")[:400]}')


def bekuld(feladat, proba):
    req = sablon_keresek() if feladat == 'sablon' else karcsusitas_keresek()
    be = sum(len(r['body']['messages'][0]['content']) for r in req) / 3.0
    ki_max = sum(r['body']['max_tokens'] for r in req)
    print(f'{feladat}: {len(req)} kérés; kb. {be / 1000:.0f} ezer bemeneti token; '
          f'becslés legfeljebb {be / 1e6 * AR[0] + ki_max / 1e6 * AR[1]:.2f} USD (batch, {MODELL})')
    if proba:
        return
    v = http('POST', '/batches', {'endpoint': '/v1/chat/completions', 'model': MODELL, 'requests': req})
    with open(BATCHEK, 'a', encoding='utf-8') as f:
        f.write('\t'.join([v['id'], feladat, time.strftime('%Y-%m-%dT%H:%M:%S'), v.get('status', '')]) + '\n')
    print(f'beküldve: {v["id"]} ({v.get("status")})')


def begyujt():
    if not os.path.exists(BATCHEK):
        print('nincs beküldött batch')
        return
    for s in open(BATCHEK, encoding='utf-8').read().splitlines():
        bid, feladat = s.split('\t')[:2]
        kesz = os.path.join(ITT, f'{feladat}_batch_{bid[-8:]}')
        if os.path.exists(kesz):
            continue
        v = http('GET', f'/batches/{bid}')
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
                        f'provider={body.get("provider")}, kód: origin/main@{MAIN[:8]} | ts={time.strftime("%Y-%m-%dT%H:%M:%S")}\n')
                f.write(tartalom)
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([time.strftime('%Y-%m-%dT%H-%M-%S'), feladat + '_batch', MODELL, bid, allapot,
                               '', '', f'{osszes:.6f}']) + '\n')
        print(f'{feladat} {bid}: {allapot}; {osszes:.4f} USD; kimenet: {kesz}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['bekuld'] and len(a) >= 2 and a[1] in ('sablon', 'karcsusitas'):
        bekuld(a[1], '--proba' in a)
    elif a[:1] == ['begyujt']:
        begyujt()
    else:
        raise SystemExit(__doc__)
