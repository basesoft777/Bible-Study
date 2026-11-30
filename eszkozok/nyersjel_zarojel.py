"""nyersjel_zarojel.py — a páratlan zárójelek javítása a szótári magyar szövegben: kérés-építés, Batch, alkalmazás (F0.70).

A páratlan zárójelet a szócikk szintjén méri (a szócikk soraiban a ')' nyitó nélkül, a '(' záró nélkül), minden páratlan
jelre egy kis kérést épít (a jel körüli részlet), a válaszból pontos egyezésű B78 sort csinál (`adat/szotar_hu_javitas.tsv`).
A modell csak a beszúrás/törlés helyét mondja (egy horgony-szöveggel); a gép ellenőrzi, hogy a javítás egyetlen zárójel
beszúrása vagy törlése, és hogy a szócikk páratlan jeleinek száma csökken. A forrásszöveg nem íródik át (DT28).

  szaraz   --munka D           egysegek.jsonl + keresek.jsonl hálózat nélkül; kérésszám, token- és költségbecslés (manual)
  kuld     --munka D --plafon USD   a kérések beküldése a Batch API-ra (PARDES_API_KEY; plafon nélkül tilos)
  allapot  --munka D           a batch állapota
  begyujt  --munka D           a kész batch válaszai a valaszok.jsonl-be + futasnaplo.tsv (mért költség)
  alkalmaz --munka D [--ir]    a válaszokból B78-sorok; --ir nélkül száraz (darabszám, elutasítások a munkamappába)

A munkamappa a repón kívül van. A kulcs csak a REST-fejlécbe megy (karoli_strong/api_koteg.py), ide soha nem kerül.
A subagentes (előfizetői) út ugyanazt a keresek.jsonl-t használja: a válasz `valaszok.jsonl` sora
{"custom_id": ..., "szoveg": <a válasz>, "modell": <tényleges modell>, "eredet": "subagent"}.
"""
import argparse
import collections
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ESZKOZOK)
sys.path.insert(0, ESZKOZOK)
sys.path.insert(0, os.path.join(ESZKOZOK, 'karoli_strong'))

import nyersjel_javit as J  # noqa: E402

MODELL = 'claude-sonnet-5-5'
MAX_TOKENS = 600
ESZKOZ = {'name': 'javitas', 'description': 'A páratlan zárójel javítása (egyetlen beszúrás vagy törlés).',
          'input_schema': {'type': 'object', 'required': ['akcio', 'utan', 'indok'], 'properties': {
              'akcio': {'type': 'string', 'enum': ['zaro_beszur', 'nyito_beszur', 'torol', 'nem_dont']},
              'utan': {'type': 'string'}, 'indok': {'type': 'string'}}}}
AR_BE, AR_KI = 1.00, 5.00          # USD / millió token, Batch-áron (karoli_strong/api_koteg.py)
TOKEN_KARAKTER = 2.0               # becslés (manual): a magyar+héber/görög karakter / token (óvatos)
KIMENET_BECSLES = 90               # becslés (manual): kimeneti token / kérés
ABLAK_ELORE, ABLAK_HATRA = 200, 800
RENDSZER = ('Magyar nyelvű szótári (BDB héber, Thayer görög) szövegrészleteket javítasz. A szövegben egy zárójel páratlan: '
            'párja nincs a szócikkben (a forrás digitalizálási hibája). A feladat egyetlen zárójel beszúrása vagy törlése, '
            'a szöveg bármi más módosítása nélkül.')
UTASITAS = '''A páratlan zárójel a részletben ⟦ ⟧ jelek között áll: {mit}.

Döntsd el, mi a legvalószínűbb eredeti alak, és add meg: A választ a `javitas` eszköz hívásával add meg (előbb ne írj gondolatmenetet; közvetlenül hívd az eszközt; az indok egy mondat az "indok" mezőben):
{{"akcio": "{ak1}" | "torol" | "nem_dont", "utan": "<szó szerinti szövegrész>", "indok": "<egy rövid mondat>"}}

- "{ak1}": {ak1_leiras}
  Az "utan" egy szó szerinti, a részletből idézett szövegrész (a ⟦ ⟧ jelek nélkül, 12–40 karakter, ha a részlet elég hosszú), amely PONTOSAN ott végződik, ahová a zárójel kerül (a záró szóközt is idézd, ha a zárójel a szóköz után jön). A részletben egyszer álljon.
- "torol": a kiemelt zárójel felesleges (pl. dupla zárójel vagy a nyitó párja elveszett és nem pótolható); a kiemelt jel törlődik.
- "nem_dont": ha a részletből nem eldönthető.
A legkisebb módosítást válaszd: a hiányzó záró zárójel a zárójeles közbevetés (utalás, rövidítés, idézett hely, magyarázat) végére kerül, ahol a mondat a főszövegben folytatódik; a hiányzó nyitó a zárójeles rész elejére.

Részlet:
{ablak}'''


