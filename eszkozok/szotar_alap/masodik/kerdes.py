"""F241-KU28.9 (B): a modell-ítélet a 2. javításadag cseréire: kerdes.py <T> szamol | elo [ig] | kuld <modell> <tól> <ig> | allapot | koltseg

T: munkamappa (tetelek.json, keresek.json, a válaszok). A kéréseket az `epit()` írja (a proba100.py, ill. a teljes futás hívja).
`elo`: élő hívás párhuzamosan, `kuld`: Message Batches (fél ár); a válaszok azonos alakban, a `valaszok()` mindkettőt olvassa."""
import collections
import concurrent.futures
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
I = AL.I

MODELL = 'claude-opus-5-6'
AR_ELO = 4, 20                          # USD / millió token (élő); a Batch a fele
ADAG = 36000                            # karakter / kérés
SZAKASZ_MAX = 600                       # ennyi jel a vizsgált szakaszból a hely két oldalán
SEF_MAX = 600                           # a Sefaria-részlet legnagyobb hossza
VERS_N = 3                              # ennyi idézett vers
SZALAK = 8
UTASITAS = """A Brown–Driver–Briggs (BDB) héber–angol szótár digitális szövegének egyes helyeit vizsgálod. A szöveg gépi átvételből származik, sérülések lehetnek benne. Minden tétel egy javasolt javítás; te döntöd el, beírható-e.
Minden tételnél kapsz:
- <cimszo>: a szócikk címszava (Strong-szám és héber lemma);
- <elozo>, <kovetkezo> (ha van): a szomszéd szakaszok ide eső széle, összefüggő szöveg a vizsgált szakasszal;
- <szakasz>: a vizsgált szakasz, a hely helyén ⟦HELY⟧ jellel;
- <mai>: a hely mai szövege; <javaslat>: ami a helyére kerülne;
- <versek> (ha van): idézett igehelyek héber szövege (TAHOT, kantillációs jelek nélkül, a Károli-számozás szerint; az angol számozás néhol eltér). Héber alaknál erős bizonyíték, de a szótár címszót, más ragozott alakot vagy rövidített idézetet is írhat;
- <regi_a_versben> (ha van): a mai szöveg eltűnő héber szava ezekben a versekben is előfordul. Külön döntsd el, hogy a szótár ezen a helyen nem éppen azt a szót idézi-e; az indokod erre feleljen;
- <sefaria> (ha van): a Sefaria digitális BDB-jének részlete a hely környékéről. Ez is gépi átvétel, TÉVEDHET, nem mérce.
Ítélet: "elfogad" csak akkor, ha a mai szöveg hibás ÉS a javaslat minden jelében helyes szótári szöveg. Minden más esetben "elutasit": ha a mai szöveg jó, ha a javaslat csak részben javít vagy új hibát hoz, és akkor is, ha a rendelkezésre álló adatból nem dönthető el biztosan. A javaslatok egy része szándékosan vagy véletlenül hibás; az "elutasit" teljes értékű válasz.
Az eddigi hibák ilyenek voltak, ezeket minden tételnél külön nézd meg, betűről betűre:
- héber magánhangzójelek és dágés (egy elveszett vagy hozzáadott pont is hiba);
- a szavakat összekötő kötőjel (maqqéf) elvesztése vagy rosszul átvett alakja;
- két szó, vagy egy héber szó és egy könyvnév, szám összetapadása;
- a zárójelek párja;
- olyan szó hozzáadása, amely a szomszéd szakasz szélén már ott áll;
- a betű javul, de több héber szó sorrendje fordítva marad;
- a BDB rövidítései (׳-vel rövidített héber szavak, v., sf., cstr., Pf., Impf., "+" stb.), a számok és a latin átírás jelei (ā ē ū ǧ ʿ ʾ ṣ ḳ ṭ ḫ).
Válasz: kizárólag egy JSON-tömb, magyarázat és kódkerítés nélkül, minden tételhez egy elemmel:
[{"id":"…","itelet":"elfogad|elutasit","bizonyitek":"a döntő bizonyíték helye: igehely (pl. Ézs 8:22), sefaria, szakasz, szomszéd szakasz vagy nyelvtan","indok":"egy rövid magyar mondat, legalább három, legfeljebb tizenkét szó"}]"""
I.UTASITAS, I.AR, I.MAXT = UTASITAS, {MODELL: (AR_ELO[0] / 2, AR_ELO[1] / 2)}, 32000


