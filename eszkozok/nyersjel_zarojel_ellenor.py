"""nyersjel_zarojel_ellenor.py — a F0.70 beszúrás-típusú zárójelsorok független, második Batch-körös ellenőrzése (F0.81 C).

A F0.70 Batch-kör sorait egy 80-as mintaolvasás 35%-ban rossznak találta (a törlések 52,5%-a, a beszúrások 17,5%-a).
A törlés-típusú sorokat visszavontuk; a beszúrásokat ez az eszköz bírálja: soronként a magyar sor-ablak, az angol forrás és
a javítás alapján egy ítélet (helyes / kerdeses / rossz) és egy mondatnyi indok. A „rossz” és a „kerdeses” sor visszavonandó.
Az eszköz a `nyersjel_zarojel.py` Batch-csatornáját használja (kuld / allapot / begyujt); a kulcs csak a REST-fejlécbe megy.

  epit   --munka D [--minta]   egysegek.jsonl + keresek.jsonl: --minta = a 80-as minta beszúrás-sorai (kapu), különben az összes
                               megmaradt F0.70 beszúrás-sor
  kuld / allapot / begyujt     mint a nyersjel_zarojel.py-ban (közös munkamappa-formátum)
  ertekel  --munka D           a válaszok összevetése: --minta esetén a kapu (a „rossz” címkéjű sorokból hányat fog meg);
                               különben a visszavonandó sorok listája (visszavonando.txt a munkamappában)
A munkamappa a repón kívül van.
"""
import argparse
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ESZKOZOK)
sys.path.insert(0, ESZKOZOK)
sys.path.insert(0, os.path.join(ESZKOZOK, 'karoli_strong'))

import nyersjel_zarojel as Z  # noqa: E402

TABLA = os.path.join(GYOKER, 'adat', 'szotar_hu_javitas.tsv')
MODELL = Z.MODELL
Z.MAX_TOKENS = 2500          # az első körben (600) 8/37 válasz csonkult: a modell az ítélet előtt gondolkodik
ESZKOZ = {'name': 'itelet', 'description': 'A zárójel-javítás ítélete.',
          'input_schema': {'type': 'object', 'required': ['itelet', 'indok'], 'properties': {
              'itelet': {'type': 'string', 'enum': ['helyes', 'kerdeses', 'rossz']}, 'indok': {'type': 'string'}}}}
RENDSZER = ('Magyar nyelvű szótári (BDB héber, Thayer görög) szövegek zárójel-javítását bírálod. Egy gépi javítás egyetlen '
            'zárójelet szúrt be egy szócikk-sorba. A magyar szöveg az angol szótári forrás fordítása, a forrás '
            'digitalizálási hibákat tartalmazhat. Szigorú, független bíráló vagy: az indokolatlan javítást nem hagyod jóvá.')
UTASITAS = '''Szótár: {szotar}, {strong}, sor: {kulcs}.

A javítás: a „{hibas}” helyébe „{javitott}” került (beszúrt zárójel: {mit}).

Magyar sor, a javítás utáni állapotban (a beszúrt zárójelet ⟦ ⟧ jelöli):
{hu_ablak}

Angol forrásszöveg ugyanebből a sorból (a nyers digitalizált forrás, a megfelelő rész környéke):
{en_ablak}

Ítéld meg: a beszúrt zárójel a helyes helyen áll-e? Helyes, ha a zárójel az eredeti (angol, nyomtatott) szerkezet szerint a zárójeles közbevetés (utalás, rövidítés, idézett hely, változat-megjegyzés, magyarázat) valódi végére, ill. elejére került, és nem teszik zárójelbe a főszöveg egy részét (például az igehelyet, a következő jelentést vagy a fordítást); és a párja valóban az, amelyet a páratlan jel kereste. Rossz, ha a zárójel rossz helyre kerül, hamis párt zár le, vagy az eredeti szerkezetet megváltoztatja. Kérdéses, ha a hely ugyan elfogadható, de nem eldönthető.
Előbb legfeljebb öt mondatban vesd össze az angol forrás zárójel-szerkezetét a magyar sorral (hol nyílik és hol zárul az eredeti közbevetés?), majd az `itelet` eszköz hívásával add meg az ítéletet (az indok egy mondat).'''


def sorok_olvas(szoveg):
    L = szoveg.split('\n')
    return L, [(i, l.split('\t')) for i, l in enumerate(L) if l and not l.startswith('#') and not l.startswith('szotar\t')]