def paratlanok(szoveg):
    """[(fajta, pozíció)] — 'nyito' (záró nélküli '(') és 'zaro' (nyitó nélküli ')')."""
    from lapgen.bemenet.szotar_javitas import zarojel_hibak
    return zarojel_hibak(szoveg)


def szocikk_csoportok():
    """{(szótár, Strong, bdb_id): [(kulcs, szöveg)]} a sorok sorrendjében — a gate szócikk-szintje."""
    from lapgen import bemenet
    from lapgen.bemenet import gerinc as gerinc_be
    b = bemenet.Bemenet(J.GYOKER)
    g = gerinc_be.gerinc(b)
    bid = {}
    for s, rows in g._bdb_sz.items():
        for r in rows:
            bid[(s, r['sorszam'])] = r['bdb_id']
    grp = collections.OrderedDict()
    for sz, st, k, t in J.forras_sorok():
        grp.setdefault((sz, st, bid.get((st, k), '') if sz == 'BDB' else ''), []).append((k, t))
    return grp


def egysegek_epit(grp):
    """Minden páratlan jelre egy egység: azonosító, hely, fajta, részlet (⟦ ⟧ jelekkel)."""
    ki = []
    for (sz, st, bd), sorok in grp.items():
        egesz, kezdetek, p = [], [], 0
        for k, t in sorok:
            kezdetek.append((p, k, t))
            egesz.append(t)
            p += len(t) + 1
        for fajta, i in paratlanok(' '.join(egesz)):
            for p0, k, t in kezdetek:
                if p0 <= i < p0 + len(t):
                    j = i - p0
                    a = max(0, j - (ABLAK_ELORE if fajta == 'nyito' else ABLAK_HATRA))
                    b = min(len(t), j + 1 + (ABLAK_HATRA if fajta == 'nyito' else ABLAK_ELORE))
                    ablak = t[a:j] + '⟦' + t[j] + '⟧' + t[j + 1:b]
                    ki.append({'custom_id': 'zj-%04d' % (len(ki) + 1), 'szotar': sz, 'strong': st, 'bdb_id': bd,
                               'kulcs': k, 'fajta': fajta, 'poz': j, 'ablak_kezdet': a, 'ablak_veg': b,
                               'ablak': ablak})
                    break
    return ki


def kerem(e):
    if e['fajta'] == 'nyito':
        mit, ak1, leiras = ('egy nyitó „(”, amelynek a szócikkben nincs záró párja',
                            'zaro_beszur', 'a hiányzó záró „)” beszúrása közvetlenül az "utan" szöveg után')
    else:
        mit, ak1, leiras = ('egy záró „)”, amelynek a szócikkben nincs nyitó párja',
                            'nyito_beszur', 'a hiányzó nyitó „(” beszúrása közvetlenül az "utan" szöveg után')
    szoveg = UTASITAS.format(mit=mit, ak1=ak1, ak1_leiras=leiras, ablak=e['ablak'])
    return {'custom_id': e['custom_id'],
            'params': {'model': MODELL, 'max_tokens': MAX_TOKENS, 'thinking': {'type': 'between_tools'}, 'system': RENDSZER,
                       'messages': [{'role': 'user', 'content': szoveg}],
                       'tools': [ESZKOZ]}}


def jsonl_ir(ut, sorok):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        for s in sorok:
            f.write(json.dumps(s, ensure_ascii=False) + '\n')


def jsonl_olvas(ut):
    if not os.path.exists(ut):
        return []
    with open(ut, encoding='utf-8') as f:
        return [json.loads(x) for x in f if x.strip()]


def becsles(keresek):
    kar = sum(len(k['params']['system']) + len(k['params']['messages'][0]['content']) for k in keresek)
    be = kar / TOKEN_KARAKTER
    ki = len(keresek) * KIMENET_BECSLES
    return be, ki, (be * AR_BE + ki * AR_KI) / 1e6, (be * AR_BE + len(keresek) * MAX_TOKENS * AR_KI) / 1e6


def ut_(munka, nev):
    return os.path.join(munka, nev)