def versek(A, r, c, s, e, uj, n=VERS_N):
    """[(igehely, szöveg)]: a helyhez legközelebbi `n` idézett vers (idézett vers híján a szócikk versei); ha a régi (a kapu
    keresése szerint, `kezi`) vagy a javasolt alak csak egy távolabbi versben áll, az a legtávolabbi helyére kerül"""
    B = AL.B
    h_ = sorted(AL.lista.hivatkozasok(c, A.mt, A.letezik), key=lambda x: max(x[0] - e, s - x[1], 0))
    kozel = [x[2] for x in h_ if x[0] <= e + AL.lista.ABLAK and x[1] >= s - AL.lista.ABLAK]
    tav = list(dict.fromkeys([x[2] for x in h_] + [h for h in r['helyek'].split('; ') if h]))
    jo = list(dict.fromkeys(kozel or [x[2] for x in h_] or tav))[:n]
    uj_szavak = {w for w in set(B._heber_szavak(uj)) - set(B._heber_szavak(r['regi'])) if len(B._massalhangzok(w)) > 1}
    kell = []
    for benne in ((lambda h: h in r['kezi'].split('; ')), (lambda h: bool(uj_szavak & A.vers_szavak(h)))):
        talalt = [h for h in tav if benne(h)]
        if talalt and not any(map(benne, jo)) and not any(map(benne, kell)):
            kell.append(talalt[0])
    jo = [h for h in tav if h in jo[:n - len(kell)] + kell]
    return [(h, x) for h, x in ((h, I.vers_szoveg(A.tahot, h)) for h in jo) if x]


def kozepre(s, n):
    """az `s` középső, legfeljebb `n` jeles része, szóhatáron"""
    if len(s) <= n:
        return s
    a = (len(s) - n) // 2
    return s[a:a + n].split(' ', 1)[-1].rsplit(' ', 1)[0]


def tetel(A, r, uj=None):
    """egy alap-sor (vagy csali) kérdése; `uj`: elrontott javaslat"""
    k = r['strong'], r['sorszam']
    c, s = A.cel[k], int(r['kezdet'])
    e = s + len(r['regi'])
    assert c[s:e] == r['regi'], r['id']
    elozo, koveto = A.szomszed(*k)
    b, j = max(0, s - SZAKASZ_MAX), min(len(c), e + SZAKASZ_MAX)
    return dict(lelet=r['id'], cimszo='%s %s' % (k[0], A.lemma.get(k[0], '')), elozo=elozo[-AL.SZOMSZED:], koveto=koveto[:AL.SZOMSZED],
                szakasz=('…' if b else '') + c[b:s] + '⟦HELY⟧' + c[e:j] + ('…' if j < len(c) else ''), mai=r['regi'], uj=uj or r['uj'],
                versek='\n'.join('%s: %s' % v for v in versek(A, r, c, s, e, uj or r['uj'])), regi_a_versben=r['kezi'].strip('-'), sefaria=kozepre(r['sefaria_idezet'], SEF_MAX))


def szoveg(x):
    mezok = [('cimszo', 'cimszo'), ('elozo', 'elozo'), ('szakasz', 'szakasz'), ('kovetkezo', 'koveto'), ('mai', 'mai'), ('javaslat', 'uj'),
             ('versek', 'versek'), ('regi_a_versben', 'regi_a_versben'), ('sefaria', 'sefaria')]
    return '<tetel id="%s">\n%s</tetel>' % (x['tid'], ''.join('<%s>%s</%s>\n' % (n, x[m], n) for n, m in mezok if x[m]))


def azon(x):
    """a tétel azonosítója a kérdés tartalmából: változatlan kérdést nem kell újra feltenni"""
    return 'T' + AL.sha(szoveg(dict(x, tid='')))