def texts_():
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
    T = {}
    en = {}
    fh = None
    with open(os.path.join(GYOKER, 'adat', 'bdb_szakasz_hu.tsv'), encoding='utf-8', newline='') as f:
        for l in f.read().split('\n'):
            if l.startswith('#') or not l:
                continue
            c = l.split('\t')
            if fh is None:
                fh = c
                continue
            d = dict(zip(fh, c))
            T[('BDB', d['strong'], d['sorszam'])] = d['szoveg_hu']
    fh = None
    with open(os.path.join(GYOKER, 'adat', 'forditasok.tsv'), encoding='utf-8', newline='') as f:
        for l in f.read().split('\n'):
            if l.startswith('#') or not l:
                continue
            c = l.split('\t')
            if fh is None:
                fh = c
                continue
            d = dict(zip(fh, c))
            if d['szotar'] == 'Thayer' and d['allapot'] != 'elavult' and re.fullmatch(r'sz\d+', d['jelentes_szam']):
                T[('Thayer', d['strong'], d['jelentes_szam'])] = d['forditas_hu']
    for nev, szt, kulcsoszlop in (('bdb_szakaszok.tsv', 'BDB', 'sorszam'), ('thayer_szakaszok.tsv', 'Thayer', 'sorszam')):
        fh = None
        with open(os.path.join(GYOKER, 'adat', nev), encoding='utf-8', newline='') as f:
            for l in f.read().split('\n'):
                if l.startswith('#') or not l:
                    continue
                c = l.split('\t')
                if fh is None:
                    fh = c
                    continue
                d = dict(zip(fh, c))
                k = d['sorszam'] if szt == 'BDB' else 'sz' + d['sorszam']
                en[(szt, d['strong'], k)] = d['szoveg']
    return T, en


def valtozas(hibas, javitott):
    """(bal, jobb): a közös előtag és utótag hossza; a változó rész hibas[bal:len-jobb] -> javitott[bal:len-jobb]."""
    n = min(len(hibas), len(javitott))
    bal = 0
    while bal < n and hibas[bal] == javitott[bal]:
        bal += 1
    jobb = 0
    while jobb < n - bal and hibas[len(hibas) - 1 - jobb] == javitott[len(javitott) - 1 - jobb]:
        jobb += 1
    return bal, jobb


def minta_cimkek(md):
    """{(szotar, strong, kulcs): (ítélet, #)} a mintaolvasás beszúrás-soraira."""
    ki = collections.defaultdict(list)
    for sor in open(md, encoding='utf-8').read().split('\n'):
        c = [x.strip() for x in sor.split('|')]
        if len(c) > 9 and c[1].isdigit() and c[5] == 'beszúrás':
            ki[(c[2], c[3], c[4])].append((c[7], int(c[1])))
    return ki


def epit(munka, minta, md):
    T, EN = texts_()
    with open(TABLA, encoding='utf-8', newline='') as f:
        L, sorok = sorok_olvas(f.read())
    cimke = minta_cimkek(md) if minta else {}
    if minta:
        # a minta soraihoz a visszavonás előtti tábla kell: az eredeti sorok a git előzményből
        import subprocess
        elozo = subprocess.run(['git', 'show', 'origin/main:adat/szotar_hu_javitas.tsv'], cwd=GYOKER, capture_output=True).stdout.decode('utf-8')
        L, sorok = sorok_olvas(elozo)
        mai = {tuple(c[:5]) for _i, c in sorok_olvas(open(TABLA, encoding='utf-8', newline='').read())[1]}
    egys, allapot, kihagy = [], dict(T), collections.Counter()
    darab = collections.Counter((c[0], c[1], c[2]) for _i, c in sorok if c[5] == 'F0.70' and len(c[4]) > len(c[3]))
    for i, c in sorok:
        szt, st, k, h, j = c[0], c[1], c[2], c[3], c[4]
        if c[5] != 'F0.70' or len(j) <= len(h):
            if not minta or tuple(c[:5]) in mai:
                t = allapot.get((szt, st, k))
                if t is not None and t.count(h) == 1:
                    allapot[(szt, st, k)] = t.replace(h, j)
            continue
        key = (szt, st, k)
        t = allapot.get(key)
        if t is None or t.count(h) != 1:
            kihagy['nem illeszkedik'] += 1
            continue
        if minta:
            if key not in cimke:
                if tuple(c[:5]) in mai:
                    allapot[key] = t.replace(h, j)
                continue
            if len(cimke[key]) != 1 or darab[key] != 1:
                kihagy['mintasor nem egyértelmű'] += 1
                continue
        bal, jobb = valtozas(h, j)
        uj = t.replace(h, j)
        p = t.index(h) + bal
        be = j[bal:len(j) - jobb]
        hu_ablak = uj[max(0, p - 450):p] + '⟦' + be + '⟧' + uj[p + len(be):p + len(be) + 450]
        e = EN.get(key, '')
        if len(e) > 2800:
            kozep = int(len(e) * (p / max(1, len(uj))))
            e = e[max(0, kozep - 1400):kozep + 1400]
        cid = 'zv-%04d' % (len(egys) + 1)
        egys.append({'custom_id': cid, 'szotar': szt, 'strong': st, 'kulcs': k, 'sor': i, 'hibas': h, 'javitott': j,
                     'be': be, 'hu_ablak': hu_ablak, 'en_ablak': e,
                     'cimke': cimke[key][0][0] if minta else '', 'minta_szam': cimke[key][0][1] if minta else 0})
        if not minta or tuple(c[:5]) in mai:
            allapot[key] = uj
    ker = []
    for e in egys:
        mit = 'záró „)”' if e['be'] == ')' else ('nyitó „(”' if e['be'] == '(' else e['be'])
        ker.append({'custom_id': e['custom_id'], 'params': {
            'model': MODELL, 'max_tokens': Z.MAX_TOKENS, 'thinking': {'type': 'between_tools'}, 'system': RENDSZER,
            'messages': [{'role': 'user', 'content': UTASITAS.format(
                szotar=e['szotar'], strong=e['strong'], kulcs=e['kulcs'], hibas=e['hibas'], javitott=e['javitott'], mit=mit,
                hu_ablak=e['hu_ablak'], en_ablak=e['en_ablak'] or '(nincs forrásszöveg)')}],
            'tools': [ESZKOZ]}})
    Z.jsonl_ir(os.path.join(munka, 'egysegek.jsonl'), egys)
    Z.jsonl_ir(os.path.join(munka, 'keresek.jsonl'), ker)
    be_, ki_, usd, felso = Z.becsles(ker)
    print('egység: %d; kihagyva: %s; becslés (manual): %.3f USD, felső %.3f USD' % (len(egys), dict(kihagy), usd, felso))
    return 0


