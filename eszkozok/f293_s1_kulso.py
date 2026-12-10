#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F293 — az olvasói S1-gyanúk külső (olcsó modelles) ítélete: kivonat, száraz futás, OpenRouter, Anthropic Batch.

A külső ítélet JELÖLT, nem igazolás: a `hamis` helyeket a repó adatával kell ellenőrizni (CLAUDE.md: proveniencia, nincs közvetlen út).

Lépések (alapból minden SZÁRAZ: hálózat és kulcs nélkül, a kéréseket csak fájlba írja):
  --kivonat                 a S1-sorokhoz kivonat: a lap mondata, a baj által hivatkozott lapsorok, a repó vonatkozó
                            adata (elofordulasok.tsv, Karoli_1908.tsv) -> naplok/F293_s1_kivonatok.tsv (a lap
                            könyvtára kell: --lapok, alap ~/.pardes/f293/fej)
  (alap) száraz futás       a kivonatokból kérések -> naplok/F293_s1_keresek.jsonl; kiírja a kérések számát és a
                            becsült tokent; a kulcsot nem olvassa
  --eles                    éles hívás OpenRouteren (OPENROUTER_API_KEY), --modell kötelező
  --eles --batch            az Anthropic Batch API (PARDES_API, eszkozok/karoli_strong/api_koteg.py), beküldés
  --begyujt                 a beküldött batchek eredménye (--batch-hez)
  --egyesit                 a külső ítélet oszlopai a naplok/F293_olvasoi_talalatok.tsv mellé
Üres/hibás válasz: legfeljebb 2 újrapróba, utána az ítélet `hiba` (nem ítélet; a következő futás újra kéri).
Kapcsolók: --minta N (N egyenletesen szórt sor), --plafon USD (alap 5: a futásnapló összegével együtt),
--ar-be/--ar-ki (USD / 1M token; alap 1,0 / 5,0 = óvatos felső), --ujra.

