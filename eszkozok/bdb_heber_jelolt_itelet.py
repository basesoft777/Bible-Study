"""BDB héber szórend: a lapon megjelenő `jelolt_marad` tételek külső modellítélete és gépi igazolása (DT445 B, 2. lépés (b), (c)).

Bemenet: naplok/BDB_HEBER_JELOLT_LAPON_2026-12-10.tsv (a mérés kimenete). Minden tételhez a modell megkapja a forrás alakját, a
javasolt (R_hib) alakot és a TAHOT-kivonat azon verseit (legfeljebb 4), amelyekben a futam minden szava előfordul. Kimenete:
melyik alak egyezik a héber Bibliával (`forras` / `javasolt` / `egyik_sem` / `nem_eldontheto`) és melyik vers.

A modell ítélete JELÖLT, nem igazolás. Gépi igazolás (`igazolt`): a modell által megnevezett versben (és csak ott) a javasolt alak
mássalhangzó-váza egybefüggően, sorrendben áll (`heber_sorrend.Biblia.van_versben`), a forrás alakjáé nem, és a futam szavait
tartalmazó versek közül ez az egyetlen, amelyben a javasolt alak áll. Egyébként a tétel `jelolt_marad` marad.

Külső hívás: OpenRouter, `google/gemini-3-flash-preview`, a gondolkodás kikapcsolva (a szerkesztő a gemini-2.5-flash-t kérte, de az 2026-12-10-én 404: technikai csere). A kulcs az
OPENROUTER_API_KEY környezeti változóból jön, nem íródik ki. A költség a `naplok/BDB_MARADEK_koltseg.tsv`-ben gyűlik, a plafon
(alap 3 USD ehhez a futáshoz; az OpenRouter-keret összesen 10 USD) a napló összegével együtt számít.

Használat: python eszkozok/bdb_heber_jelolt_itelet.py [--plafon 3] [--ujra]
Kimenet: naplok/BDB_HEBER_JELOLT_itelet.tsv
"""
import sys
import os
import re
import json
import time
import datetime
import unicodedata
import collections
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'eszkozok', 'bdb_jelolt'))
import heber_sorrend as HS  # noqa: E402

BEMENET = os.path.join(ROOT, 'naplok', 'BDB_HEBER_JELOLT_LAPON_2026-12-10.tsv')
KIMENET = os.path.join(ROOT, 'naplok', 'BDB_HEBER_JELOLT_itelet.tsv')
KOLTSEG = os.path.join(ROOT, 'naplok', 'BDB_MARADEK_koltseg.tsv')
TAHOT = os.path.join(ROOT, 'konkordancia', 'TAHOT_kivonat.tsv')
OR_API = 'https://openrouter.ai/api/v1/chat/completions'
MODELL = 'google/gemini-3-flash-preview'   # a gemini-2.5-flash 2026-12-10-én 404 (már nem szolgálja provider); a legközelebbi Flash
OR_PLAFON_OSSZ = 10.0
G = HS.G


def versek_betoltese():
    """Igehely → (a TAHOT ragozott alakjai szóközzel, a mássalhangzó-váz folyama)."""
    szavak = collections.OrderedDict()
    with open(TAHOT, encoding='utf-8') as f:
        next(f)
        for ln in f:
            m = ln.rstrip('\n').split('\t')
            if len(m) > 2:
                szavak.setdefault(m[0], []).append(m[2])
    return {k: (' '.join(v), ''.join(HS.vaz(x) for x in v)) for k, v in szavak.items()}


def tokenek(alak):
    return [HS.vaz(t) for t in HS.ws(alak).replace(HS.MAKKEF, ' ').split(' ') if G not in t and HS.vaz(t)]


def jelolt_versek(versek, forras, javasolt, korlat=4):
    toks = set(tokenek(forras)) | set(tokenek(javasolt))
    toks = [t for t in toks if t]
    if len(toks) < 2:
        return []
    ki = [k for k, (_sz, vaz) in versek.items() if all(t in vaz for t in toks)]
    return ki


def koltseg_osszeg(api='openrouter'):
    if not os.path.exists(KOLTSEG):
        return 0.0
    s = 0.0
    for ln in open(KOLTSEG, encoding='utf-8'):
        m = ln.rstrip('\n').split('\t')
        if len(m) > 5 and m[1] == api:
            try:
                s += float(m[5])
            except ValueError:
                pass
    return s


def koltseg_ir(modell, be, ki, usd, megj):
    uj = not os.path.exists(KOLTSEG)
    with open(KOLTSEG, 'a', encoding='utf-8', newline='') as f:
        if uj:
            f.write('ts\tapi\tmodell\tbe_token\tki_token\tusd\tmegj\n')
        f.write('\t'.join([datetime.datetime.now().isoformat(timespec='seconds'), 'openrouter', modell, str(be), str(ki),
                           '%.6f' % usd, megj]) + '\n')


PROMPT = """Héber szövegkritikai ellenőrzés. A Brown–Driver–Briggs szótár digitalizálásában a héber kifejezések szavai gyakran fordított sorrendben állnak. Alább egy kifejezés kétféle szórenddel, és a héber Biblia (TAHOT) verse(i), amelyekben a kifejezés szavai mind előfordulnak.

FORRÁS alak (a szótár szövegében): {forras}
JAVASOLT alak (megfordított szórend): {javasolt}

Versek:
{versek}

Feladat: melyik szórend áll a felsorolt versek valamelyikében közvetlenül egymás mellett (a maqqéf és a hangjelölés eltérését figyelmen kívül hagyva)? Csak a szövegre támaszkodj, ne találj ki verset. Válaszolj kizárólag egy JSON-objektummal: {{"itelet": "forras" | "javasolt" | "egyik_sem" | "nem_eldontheto", "vers": "<a vers azonosítója a fenti listából, vagy üres>", "indok": "<egy rövid mondat magyarul>"}}"""