def munka_ellenorzes(munka):
    m = os.path.abspath(munka)
    if m.startswith(os.path.abspath(GYOKER) + os.sep) or m == os.path.abspath(GYOKER):
        sys.exit('MEGÁLLÁS: a munkamappa a repón kívül legyen')
    os.makedirs(m, exist_ok=True)
    return m


def szaraz(munka):
    egys = egysegek_epit(szocikk_csoportok())
    ker = [kerem(e) for e in egys]
    jsonl_ir(ut_(munka, 'egysegek.jsonl'), egys)
    jsonl_ir(ut_(munka, 'keresek.jsonl'), ker)
    be, ki, usd, felso = becsles(ker)
    szam = collections.Counter((e['szotar'], e['fajta']) for e in egys)
    print('egység: %d (%s)' % (len(egys), '; '.join('%s %s %d' % (k[0], k[1], v) for k, v in sorted(szam.items()))))
    print('becslés (manual, mérés nélkül): bemenet %.0f token, kimenet %.0f token; %.3f USD Batch-áron; felső (minden '
          'kérés a max_tokens-ig) %.3f USD' % (be, ki, usd, felso))
    return 0


# ---------- Batch ----------

def futo_osszeg(munka):
    return sum(float(s.get('koltseg_usd') or 0) for s in jsonl_olvas(ut_(munka, 'futasnaplo.jsonl')))


def kuld(munka, plafon, db=None):
    if not plafon or plafon <= 0:
        print('MEGÁLLÁS: beküldés csak megadott plafonnal (--plafon USD)', file=sys.stderr)
        return 3
    import api_koteg as AK
    ker = jsonl_olvas(ut_(munka, 'keresek.jsonl'))
    kesz = {s['custom_id'] for s in jsonl_olvas(ut_(munka, 'valaszok.jsonl'))}
    kuldott = {c for b in jsonl_olvas(ut_(munka, 'batchek.jsonl')) for c in b['cidek']}
    ker = [k for k in ker if k['custom_id'] not in kesz | kuldott]
    if not ker:
        print('nincs beküldendő kérés')
        return 0
    if db:
        ker = ker[:db]
    felso = becsles(ker)[3] + futo_osszeg(munka)
    print('%d kérés; felső becslés %.3f USD / plafon %.2f USD' % (len(ker), felso, plafon))
    if felso > plafon:
        print('MEGÁLLÁS: a felső becslés a plafon fölött van', file=sys.stderr)
        return 3
    b = AK.http('POST', '/v1/messages/batches', {'requests': ker})
    with open(ut_(munka, 'batchek.jsonl'), 'a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps({'batch_id': b['id'], 'cidek': [k['custom_id'] for k in ker],
                            'ts': time.strftime('%Y-%m-%dT%H:%M:%S+00:00', time.gmtime())}) + '\n')
    print('batch beküldve: %s (%d kérés)' % (b['id'], len(ker)))
    return 0


def allapot(munka):
    import api_koteg as AK
    for b in jsonl_olvas(ut_(munka, 'batchek.jsonl')):
        r = AK.http('GET', '/v1/messages/batches/%s' % b['batch_id'])
        print('%s: %s %s' % (b['batch_id'], r.get('processing_status'), json.dumps(r.get('request_counts'))))
    return 0


def _valasz_szoveg(msg, AK):
    for b in msg.get('content') or []:
        if b.get('type') == 'tool_use':
            return json.dumps(b.get('input') or {}, ensure_ascii=False)
    return AK.uzenet_szoveg(msg)


def begyujt(munka):
    import api_koteg as AK
    kesz = {s['custom_id'] for s in jsonl_olvas(ut_(munka, 'valaszok.jsonl'))}
    uj = 0
    for b in jsonl_olvas(ut_(munka, 'batchek.jsonl')):
        sorok = AK.eredmeny_sorok(b['batch_id'], AK.http)
        if sorok is None:
            print('%s: még nem ért véget' % b['batch_id'])
            continue
        for s in sorok:
            cid = s['custom_id']
            if cid in kesz:
                continue
            res = s.get('result', {})
            msg = res.get('message') or {}
            usage = msg.get('usage', {})
            with open(ut_(munka, 'valaszok.jsonl'), 'a', encoding='utf-8', newline='\n') as f:
                f.write(json.dumps({'custom_id': cid, 'tipus': res.get('type'), 'modell': msg.get('model', ''),
                                    'stop': msg.get('stop_reason'), 'szoveg': _valasz_szoveg(msg, AK),
                                    'eredet': 'api:' + b['batch_id']}, ensure_ascii=False) + '\n')
            with open(ut_(munka, 'futasnaplo.jsonl'), 'a', encoding='utf-8', newline='\n') as f:
                f.write(json.dumps({'custom_id': cid, 'modell': msg.get('model', ''), 'usage': usage,
                                    'koltseg_usd': AK.koltseg(usage)}) + '\n')
            kesz.add(cid)
            uj += 1
    print('új válasz: %d; mért összköltség %.4f USD' % (uj, futo_osszeg(munka)))
    return 0