A kulcs csak környezeti változóból, értéke soha nem íródik ki. Olvasás split('\\t'), írás '\\t'.join() (CLAUDE.md).
"""

import argparse
import json
import os
import re
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTA = os.path.join(ROOT, 'naplok', 'F293_olvasoi_talalatok.tsv')
KIVONAT = os.path.join(ROOT, 'naplok', 'F293_s1_kivonatok.tsv')
KERESEK = os.path.join(ROOT, 'naplok', 'F293_s1_keresek.jsonl')
EREDMENY = os.path.join(ROOT, 'naplok', 'F293_s1_kulso_itelet.tsv')
KOLTSEG = os.path.join(ROOT, 'naplok', 'F293_s1_koltseg.tsv')
BATCHEK = os.path.join(ROOT, 'naplok', 'F293_s1_batchek.tsv')
ELOFORDULASOK = os.path.join(ROOT, 'adat', 'elofordulasok.tsv')
KAROLI = os.path.join(ROOT, 'konkordancia', 'Karoli_1908.tsv')

OR_API = 'https://openrouter.ai/api/v1/chat/completions'
MAX_TOKENS = 400
KIMENET_BECSLES = 150          # a válasz egy JSON-sor: ~150 token
KAR_TOKEN = 1.7                # karakter / token (a kulso_biralo.py mérése)
PLAFON = 5.0
ITELETEK = ('hamis', 'igaz', 'nem eldönthető')

KOLTSEG_FEJ = ['ts', 'ut', 'modell', 'kerelem_db', 'be_token', 'ki_token', 'usd', 'megjegyzes']
EREDMENY_FEJ = ['azon', 'lap', 'sor', 'kulso_itelet', 'kulso_indok', 'modell', 'ut', 'be_token', 'ki_token', 'usd',
                'proveniencia']
KIVONAT_FEJ = ['azon', 'lap', 'sor', 'sulyossag', 'kulcs', 'idezet', 'baj', 'lap_sorok', 'adat_sorok']
BATCH_FEJ = ['ts', 'batch_id', 'modell', 'kerelem_db', 'allapot']

UTASITAS = (
    'Egy magyar bibliai motívumlexikon generált lapjáról egy olvasó jelezte, hogy a lap egy mondata hamis vagy '
    'félrevezető. Az alábbi kivonatból (a lap mondata, a lap más hivatkozott sorai, a repó adata és a Károli-szöveg) '
    'döntsd el, igaza van-e az olvasónak.\n\n'
    'Szabályok:\n'
    '- Csak a kivonatból ítélj. Emlékezetből, a kivonaton kívüli tudásból nem; ami nincs a kivonatban, az nem tény.\n'
    '- `hamis`: a lap mondata a kivonat alapján hamis vagy félrevezető (az olvasó panasza megáll: a szám, a hivatkozás, '
    'a „minden”/„csak” állítás vagy a lap két helyének ellentmondása a kivonatból igazolható).\n'
    '- `igaz`: a mondat a kivonat alapján helytálló, az olvasó tévedett (a kivonatból látszik, miért).\n'
    '- `nem eldönthető`: a kivonatból nem dönthető el.\n'
    '- Az indok egy mondat, és a kivonat egy konkrét adatára hivatkozik (sor- vagy igehely-szám).\n\n'
    'Válaszod egyetlen JSON-objektum, semmi más: {"itelet": "hamis|igaz|nem eldönthető", "indok": "egy mondat"}'
)


# --------------------------------------------------------------------- TSV
def tsv_olvas(ut, fej_sor=0):
    """[(dict)] a TSV-ből; a `fej_sor`-adik sor a fejléc (a komment-sorok előtte)."""
    with open(ut, encoding='utf-8') as f:
        sorok = f.read().split('\n')
    fej = sorok[fej_sor].split('\t')
    return fej, [dict(zip(fej, s.split('\t'))) for s in sorok[fej_sor + 1:] if s.strip()]


def tsv_hozzaad(ut, fej, sor):
    uj = not os.path.exists(ut)
    with open(ut, 'a', encoding='utf-8') as f:
        if uj:
            f.write('\t'.join(fej) + '\n')
        f.write('\t'.join(egysor(sor.get(k, '')) for k in fej) + '\n')


def egysor(s):
    return re.sub(r'\s+', ' ', str(s)).strip()


# --------------------------------------------------------------------- kivonat
KONYV = r'(?:[1-3]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]+'
IGEHELY = re.compile(r'(%s)\s+(\d{1,3}):(\d{1,3})' % KONYV)
SOR_LISTA = re.compile(r'(\d{1,4}(?:\s*(?:,|–|-|és)\s*\d{1,4})*)\.?\s*sor')
HTML = re.compile(r'<[^>]*>')


def igehelyek(szoveg):
    """A szövegben álló igehelyek ('1Móz 4:26'), sorrendben, ismétlés nélkül."""
    ki = []
    for k, c, v in IGEHELY.findall(szoveg):
        h = '%s %s:%s' % (k.replace(' ', ''), c, v)
        if h not in ki:
            ki.append(h)
    return ki


def sorszamok(baj):
    """A `baj` által hivatkozott lapsorok (az „N. sor”, „N, M és K. sor” alakokból), legfeljebb 6."""
    ki = []
    for m in SOR_LISTA.findall(baj):
        for n in re.findall(r'\d+', m):
            if int(n) not in ki:
                ki.append(int(n))
    return ki[:6]


def tisztit(sor, hossz):
    s = HTML.sub('', sor)
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= hossz else s[:hossz] + '…'


def kivonat_keszit(lapok_dir, args):
    fej, sorok = tsv_olvas(LISTA, 1)
    s1 = [r for r in sorok if r.get('tipus') == 'olvaso' and r.get('sulyossag') == 'S1' and r.get('alap') == 'lap'
          and r.get('osszevetes', '').startswith('uj')]
    lap = {}
    for az in sorted({r['lap'] for r in s1}):
        with open(os.path.join(os.path.expanduser(lapok_dir), 'lexikon', '%s_TUDOMANYOS.md' % az), encoding='utf-8') as f:
            lap[az] = f.read().split('\n')
    _, eloford = tsv_olvas(ELOFORDULASOK, 1)
    elo = {}
    for r in eloford:
        elo[(r['id'], r['igehely'])] = r
        m = re.match(r'^(%s)\s+(\d+):(\d+)-(\d+)$' % KONYV, r['igehely'])   # 'Zsid 6:7-8' -> mindkét vers
        if m:
            for v in range(int(m.group(3)), int(m.group(4)) + 1):
                elo.setdefault((r['id'], '%s %s:%d' % (m.group(1).replace(' ', ''), m.group(2), v)), r)
    with open(KAROLI, encoding='utf-8') as f:
        karoli = dict(s.split('\t', 1) for s in f.read().split('\n')[1:] if '\t' in s)
    ki = []
    for r in s1:
        az, n = r['lap'], int(r['sor'])
        foszoveg = lap[az][n - 1]
        lapsorok = ['[%d] %s' % (n, tisztit(foszoveg, 800))]
        for m in sorszamok(r['baj']):
            if 0 < m <= len(lap[az]) and m != n:
                lapsorok.append('[%d] %s' % (m, tisztit(lap[az][m - 1], 500)))
        refek = igehelyek(r['baj'] + ' ' + r['idezet'])
        for h in igehelyek(HTML.sub('', foszoveg)):
            if h not in refek:
                refek.append(h)
        adat = []
        for h in refek[:8]:
            e = elo.get((az, h))
            if e:
                adat.append('adat %s: %s | kapcsolodas=%s | funkcio=%s | strong=%s | jelentes_szam=%s | azonositas=%s' % (
                    h, az, e['kapcsolodas'], e['funkcio'], e['strong'], e['jelentes_szam'], e['azonositas_modja']))
            elif h in karoli:
                adat.append('adat %s: nincs a %s motívum helyei közt' % (h, az))
            if h in karoli:
                adat.append('Károli %s: %s' % (h, tisztit(karoli[h], 300)))
        ki.append({'azon': '%s:%s' % (az, n), 'lap': az, 'sor': str(n), 'sulyossag': r['sulyossag'],
                   'kulcs': r['kulcs'], 'idezet': r['idezet'], 'baj': r['baj'],
                   'lap_sorok': ' ¶ '.join(lapsorok), 'adat_sorok': ' ¶ '.join(adat) or '(nincs vonatkozó adatsor)'})
    with open(KIVONAT, 'w', encoding='utf-8') as f:
        f.write('\t'.join(KIVONAT_FEJ) + '\n')
        for k in ki:
            f.write('\t'.join(egysor(k[c]) for c in KIVONAT_FEJ) + '\n')
    print('kivonat: %d S1 sor -> %s' % (len(ki), os.path.relpath(KIVONAT, ROOT)))


# --------------------------------------------------------------------- kérések
def prompt(k):
    return ('%s\n\n--- KIVONAT (%s, a lap %s. sora) ---\n'
            'Az olvasó panasza (%s): %s\n'
            'A jelzett mondat: „%s”\n\n'
            'A lap sorai (a [szám] a lap sorszáma):\n%s\n\n'
            'A repó adata és a Károli-szöveg:\n%s\n') % (
        UTASITAS, k['lap'], k['sor'], k['sulyossag'], k['baj'], k['idezet'],
        k['lap_sorok'].replace(' ¶ ', '\n'), k['adat_sorok'].replace(' ¶ ', '\n'))


def kivalaszt(sorok, minta):
    """`minta` db egyenletesen szórt sor (determinisztikus); 0 = mind."""
    if not minta or minta >= len(sorok):
        return sorok
    return [sorok[int(i * len(sorok) / minta)] for i in range(minta)]


def kerelmek(args):
    _, sorok = tsv_olvas(KIVONAT)
    sorok = kivalaszt(sorok, args.minta)
    return [(k['azon'], prompt(k), k) for k in sorok]


def becsles(kerel, args):
    be = sum(len(p) for _, p, _ in kerel) / KAR_TOKEN
    ki = len(kerel) * KIMENET_BECSLES
    felso = (be * args.ar_be + len(kerel) * MAX_TOKENS * args.ar_ki) / 1e6
    return be, ki, felso


# --------------------------------------------------------------------- költség
def koltseg_osszeg():
    if not os.path.exists(KOLTSEG):
        return 0.0
    _, sorok = tsv_olvas(KOLTSEG)
    return sum(float(s['usd'] or 0) for s in sorok)


def koltseg_ir(ut, modell, db, be, ki, usd, megj=''):
    tsv_hozzaad(KOLTSEG, KOLTSEG_FEJ, {'ts': ido(), 'ut': ut, 'modell': modell, 'kerelem_db': db, 'be_token': be,
                                       'ki_token': ki, 'usd': '%.6f' % usd, 'megjegyzes': megj})


def ido():
    return time.strftime('%Y-%m-%dT%H:%M:%S+00:00', time.gmtime())


# --------------------------------------------------------------------- ítélet
def itelet_bont(szoveg):
    """(itelet, indok) a modell válaszából; üres vagy hibás alak -> ('hiba', 'hibás válasz: ...') (nem ítélet)."""
    t = (szoveg or '').strip()
    if t.startswith('```'):
        t = t.split('\n', 1)[1] if '\n' in t else ''
        t = t.rstrip()[:-3] if t.rstrip().endswith('```') else t
    try:
        d = json.loads(t)
        it = str(d.get('itelet', '')).strip().lower().replace('_', ' ').replace('nem eldontheto', 'nem eldönthető')
        if it in ITELETEK:
            return it, egysor(d.get('indok', ''))
    except (ValueError, AttributeError):
        pass
    return 'hiba', 'hibás válasz: ' + egysor(t)[:200]


def prov(ut, modell, ts):
    return 'scope=F293 S1 olvasói gyanú, kivonat naplok/F293_s1_kivonatok.tsv | forras=%s:%s | ts=%s' % (ut, modell, ts)


def eredmeny_ir(k, it, indok, modell, ut, be, ki, usd):
    tsv_hozzaad(EREDMENY, EREDMENY_FEJ, {
        'azon': k['azon'], 'lap': k['lap'], 'sor': k['sor'], 'kulso_itelet': it, 'kulso_indok': indok, 'modell': modell,
        'ut': ut, 'be_token': be, 'ki_token': ki, 'usd': '%.6f' % usd, 'proveniencia': prov(ut, modell, ido())})


def kesz_azonok(modell):
    if not os.path.exists(EREDMENY):
        return set()
    _, sorok = tsv_olvas(EREDMENY)
    return {s['azon'] for s in sorok if s['modell'] == modell and s['kulso_itelet'] != 'hiba'}


# --------------------------------------------------------------------- éles hívások
def openrouter(args, kerel):
    import requests
    kulcs = os.environ.get('OPENROUTER_API_KEY')
    if not kulcs:
        raise SystemExit('HIBA: nincs OPENROUTER_API_KEY (az értéket nem írom ki)')
    kesz = set() if args.ujra else kesz_azonok(args.modell)
    h = {'Authorization': 'Bearer ' + kulcs, 'Content-Type': 'application/json'}
    ossz = koltseg_osszeg()
    n = 0
    hibak = 0
    for azon, p, k in kerel:
        if azon in kesz:
            continue
        felso = (len(p) / KAR_TOKEN * args.ar_be + MAX_TOKENS * args.ar_ki) / 1e6
        if ossz + felso > args.plafon:
            print('MEGÁLLÁS: a plafon (%.2f USD) előtt: eddig %.4f + a következő felső %.4f USD' % (args.plafon, ossz, felso),
                  file=sys.stderr)
            return 3
        torzs = {'model': args.modell, 'messages': [{'role': 'user', 'content': p}], 'max_tokens': MAX_TOKENS,
                 'temperature': 0, 'usage': {'include': True},
                 'reasoning': {'enabled': False}}   # a gondolkodás elnyelte a max_tokens-t -> üres tartalom (F293)
        for forma_kiserlet in range(3):             # üres/hibás válasz: legfeljebb 2 újrapróba
            v = hivas_openrouter(torzs, h)
            if isinstance(v, int):
                return v
            d = v.json()
            u = d.get('usage') or {}
            be, ki = u.get('prompt_tokens', 0), u.get('completion_tokens', 0)
            usd = float(u.get('cost', (be * args.ar_be + ki * args.ar_ki) / 1e6))
            szoveg = ((d.get('choices') or [{}])[0].get('message') or {}).get('content', '')
            it, indok = itelet_bont(szoveg)
            modell_valasz = d.get('model') or args.modell
            if it != 'hiba' or forma_kiserlet == 2:
                break
            koltseg_ir('openrouter', modell_valasz, 1, be, ki, usd, azon + ' ÚJRAPRÓBA (üres/hibás válasz)')
            ossz += usd
        if it == 'hiba':
            hibak += 1
        eredmeny_ir(k, it, indok, modell_valasz, 'openrouter', be, ki, usd)
        koltseg_ir('openrouter', modell_valasz, 1, be, ki, usd, azon)
        ossz += usd
        n += 1
    print('kész: %d hívás, ebből hiba (újrapróbák után is) %d, összes költség a naplóban %.4f USD' % (n, hibak, ossz))
    return 0


def hivas_openrouter(torzs, h):
    """Egy OpenRouter-hívás újrapróbákkal; Response, vagy int kilépési kód."""
    import requests
    if True:
        for kiserlet in range(3):
            try:
                v = requests.post(OR_API, headers=h, data=json.dumps(torzs, ensure_ascii=False).encode('utf-8'), timeout=300)
            except requests.RequestException as e:
                if kiserlet == 2:
                    raise SystemExit('HÁLÓZATI HIBA: %s' % type(e).__name__)
                time.sleep(5)
                continue
            if v.status_code in (429, 500, 502, 503) and kiserlet < 2:
                time.sleep(10)
                continue
            break
        if v.status_code == 402:
            print('KREDITHIBA 402: elfogyott az OpenRouter-kredit', file=sys.stderr)
            return 5
        if v.status_code >= 400:
            print('API-HIBA %d: %s' % (v.status_code, v.text[:400]), file=sys.stderr)
            return 4
        return v


def batch_import():
    sys.path.insert(0, os.path.join(ROOT, 'eszkozok', 'karoli_strong'))
    import api_koteg  # noqa: E402
    return api_koteg


def batch_bekuld(args, kerel):
    ak = batch_import()
    ossz = koltseg_osszeg()
    be, _, felso = becsles(kerel, args)
    if ossz + felso > args.plafon:
        print('MEGÁLLÁS: a felső becslés (%.4f + %.4f USD) a plafon (%.2f) fölött van' % (ossz, felso, args.plafon),
              file=sys.stderr)
        return 3
    kesz = set() if args.ujra else kesz_azonok(args.modell)
    req = [{'custom_id': 's1_%03d' % i, 'params': {'model': args.modell, 'max_tokens': MAX_TOKENS, 'temperature': 0,
                                                    'messages': [{'role': 'user', 'content': p}]}}
           for i, (azon, p, _) in enumerate(kerel) if azon not in kesz]
    if not req:
        print('nincs beküldendő kérés')
        return 0
    b = ak.http('POST', '/v1/messages/batches', {'requests': req})
    tsv_hozzaad(BATCHEK, BATCH_FEJ, {'ts': ido(), 'batch_id': b['id'], 'modell': args.modell, 'kerelem_db': len(req),
                                     'allapot': 'beküldve'})
    # a custom_id -> azon leképezés a kérések sorrendjéből áll vissza (--minta ugyanaz legyen a begyűjtésnél)
    print('batch beküldve: %s (%d kérés; a felső becslés %.4f USD)' % (b['id'], len(req), felso))
    return 0


def batch_begyujt(args, kerel):
    ak = batch_import()
    if not os.path.exists(BATCHEK):
        print('nincs beküldött batch')
        return 0
    azonok = {'s1_%03d' % i: k for i, (azon, _, k) in enumerate(kerel)}
    _, sorok = tsv_olvas(BATCHEK)
    for b in sorok:
        if args.modell and b['modell'] != args.modell:
            continue
        r = ak.http('GET', '/v1/messages/batches/%s' % b['batch_id'])
        print('%s: %s %s' % (b['batch_id'], r.get('processing_status'), json.dumps(r.get('request_counts'))))
        if r.get('processing_status') != 'ended':
            continue
        szoveg = ak.http('GET', r['results_url'], nyers=True)
        kesz = kesz_azonok(b['modell'])
        for s in (json.loads(x) for x in szoveg.splitlines() if x.strip()):
            k = azonok.get(s['custom_id'])
            if k is None or k['azon'] in kesz or s['result']['type'] != 'succeeded':
                continue
            m = s['result']['message']
            u = m.get('usage') or {}
            be, ki = u.get('input_tokens', 0), u.get('output_tokens', 0)
            usd = (be * args.ar_be + ki * args.ar_ki) / 1e6
            it, indok = itelet_bont(ak.uzenet_szoveg(m))
            eredmeny_ir(k, it, indok, b['modell'], 'anthropic-batch', be, ki, usd)
            koltseg_ir('anthropic-batch', b['modell'], 1, be, ki, usd, k['azon'])
    return 0


# --------------------------------------------------------------------- egyesítés
def egyesit(args):
    """Két oszlop (kulso_itelet, kulso_indok) és a forrás oszlopa (kulso_forras) a naplok/F293_olvasoi_talalatok.tsv mellé."""
    _, ered = tsv_olvas(EREDMENY)
    ered = {s['azon']: s for s in ered if not args.modell or s['modell'] == args.modell}
    with open(LISTA, encoding='utf-8') as f:
        sorok = f.read().split('\n')
    fej = sorok[1].split('\t')
    for uj in ('kulso_itelet', 'kulso_indok', 'kulso_forras'):
        if uj not in fej:
            fej.append(uj)
    ki = [sorok[0], '\t'.join(fej)]
    db = 0
    for s in sorok[2:]:
        if not s.strip():
            continue
        c = s.split('\t')
        c += [''] * (len(fej) - len(c))
        d = dict(zip(fej, c))
        e = ered.get('%s:%s' % (d['lap'], d['sor'])) if d.get('tipus') == 'olvaso' and d.get('sulyossag') == 'S1' \
            and d.get('osszevetes', '').startswith('uj') and d.get('alap') == 'lap' else None
        if e:
            d['kulso_itelet'], d['kulso_indok'] = e['kulso_itelet'], e['kulso_indok']
            d['kulso_forras'] = e['proveniencia'].split(' | ')[1].replace('forras=', '') + ' | ' + e['proveniencia'].split(' | ')[2]
            db += 1
        ki.append('\t'.join(d[k] for k in fej))
    with open(LISTA, 'w', encoding='utf-8') as f:
        f.write('\n'.join(ki) + '\n')
    print('egyesítve: %d sor' % db)


# --------------------------------------------------------------------- önteszt
def onteszt():
    assert igehelyek('az 1Móz 4:26-ot és a Zsid 6:7-8, ill. 2 Kor 11:25') == ['1Móz 4:26', 'Zsid 6:7', '2Kor 11:25'], igehelyek('x')
    assert sorszamok('a 3086, 3108 és 3118. sor, ill. a 692. sor') == [3086, 3108, 3118, 692]
    assert itelet_bont('```json\n{"itelet": "Hamis", "indok": "a 12. sor"}\n```') == ('hamis', 'a 12. sor')
    assert itelet_bont('{"itelet": "nem_eldontheto", "indok": "x"}')[0] == 'nem eldönthető'
    assert itelet_bont('nem JSON')[0] == 'hiba' and itelet_bont('')[0] == 'hiba'
    assert kivalaszt(list(range(44)), 5) == [0, 8, 17, 26, 35]
    print('önteszt rendben')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--kivonat', action='store_true')
    ap.add_argument('--lapok', default='~/.pardes/f293/fej')
    ap.add_argument('--eles', action='store_true', help='éles hívás (alapból száraz futás)')
    ap.add_argument('--batch', action='store_true', help='az Anthropic Batch út (api_koteg.py)')
    ap.add_argument('--begyujt', action='store_true')
    ap.add_argument('--egyesit', action='store_true')
    ap.add_argument('--modell', default='')
    ap.add_argument('--minta', type=int, default=0)
    ap.add_argument('--plafon', type=float, default=PLAFON)
    ap.add_argument('--ar-be', type=float, default=1.0, help='USD / 1M bemeneti token (óvatos felső alap)')
    ap.add_argument('--ar-ki', type=float, default=5.0, help='USD / 1M kimeneti token (óvatos felső alap)')
    ap.add_argument('--ujra', action='store_true')
    ap.add_argument('--onteszt', action='store_true')
    args = ap.parse_args(argv)
    if args.onteszt:
        return onteszt()
    if args.kivonat:
        return kivonat_keszit(args.lapok, args)
    if args.egyesit:
        return egyesit(args)
    kerel = kerelmek(args)
    if args.begyujt:
        return batch_begyujt(args, kerel)
    if not args.eles:
        with open(KERESEK, 'w', encoding='utf-8') as f:
            for azon, p, _ in kerel:
                f.write(json.dumps({'azon': azon, 'prompt': p}, ensure_ascii=False) + '\n')
        be, ki, felso = becsles(kerel, args)
        print('SZÁRAZ FUTÁS: %d kérés -> %s; bemenet kb. %d token, kimenet kb. %d token; felső költség %.4f USD '
              '(%.1f/%.1f USD/1M); a futásnapló eddig %.4f USD, plafon %.2f USD' % (
                  len(kerel), os.path.relpath(KERESEK, ROOT), be, ki, felso, args.ar_be, args.ar_ki, koltseg_osszeg(), args.plafon))
        return 0
    if not args.modell:
        raise SystemExit('HIBA: --modell kötelező az éles futáshoz')
    return batch_bekuld(args, kerel) if args.batch else openrouter(args, kerel)


if __name__ == '__main__':
    sys.exit(main())