def ertekel(munka, minta):
    egys = {e['custom_id']: e for e in Z.jsonl_olvas(os.path.join(munka, 'egysegek.jsonl'))}
    val = {s['custom_id']: s for s in Z.jsonl_olvas(os.path.join(munka, 'valaszok.jsonl'))}
    itel = {}
    for cid, e in egys.items():
        v = Z.valasz_json((val.get(cid) or {}).get('szoveg'))
        itel[cid] = (v or {}).get('itelet') if isinstance(v, dict) else None
    print('válasz: %d/%d; ítélet: %s' % (len(val), len(egys), dict(collections.Counter(itel.values()))))
    if minta:
        rossz = [c for c, e in egys.items() if e['cimke'] == 'rossz']
        kerd = [c for c, e in egys.items() if e['cimke'] == 'kérdéses']
        helyes = [c for c, e in egys.items() if e['cimke'] == 'helyes']
        fog = lambda lst: sum(1 for c in lst if itel.get(c) in ('rossz', 'kerdeses'))
        print('minta-sor: %d (rossz %d, kérdéses %d, helyes %d)' % (len(egys), len(rossz), len(kerd), len(helyes)))
        print('KAPU: a rossz sorokból megfogott %d/%d = %.1f%%' % (fog(rossz), len(rossz), 100.0 * fog(rossz) / max(1, len(rossz))))
        print('      a kérdéses sorokból megfogott %d/%d' % (fog(kerd), len(kerd)))
        print('      a helyes sorokból tévesen megfogott %d/%d (elveszett jó javítás)' % (fog(helyes), len(helyes)))
        for c in rossz + kerd:
            e = egys[c]
            print('  #%d %s %s %s címke=%s ítélet=%s' % (e['minta_szam'], e['szotar'], e['strong'], e['kulcs'], e['cimke'], itel[c]))
        return 0
    vissza = [egys[c] for c in egys if itel.get(c) in ('rossz', 'kerdeses') or itel.get(c) is None]
    Z.jsonl_ir(os.path.join(munka, 'visszavonando.jsonl'), vissza)
    print('visszavonandó (rossz, kérdéses vagy válasz nélkül): %d' % len(vissza))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('parancs', choices=('epit', 'kuld', 'allapot', 'begyujt', 'ertekel'))
    ap.add_argument('--munka', required=True)
    ap.add_argument('--minta', action='store_true')
    ap.add_argument('--md', default=os.path.join(GYOKER, 'naplok', 'F070_MINTAOLVASAS_2026-11-30.md'))
    ap.add_argument('--plafon', type=float)
    ap.add_argument('--db', type=int)
    a = ap.parse_args()
    munka = Z.munka_ellenorzes(a.munka)
    sys.exit({'epit': lambda: epit(munka, a.minta, a.md), 'kuld': lambda: Z.kuld(munka, a.plafon, a.db),
              'allapot': lambda: Z.allapot(munka), 'begyujt': lambda: Z.begyujt(munka),
              'ertekel': lambda: ertekel(munka, a.minta)}[a.parancs]())


if __name__ == '__main__':
    main()