# ---------- alkalmazás ----------

def valasz_json(szoveg):
    m = re.search(r'\{.*\}', szoveg or '', re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except ValueError:
        return None


def szerkesztes(e, v):
    """(sorpozíció, törölt hossz, beszúrt szöveg) az egység válaszából, vagy (None, ok) elutasításnál."""
    if not isinstance(v, dict):
        return None, 'nem JSON'
    ak = v.get('akcio')
    poz = e['poz']
    if ak == 'torol':
        return (poz, 1, ''), None
    ak1 = 'zaro_beszur' if e['fajta'] == 'nyito' else 'nyito_beszur'
    if ak != ak1:
        return None, 'akció: %s' % ak
    utan = v.get('utan')
    if not isinstance(utan, str) or not utan:
        return None, 'üres horgony'
    plain = e['ablak'].replace('⟦', '').replace('⟧', '')
    n = plain.count(utan)
    if n != 1:
        return None, 'a horgony %d-szer áll' % n
    i = e['ablak_kezdet'] + plain.index(utan) + len(utan)
    if e['fajta'] == 'nyito' and i <= poz:
        return None, 'a záró a nyitó előtt'
    if e['fajta'] == 'zaro' and i > poz:
        return None, 'a nyitó a záró után'
    # a beszúrt zárójel és a párja között tartalomnak kell állnia (nem „()” és nem „( )”)
    plain_sor = e['ablak_kezdet']
    kozte = plain[(poz + 1 - plain_sor):(i - plain_sor)] if e['fajta'] == 'nyito' else plain[(i - plain_sor):(poz - plain_sor)]
    if len(re.sub(r'[\s()\[\]]', '', kozte)) < 2:
        return None, 'üres zárójel'
    return (i, 0, ')' if e['fajta'] == 'nyito' else '('), None


def sor_csere(szoveg, poz, torol, be, hasznalt=()):
    """Egy szerkesztés pontos egyezésű B78-sora: (hibás alak, javított alak), egyedi kontextussal."""
    uj = szoveg[:poz] + be + szoveg[poz + torol:]
    for bal in (0, 8, 14, 22, 32, 48, 70):
        for jobb in (0, 8, 14, 22, 32, 48):
            a, b = max(0, poz - bal), min(len(szoveg), poz + torol + jobb)
            hibas = szoveg[a:b]
            javitott = szoveg[a:poz] + be + szoveg[poz + torol:b]
            if (hibas and javitott and hibas == hibas.strip() and javitott == javitott.strip() and hibas != javitott
                    and szoveg.count(hibas) == 1 and hibas not in hasznalt and not J._NYERS_RX.search(javitott) and '\t' not in hibas + javitott
                    and not re.search(r'[A-Za-z]\.?\d+[Ͱ-Ͽἀ-῿]', javitott)):
                return hibas, javitott, uj
    return None, None, szoveg


def alkalmaz(munka, ir):
    egys = {e['custom_id']: e for e in jsonl_olvas(ut_(munka, 'egysegek.jsonl'))}
    val = {s['custom_id']: s for s in jsonl_olvas(ut_(munka, 'valaszok.jsonl'))}
    grp = szocikk_csoportok()
    szerk, elutas = collections.defaultdict(list), []
    for cid, e in egys.items():
        s = val.get(cid)
        if not s:
            elutas.append((cid, 'nincs válasz'))
            continue
        v = valasz_json(s.get('szoveg'))
        sz, ok = szerkesztes(e, v)
        if sz is None:
            elutas.append((cid, ok))
            continue
        szerk[(e['szotar'], e['strong'], e['bdb_id'], e['kulcs'])].append((sz, cid, (v or {}).get('indok') or ''))
    uj, db, hasznalt = [], 0, {}
    with open(J.TABLA, encoding='utf-8', newline='') as f:
        for sor in f.read().split(chr(10)):
            m = sor.split(chr(9))
            if len(m) >= 9 and not sor.startswith('#') and m[0] in ('BDB', 'Thayer'):
                hasznalt.setdefault((m[0], m[1], m[2]), set()).add(m[3])
    for (szt, st, bd, kulcs), lista in szerk.items():
        sorok = dict(grp[(szt, st, bd)])
        for (poz, torol, be), cid, indok in sorted(lista, key=lambda x: -x[0][0]):
            elozo = sorok[kulcs]
            elo = len(paratlanok(' '.join(sorok[k] for k, _t in grp[(szt, st, bd)])))
            hibas, javitott, uj_szoveg = sor_csere(elozo, poz, torol, be, hasznalt.setdefault((szt, st, kulcs), set()))
            if hibas is None:
                elutas.append((cid, 'nincs egyedi kontextus'))
                continue
            sorok[kulcs] = uj_szoveg
            if len(paratlanok(' '.join(sorok[k] for k, _t in grp[(szt, st, bd)]))) >= elo:
                sorok[kulcs] = elozo
                elutas.append((cid, 'a páratlan jelek száma nem csökkent'))
                continue
            hasznalt.setdefault((szt, st, kulcs), set()).add(hibas)
            uj.append((szt, st, kulcs, hibas, javitott, cid, indok, be, torol))
            db += 1
    print('elfogadott szerkesztés: %d; elutasított: %d (%s)' % (
        db, len(elutas), dict(collections.Counter(o.split(':')[0] for _c, o in elutas))))
    jsonl_ir(ut_(munka, 'elutasitott.jsonl'), [{'custom_id': c, 'ok': o} for c, o in elutas])
    jsonl_ir(ut_(munka, 'elfogadott.jsonl'), [dict(zip(('szotar', 'strong', 'kulcs', 'hibas', 'javitott', 'cid', 'indok',
                                                        'be', 'torol'), x)) for x in uj])
    if not ir:
        return 0
    tabla_ir(uj)
    return 0


def tabla_ir(uj):
    import datetime
    with open(J.TABLA, encoding='utf-8', newline='') as f:
        eredeti = f.read()
    if '\r' in eredeti or not eredeti.endswith('\n'):
        sys.exit('MEGÁLLÁS: a tábla CRLF-et tartalmaz vagy nem újsorral végződik')
    ts = datetime.date.today().isoformat()
    ref = J.DONTES_REF.replace('a szabály gépi, 0 USD', 'a javítás a Batch-modell horgonya, géppel ellenőrizve')
    sorok = []
    for szt, st, kulcs, hibas, javitott, cid, indok, be, torol in uj:
        akcio = 'törölt felesleges zárójel' if torol else ('beszúrt záró „)”' if be == ')' else 'beszúrt nyitó „(”')
        ind = 'páratlan zárójel (a forrásban is): %s; %s' % (akcio, indok.replace('\t', ' ').replace('\n', ' ')[:160])
        prov = 'manual | scope=F0.70 páratlan zárójel | forras=eszkozok/nyersjel_zarojel.py (%s, %s) | ts=%s' % (
            cid, MODELL, ts)
        sorok.append('\t'.join((szt, st, kulcs, hibas, javitott, J.TETEL, ind, ref, prov)))
    with open(J.TABLA, 'w', encoding='utf-8', newline='') as f:
        f.write(eredeti + '\n'.join(sorok) + '\n')
    with open(J.TABLA, encoding='utf-8', newline='') as f:
        utana = f.read()
    if not utana.startswith(eredeti):
        sys.exit('MEGÁLLÁS: a meglévő sorok megváltoztak')
    print('hozzáírva: %d sor' % len(sorok))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('parancs', choices=('szaraz', 'kuld', 'allapot', 'begyujt', 'alkalmaz'))
    ap.add_argument('--munka', required=True)
    ap.add_argument('--plafon', type=float)
    ap.add_argument('--ir', action='store_true')
    ap.add_argument('--db', type=int, help='kuld: csak az első N hiányzó kérés (próbakör)')
    a = ap.parse_args()
    munka = munka_ellenorzes(a.munka)
    sys.exit({'szaraz': lambda: szaraz(munka), 'kuld': lambda: kuld(munka, a.plafon, a.db), 'allapot': lambda: allapot(munka),
              'begyujt': lambda: begyujt(munka), 'alkalmaz': lambda: alkalmaz(munka, a.ir)}[a.parancs]())


if __name__ == '__main__':
    main()