def epit(T, tetelek):
    """a tételek a munkamappába, és kérések azokra, amelyekre még nincs válasz"""
    os.makedirs(T, exist_ok=True)
    for x in tetelek:
        x['tid'] = azon(x)
    json.dump(tetelek, open(T + '/tetelek.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    megvan = set(I.valaszok(T)[MODELL]) if os.path.exists(T + '/batchek.tsv') else set()
    uj = [x for x in tetelek if x['tid'] not in megvan]
    ker, m = [], ADAG
    for x in uj:
        blokk = szoveg(x)
        if m + len(blokk) > ADAG:
            ker.append([])
            m = 0
        ker[-1].append(blokk)
        m += len(blokk)
    ker = ['\n'.join(a) for a in ker]
    json.dump([{'id': 'masodik-' + AL.sha(x), 'szoveg': x} for x in ker],
              open(T + '/keresek.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('tétel', len(tetelek), 'ebből megválaszolatlan', len(uj), 'kérés', len(ker), 'karakter', sum(map(len, ker)))


def elo(T, ig=None):
    """élő hívás az első `ig` kérésre; a már megválaszolt kérést nem küldi újra"""
    ker = json.load(open(T + '/keresek.json', encoding='utf-8'))[:ig]
    f = T + '/elo.jsonl'
    kesz = {json.loads(x)['custom_id'] for x in open(f, encoding='utf-8').read().split('\n') if x} if os.path.exists(f) else set()

    def egy(x):
        return x['id'], I.api('POST', '', json=dict(I.torzs(MODELL, x), max_tokens=I.MAXT)).json()
    with concurrent.futures.ThreadPoolExecutor(SZALAK) as p, open(f, 'a', encoding='utf-8', newline='') as g:
        for i, r in p.map(egy, [x for x in ker if x['id'] not in kesz]):
            g.write(json.dumps({'custom_id': i, 'result': {'type': 'succeeded', 'message': r}}, ensure_ascii=False) + '\n')
            g.flush()
            print(i, r['stop_reason'], r['usage']['input_tokens'], r['usage']['output_tokens'], flush=True)
    sorok = open(T + '/batchek.tsv').read() if os.path.exists(T + '/batchek.tsv') else ''
    if not sorok.startswith('elo\t'):
        open(T + '/batchek.tsv', 'w').write('elo\t%s\t0\t%d\n' % (MODELL, len(ker)) + sorok)
    koltseg(T)


def koltseg(T):
    """{bemenet, kimenet} tokenben és USD-ben; az `elo.jsonl` élő áron, a többi Batch-áron"""
    ossz, be, kim = 0, 0, 0
    for s in open(T + '/batchek.tsv').read().split('\n'):
        f = '%s/%s.jsonl' % (T, s.split('\t')[0])
        for l in open(f, encoding='utf-8').read().split('\n') if s and os.path.exists(f) else ():
            if l and json.loads(l)['result']['type'] == 'succeeded':
                u = json.loads(l)['result']['message']['usage']
                be, kim = be + u['input_tokens'], kim + u['output_tokens']
                ossz += (u['input_tokens'] * AR_ELO[0] + u['output_tokens'] * AR_ELO[1]) / 1e6 / (1 if s.startswith('elo\t') else 2)
    print('bemenet', be, 'kimenet', kim, 'költség %.4f USD' % ossz)
    return be, kim, ossz


def tiszta(s):
    """a `regi_proba` és a tanútétel elválasztói nem állhatnak az indokban"""
    return re.sub(r'\s+', ' ', re.sub(r'[|\t\r\n]|::|;;', ' ', s or '')).strip()


def valaszok(T):
    """{tid: (itelet, bizonyíték, indok)}; hiányzó, hibás alakú vagy háromszavasnál rövidebb indokú válasz elutasítás"""
    ki = {}
    for x in json.load(open(T + '/tetelek.json', encoding='utf-8')):
        ki[x['tid']] = 'elutasit', '', 'nincs érvényes válasz'
    for i, o in I.valaszok(T)[MODELL].items():
        biz, ind = tiszta(str(o.get('bizonyitek'))), tiszta(o.get('indok'))
        jo = o.get('itelet') == 'elfogad' and biz and len({w.lower() for w in re.findall(r'[^\W\d_]{2,}', ind)}) >= AL.B.KEZI_INDOK_SZO
        ki[i] = 'elfogad' if jo else 'elutasit', biz, ind
    return ki


if __name__ == '__main__':
    T, p = sys.argv[1:3]
    if p == 'elo':
        elo(T, int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif p == 'koltseg':
        koltseg(T)
    else:
        I.halozat(T, p, sys.argv[3:])