def hivas(torzs, kulcs):
    import requests
    fej = {'Authorization': 'Bearer ' + kulcs, 'Content-Type': 'application/json'}
    for kiserlet in range(4):
        try:
            v = requests.post(OR_API, headers=fej, data=json.dumps(torzs, ensure_ascii=False).encode('utf-8'), timeout=120)
        except requests.RequestException:
            time.sleep(3 * (kiserlet + 1))
            continue
        if v.status_code == 200:
            return v.json()
        if v.status_code in (402, 401, 403):
            raise SystemExit('az API %d-t adott (kredit/kulcs): megállok' % v.status_code)
        time.sleep(3 * (kiserlet + 1))
    return None


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--plafon', type=float, default=3.0)
    ap.add_argument('--ujra', action='store_true')
    a = ap.parse_args()
    kulcs = os.environ.get('OPENROUTER_API_KEY')
    if not kulcs:
        raise SystemExit('hiányzik az OPENROUTER_API_KEY')
    versek = versek_betoltese()
    bib = HS.Biblia(TAHOT)
    sorok = [ln.rstrip('\n').split('\t') for ln in open(BEMENET, encoding='utf-8')][1:]
    kesz = {}
    if os.path.exists(KIMENET) and not a.ujra:
        for ln in open(KIMENET, encoding='utf-8').read().split('\n')[1:]:
            m = ln.split('\t')
            if len(m) > 3:
                kesz[(m[0], m[1], m[3], m[4], m[5])] = ln
    fej = ['strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javasolt_alak', 'jelolt_versek', 'modell_itelet',
           'modell_vers', 'modell_indok', 'gepi_igazolas', 'allapot', 'proveniencia']
    ki = {}
    ts = datetime.date.today().isoformat()
    for m in sorok:
        strong, sorszam, bdb_id, szo_s, el, fa, ja = m[:7]
        kulcsa = (strong, sorszam, szo_s, el, fa)
        if kulcsa in kesz:
            ki[kulcsa] = kesz[kulcsa]
            continue
        cand = jelolt_versek(versek, fa, ja)
        prov = 'scope=%s | forras=eszkozok/bdb_heber_jelolt_itelet.py:%s | ts=%s' % (strong, MODELL, ts)
        if not cand:
            ki[kulcsa] = '\t'.join([strong, sorszam, bdb_id, szo_s, el, fa, ja, '', 'nincs_jelolt_vers', '', '', 'nem', 'jelolt_marad', prov])
            continue
        mutat = cand[:4]
        szoveg = '\n'.join('- %s: %s' % (k, versek[k][0]) for k in mutat)
        torzs = {'model': MODELL, 'messages': [{'role': 'user', 'content': PROMPT.format(forras=fa, javasolt=ja, versek=szoveg)}],
                 'temperature': 0, 'max_tokens': 400, 'usage': {'include': True}, 'reasoning': {'enabled': False},
                 'response_format': {'type': 'json_object'}}
        if koltseg_osszeg() + 0.01 > min(a.plafon, OR_PLAFON_OSSZ):
            print('MEGÁLLÁS: a plafon előtt', file=sys.stderr)
            break
        d = hivas(torzs, kulcs)
        if not d:
            ki[kulcsa] = '\t'.join([strong, sorszam, bdb_id, szo_s, el, fa, ja, ';'.join(mutat), 'hiba', '', 'nincs válasz', 'nem', 'jelolt_marad', prov])
            continue
        u = d.get('usage') or {}
        koltseg_ir(MODELL, u.get('prompt_tokens', 0), u.get('completion_tokens', 0), float(u.get('cost') or 0), '%s %s' % (strong, sorszam))
        try:
            tart = d['choices'][0]['message']['content']
            j = json.loads(re.sub(r'^```(?:json)?|```$', '', tart.strip()).strip())
        except Exception:
            j = {'itelet': 'hibas_valasz', 'vers': '', 'indok': ''}
        it, vers, indok = str(j.get('itelet', '')), str(j.get('vers', '')), str(j.get('indok', '')).replace('\t', ' ').replace('\n', ' ')
        igazolt = 'nem'
        rovid = G in fa or G in ja   # geresszel rövidített futam: a váz + 8 betűs rés bármely szóra illik, a kapu nem véd
        if it == 'javasolt' and vers in versek and not rovid:
            egyedi = [k for k in cand if bib.van_versben(ja, k) is True]
            if bib.van_versben(ja, vers) is True and bib.van_versben(fa, vers) is False and egyedi == [vers]:
                igazolt = 'igen'
        if it == 'forras' and vers in versek and bib.van_versben(fa, vers) is True and bib.van_versben(ja, vers) is False:
            igazolt = 'forras_igazolt'
        ki[kulcsa] = '\t'.join([strong, sorszam, bdb_id, szo_s, el, fa, ja, ';'.join(mutat), it, vers, indok, igazolt,
                                'javitva' if igazolt == 'igen' else 'jelolt_marad', prov])
    with open(KIMENET, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(fej) + '\n')
        for v in ki.values():
            f.write(v + '\n')
    c = collections.Counter((v.split('\t')[8], v.split('\t')[11]) for v in ki.values())
    print('tétel:', len(ki), '| ítélet × igazolás:', dict(c), '| OpenRouter költség eddig (USD): %.4f' % koltseg_osszeg())


main()
