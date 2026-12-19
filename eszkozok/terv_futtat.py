#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
terv_futtat.py -- az `adat/terv_lepesek.tsv` feladatgráfjának futtatója: élő állapot és a szabad lépés indító mezői.

A szerkesztő, 2026-12-19, D40 („Kevesebb improvizáció. hasonló kellene mint a deepseek harness agent teams”), és a
„A KI0 a tervtáblát feladatgráfként, futtatóval együtt építse meg?” kérdésre: „Igen, futtatóval”.

A szabad lépést és az indító mezőket ez a szkript számolja (`.claude/commands/terv-futtat.md`); az élő állapot a PR-ból
és az ágból jön, nem kézi mezőből. A szkript sessiont nem indít, a táblához nem ír.

Használat:
    python eszkozok/terv_futtat.py allapot [<szál>] [--mind] [--offline] [--json]
    python eszkozok/terv_futtat.py szabad  [<szál>] [--cimzett <session-id>] [--offline] [--json]

A szál elhagyható: alapértéke az egyetlen szál, amelynek van nem kész, nem elvetett, szerepes sora (több: felsorolás, kilépés 2).

Kilépési kód: 0 siker; 2 hibás argumentum, ismeretlen szál vagy hibás tábla.
Alapból csak a `szerep` mezővel bíró (gráfként kezelt) sorok látszanak; a régi sorok (üres szerep) csak `--mind`-del, és
`szabad`-ként soha. A függésszámításban minden sor látszik.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLA = 'adat/terv_lepesek.tsv'
OSZLOPOK = ('szal', 'lepes', 'leiras', 'allapot', 'hivatkozas', 'sorrend', 'fugg', 'kesz_merce', 'szerep')

# Szálanként konstans: a szerkesztő jóváhagyása és a terv fájlja (új szál: új sor, a szerkesztő szavával).
SZALAK = {
    '241': {
        'idezet': 'a szerkesztő, 2026-12-19: „Igen, elfogadom” (a kiadásig vezető terv, naplok/F241_IRANYITAS.md D40)',
        'terv': 'naplok/F241_KIADASI_TERV_2026-12-19.md',
    },
}

# a modell_szerepek.json `ajanlott` családneve -> a start_session `model` mezőjének teljes neve
MODELL_NEVEK = {'opus': 'claude-opus-5-5', 'sonnet': 'claude-sonnet-5-5', 'haiku': 'claude-haiku-5-5'}
EFFORT_SORREND = ('low', 'medium', 'high', 'xhigh', 'max')

PR_MINTA = re.compile(r'PR\s*#(\d+)')
AG_MINTA = re.compile(r'ág\s+(claude/[\w./-]+)')
CSOPORT_MINTA = re.compile(r'ütközési csoport:\s*([A-Za-z0-9]+)')
LAPGEN_MINTA = re.compile(r'lapgen:\s*igen')


class TablaHiba(Exception):
    pass


# ---------------------------------------------------------------------------
# Külső réteg (cserélhető a tesztben): gh és git
# ---------------------------------------------------------------------------
def _futtat(args, cwd, idokorlat=30):
    """(kilépési kód, stdout szövege) vagy None, ha a hívás nem sikerült; a kimenet bájtként, utf-8-ként dekódolva."""
    try:
        p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=idokorlat)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.returncode, p.stdout.decode('utf-8', errors='replace')


def gh_pr_allapot(szam, gyoker=GYOKER):
    """{'state': ..., 'mergedAt': ...} vagy None (a hívás hibázott)."""
    r = _futtat(['gh', 'pr', 'view', str(szam), '--json', 'state,mergedAt'], gyoker)
    if r is None or r[0] != 0:
        return None
    try:
        adat = json.loads(r[1])
    except ValueError:
        return None
    return adat if isinstance(adat, dict) else None


def ag_van(ag, gyoker=GYOKER):
    """True / False; None, ha sem a távoli, sem a helyi vizsgálat nem dönthető el."""
    t = _futtat(['git', 'ls-remote', '--heads', 'origin', ag], gyoker)
    if t is not None and t[0] == 0 and t[1].strip():
        return True
    h = _futtat(['git', 'rev-parse', '--verify', '-q', 'refs/heads/%s' % ag], gyoker)
    if h is not None and h[0] == 0:
        return True
    if t is None or t[0] != 0 or h is None:
        return None
    return False


def main_hash(gyoker=GYOKER):
    r = _futtat(['git', 'rev-parse', '--short', 'origin/main'], gyoker)
    return r[1].strip() if r and r[0] == 0 and r[1].strip() else None


# ---------------------------------------------------------------------------
# Tábla és szerepek
# ---------------------------------------------------------------------------
def tabla_olvas(gyoker):
    """[{oszlop: érték}] fejléc szerint; split('\\t'), nem csv. TablaHiba a hibás táblára."""
    ut = os.path.join(gyoker, *TABLA.split('/'))
    if not os.path.isfile(ut):
        raise TablaHiba('hiányzik a tábla: %s' % TABLA)
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    if not sorok or tuple(sorok[0].split('\t')) != OSZLOPOK:
        raise TablaHiba('a %s fejléce eltér a várttól: %s' % (TABLA, ', '.join(OSZLOPOK)))
    ki = []
    for x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(OSZLOPOK) - len(m))
        ki.append({k: v.strip() for k, v in zip(OSZLOPOK, m)})
    return ki


def nyitott_szalak(gyoker):
    """A szálak (rendezve), amelyeknek van nem kész, nem elvetett sora nem üres `szerep`-pel (a táblai állapot szerint)."""
    return sorted({s['szal'] for s in tabla_olvas(gyoker) if s['szerep'] and s['allapot'] not in ('kesz', 'elvetve')})


def szerepek_olvas(gyoker):
    ut = os.path.join(gyoker, 'eszkozok', 'modell_szerepek.json')
    try:
        with open(ut, encoding='utf-8') as f:
            return json.load(f).get('szerepek', [])
    except (OSError, ValueError):
        return []


def szerep_sor(szerep, szerepek):
    """A `modell_szerepek.json` sora a tábla `szerep` mezőjére (kulcsszó-egyezés); None, ha nincs."""
    for sz in szerepek:
        if szerep.lower() in [k.lower() for k in sz.get('kulcsszavak', [])]:
            return sz
    return None


# ---------------------------------------------------------------------------
# Állapotszámítás
# ---------------------------------------------------------------------------
class Futtato:
    def __init__(self, gyoker, szal, offline=False, gh=None, ag=None):
        self.gyoker = gyoker
        self.szal = szal
        self.offline = offline
        self._gh = gh or (lambda n: gh_pr_allapot(n, gyoker))
        self._ag = ag or (lambda a: ag_van(a, gyoker))
        self.figyelmeztetesek = []
        if offline:
            self.figyelmeztetesek.append('offline mód: a PR- és ágállapot ismeretlen, a lépések a táblai állapot szerint számítanak')
        self._pr_gyorsitotar = {}
        self._ag_gyorsitotar = {}
        self._allapot = {}
        sorok = tabla_olvas(gyoker)
        self.sorok = [s for s in sorok if s['szal'] == szal]
        if not self.sorok:
            raise TablaHiba('a(z) %s szálnak nincs sora a %s-ben' % (szal, TABLA))
        self.sor_szerint = {s['lepes']: s for s in self.sorok}

    # --- élő lekérdezések (egyszer lépésenként / PR-onként) ---
    def pr(self, szam):
        if self.offline:
            return None
        if szam not in self._pr_gyorsitotar:
            adat = self._gh(szam)
            if adat is None:
                self.figyelmeztetesek.append('a gh-hívás hibázott a PR #%s-nél: az állapota ismeretlen' % szam)
            self._pr_gyorsitotar[szam] = adat
        return self._pr_gyorsitotar[szam]

    def ag(self, nev):
        if self.offline:
            return None
        if nev not in self._ag_gyorsitotar:
            v = self._ag(nev)
            if v is None:
                self.figyelmeztetesek.append('az ág (%s) vizsgálata nem sikerült: az állapota ismeretlen' % nev)
            self._ag_gyorsitotar[nev] = v
        return self._ag_gyorsitotar[nev]

    # --- egy lépés állapota ---
    def allapot(self, lepes, verem=()):
        if lepes in self._allapot:
            return self._allapot[lepes]
        s = self.sor_szerint[lepes]
        ki = self._szamol(s, verem + (lepes,))
        self._allapot[lepes] = ki
        return ki

    def _szamol(self, s, verem):
        lepes = s['lepes']

        def ered(kod, szoveg, reszlet=''):
            return {'kod': kod, 'szoveg': szoveg, 'reszlet': reszlet}

        prs = PR_MINTA.findall(s['hivatkozas'])
        if s['allapot'] == 'kesz':
            return ered('kesz', 'kész', ', '.join('PR #%s' % n for n in prs) or 'tábla')
        if s['allapot'] == 'elvetve':
            return ered('elvetve', 'elvetve', 'tábla')
        # 2. PR-ek
        if prs:
            adatok = [(n, self.pr(n)) for n in prs]
            if all(a is not None for _, a in adatok):
                if all(a.get('state') == 'MERGED' for _, a in adatok):
                    r = ', '.join('PR #%s MERGED' % n for n, _ in adatok)
                    return ered('kesz', 'kész (élő: %s)' % r, r)
                nyitott = [n for n, a in adatok if a.get('state') == 'OPEN']
                if nyitott:
                    r = ', '.join('PR #%s' % n for n in nyitott)
                    return ered('fut', 'fut (%s)' % r, r)
                lezart = [n for n, a in adatok if a.get('state') == 'CLOSED']
                if lezart:
                    r = ', '.join('PR #%s lezárva merge nélkül' % n for n in lezart)
                    return ered('var', 'vár (%s)' % r, r)
        # 3. ág (csak ha nincs PR)
        if not prs:
            m = AG_MINTA.search(s['hivatkozas'])
            if m:
                nev = m.group(1).rstrip('.')
                if self.ag(nev):
                    return ered('fut', 'fut (ág %s)' % nev, 'ág %s' % nev)
        # 4. függés
        hianyzo = []
        for f in [x.strip() for x in s['fugg'].split(',') if x.strip()]:
            if f in verem or f not in self.sor_szerint:
                hianyzo.append(f)   # kör vagy nem létező: nem teljesült (az E45 HIBA)
            elif self.allapot(f, verem)['kod'] != 'kesz':
                hianyzo.append(f)
        if hianyzo:
            return ered('var', 'vár (%s)' % ', '.join(hianyzo), ', '.join(hianyzo))
        if s['szerep'] == 'szerkesztő':
            return ered('szerkeszto', 'szerkesztői döntésre vár')
        return ered('szabad', 'szabad')

    def szamol_mind(self):
        """Minden lépés állapota előre (a gh/git-figyelmeztetések a kimenet elejére kerülnek)."""
        for s in self.sorok:
            self.allapot(s['lepes'])

    # --- nézetek ---
    def lathato(self, mind=False):
        return [s for s in self.sorok if mind or s['szerep']]

    def fugg_szoveg(self, s):
        elemek = []
        for f in [x.strip() for x in s['fugg'].split(',') if x.strip()]:
            if f in self.sor_szerint:
                a = self.allapot(f)
                elemek.append('%s %s (%s)' % (f, 'kész' if a['kod'] == 'kesz' else a['szoveg'], _tisztit(a['reszlet'])) if a['reszlet']
                              else '%s %s' % (f, a['szoveg']))
            else:
                elemek.append('%s (nem létező)' % f)
        return ', '.join(elemek) or 'semmi'

    def utkozik_szoveg(self, s):
        m = CSOPORT_MINTA.search(s['kesz_merce'])
        if not m:
            return 'nem'
        csoport = m.group(1)
        elemek = []
        for t in self.sorok:
            if t is s or t['lepes'] == s['lepes']:
                continue
            tm = CSOPORT_MINTA.search(t['kesz_merce'])
            if not tm or tm.group(1) != csoport:
                continue
            a = self.allapot(t['lepes'])
            if a['kod'] in ('kesz', 'elvetve'):
                continue
            nev = {'fut': 'fut', 'var': 'vár', 'szabad': 'szabad', 'szerkeszto': 'szerkesztői döntésre vár'}[a['kod']]
            elemek.append('%s (%s%s)' % (t['lepes'], nev, ', ' + _tisztit(a['reszlet']) if a['kod'] == 'fut' and a['reszlet'] else ''))
        return '%s-csoport: %s' % (csoport, ', '.join(elemek)) if elemek else 'nem'


def _tisztit(szoveg):
    """A Függés-sor tag-regexei miatt: nincs benne `;`, `<`, `>`."""
    return szoveg.replace(';', ',').replace('<', '').replace('>', '')


def elso_mondat(szoveg, max_hossz=80):
    m = re.search(r'[.!?](\s|$)', szoveg)
    s = szoveg[:m.start() + 1] if m else szoveg
    s = s.replace('|', '/')
    return s if len(s) <= max_hossz else s[:max_hossz - 1].rstrip() + '…'


# ---------------------------------------------------------------------------
# Indító mezők
# ---------------------------------------------------------------------------
def effort_szamol(s, szerep_sor_):
    effort = 'high' if 'C5-előkészítő' in s['kesz_merce'] else 'medium'
    minimum = (szerep_sor_ or {}).get('effort_min')
    if minimum in EFFORT_SORREND and EFFORT_SORREND.index(minimum) > EFFORT_SORREND.index(effort):
        effort = minimum
    return effort


def indito_mezok(f, s, szerepek, cimzett, most):
    """A start_session mezői szótárban (orkesztrátor/szerkesztő szerepre nincs: azokat a hívó külön kezeli)."""
    szal, lepes, szerep = s['szal'], s['lepes'], s['szerep']
    konst = SZALAK[szal]
    sz = szerep_sor(szerep, szerepek)
    csalad = (sz or {}).get('ajanlott', ['opus'])[0]
    model = MODELL_NEVEK.get(csalad, csalad)
    effort = effort_szamol(s, sz)
    cim = '%s (%s %s) · indult %s' % (szerep[:1].upper() + szerep[1:], szal, lepes, most.strftime('%Y-%m-%d %H:%M'))
    m = AG_MINTA.search(s['hivatkozas'])
    if m:
        nev = m.group(1).rstrip('.')
        munkafa = 'meglévő ág %s; a worktree-t a git worktree list mutatja; a fő munkafában nem szerkesztesz.' % nev
    else:
        slug = 'f%s-%s' % (szal, lepes.lower())
        munkafa = ('új worktree a D: alatt, origin/main-ről: git worktree add -b claude/%s "D:\\Claude\\Bible-Study\\%s" origin/main; '
                   'a fő munkafában nem szerkesztesz.' % (slug, slug))
    lapgen = 'igen' if LAPGEN_MINTA.search(s['kesz_merce']) else 'nem'
    leiras = s['leiras'] if s['leiras'][-1:] in '.!?…' else s['leiras'] + '.'
    sorok = [
        'alap: %s; a lépés: %s %s (%s).' % (konst['idezet'], szal, lepes, TABLA),
        'Szerep: %s, kért modell %s — első lépés a CLAUDE.md modell-ellenőrzése.' % (szerep, model),
        'Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: %s. Az üzenet alakja: MUNKAMENET.md „Alágens-brief, visszajelzés és üzenet az '
        'orkesztrátornak”; a tartalmi kérdés az indítóé.' % cimzett,
        'Munkafa: %s' % munkafa,
        'Függés: %s %s (%s); main-en kell: %s; lapot generál: %s; ütközik: %s.' % (szal, lepes, TABLA, f.fugg_szoveg(s), lapgen, f.utkozik_szoveg(s)),
        'Feladat: %s Kész-mérce: %s. Bemenet és részletek: %s, „%s” pont.' % (leiras, s['kesz_merce'].rstrip('.'), konst['terv'], lepes),
        'Menet: a kódolás alágensben, kifejezett model: sonnet; független ellenőr Opus (fuggetlen-ellenor, model: opus) a base..head diffre; '
        'ELTÉRÉS-nél javítókör, utána újraellenőrzés a különbségre; a körkorlát az /elteres K-szabálya.',
    ]
    if 'hibaokok' in s['kesz_merce']:
        sorok.append('Az okhoz tartozó adat/hibaokok.tsv sor (előtte/utána szám, számláló, proveniencia) a PR utolsó commitjában.')
    if lapgen == 'igen':
        sorok.append('Lapgen-futás csak a VPS-en (biblialex-vps), a gépsoron át (gepsor.py futtat --kizarolagos); a helyi gépen nem.')
    sorok += [
        'Merge nem a tiéd: zöld CI és RENDBEN után KÉSZ az indítónak, a PR-ral.',
        'Kontextus: a küszöbnél (600 ezer / kisebb ablak 80%-a) handoff a repóba, az utódot az indító indítja.',
        'Megállás: a terv tartalmának bármely változtatása (lépés, sorrend, függés, kész-mérce) a szerkesztőé — eltérést nem javítasz, hanem '
        'jelzed; hatókörbővítés; tartalmi döntés; kiadott lap (C5).',
    ]
    futo = [t['lepes'] for t in f.sorok if f.allapot(t['lepes'])['kod'] == 'fut']
    background = ('A %s-es kiadási terv lépése (D40). Futó lépések most: %s. Állapot: python eszkozok/terv_futtat.py allapot %s.'
                  % (szal, ', '.join(futo) or 'nincs', szal))
    return {'title': cim, 'model': model, 'effort': effort, 'context': 'fresh', 'use_worktree': False,
            'prompt': '\n'.join(sorok), 'background': background}


# ---------------------------------------------------------------------------
# Kimenet
# ---------------------------------------------------------------------------
def lepes_rekord(f, s):
    a = f.allapot(s['lepes'])
    return {'lepes': s['lepes'], 'allapot': a['kod'], 'allapot_szoveg': a['szoveg'], 'szerep': s['szerep'],
            'sorrend': s['sorrend'], 'leiras': s['leiras'], 'fugg': s['fugg'], 'kesz_merce': s['kesz_merce']}


def allapot_kimenet(f, mind, most, hash_):
    ki = []
    if f.figyelmeztetesek:
        ki.append('FIGYELMEZTETÉS: ' + '; '.join(dict.fromkeys(f.figyelmeztetesek)))
    ki.append('Szál: %s · %s · origin/main %s' % (f.szal, most.strftime('%Y-%m-%d %H:%M'), hash_ or 'ismeretlen'))
    lathato = f.lathato(mind)

    def tabla(sorok):
        t = ['| lépés | állapot | szerep | leírás |', '|---|---|---|---|']
        for s in sorok:
            t.append('| %s | %s | %s | %s |' % (s['lepes'], f.allapot(s['lepes'])['szoveg'], s['szerep'] or '—', elso_mondat(s['leiras'])))
        return t

    fo = [s for s in lathato if s['sorrend'] != 'kiadas_utan']
    utan = [s for s in lathato if s['sorrend'] == 'kiadas_utan']
    ki.append('')
    ki += tabla(fo)
    if utan:
        ki += ['', 'Kiadás után', ''] + tabla(utan)
    szamok = {}
    for s in lathato:
        k = f.allapot(s['lepes'])['szoveg'].split(' (')[0]
        szamok[k] = szamok.get(k, 0) + 1
    ki += ['', 'Összesen: %s' % ', '.join('%s: %d' % kv for kv in sorted(szamok.items()))]
    return '\n'.join(ki)


def szabad_kimenet(f, cimzett, most, hash_):
    ki = []
    if f.figyelmeztetesek:
        ki.append('FIGYELMEZTETÉS: ' + '; '.join(dict.fromkeys(f.figyelmeztetesek)))
    ki.append('Szál: %s · %s · origin/main %s' % (f.szal, most.strftime('%Y-%m-%d %H:%M'), hash_ or 'ismeretlen'))
    szerepek = szerepek_olvas(f.gyoker)
    szabad = [s for s in f.lathato() if f.allapot(s['lepes'])['kod'] in ('szabad', 'szerkeszto')]
    if not szabad:
        ki.append('')
        ki.append('Nincs szabad lépés.')
        futo = [s['lepes'] for s in f.lathato() if f.allapot(s['lepes'])['kod'] == 'fut']
        ki.append('Futó lépések: %s.' % (', '.join(futo) or 'nincs'))
        return '\n'.join(ki), []
    mezok = []
    for s in szabad:
        ki.append('')
        ki.append('### %s %s' % (s['szal'], s['lepes']))
        if s['szerep'] == 'szerkesztő':
            ki.append('A szerkesztő elé: %s — kész-mérce: %s' % (s['leiras'], s['kesz_merce']))
            mezok.append({'lepes': s['lepes'], 'szerep': 'szerkesztő', 'mezok': None})
        elif s['szerep'] == 'orkesztrátor':
            ki.append('Az orkesztrátor saját lépése: %s — kész-mérce: %s' % (s['leiras'], s['kesz_merce']))
            mezok.append({'lepes': s['lepes'], 'szerep': 'orkesztrátor', 'mezok': None})
        else:
            m = indito_mezok(f, s, szerepek, cimzett, most)
            mezok.append({'lepes': s['lepes'], 'szerep': s['szerep'], 'mezok': m})
            for kulcs in ('title', 'model', 'effort', 'context', 'use_worktree', 'prompt', 'background'):
                ertek = m[kulcs]
                ki.append('`%s`:' % kulcs)
                ki.append('```')
                ki.append(str(ertek).lower() if isinstance(ertek, bool) else str(ertek))
                ki.append('```')
    return '\n'.join(ki), mezok


def main(argv=None):
    ap = argparse.ArgumentParser(description='Az adat/terv_lepesek.tsv feladatgráfjának futtatója')
    ap.add_argument('parancs', choices=('allapot', 'szabad'))
    ap.add_argument('szal', nargs='?', default=None,
                    help='a szál; elhagyva az egyetlen szál, amelynek van nem kész, nem elvetett, szerepes sora')
    ap.add_argument('--cimzett', default=None, help='a session-id, ahová a KÉRDÉS/ÁLLAPOT/KÉSZ megy (szabad)')
    ap.add_argument('--offline', action='store_true', help='nem hív gh-t és git-et')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--mind', action='store_true', help='az üres szerepű (régi) sorok is látszanak (csak allapot)')
    ap.add_argument('--gyoker', default=GYOKER, help=argparse.SUPPRESS)
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0
    if a.szal is None:
        try:
            jeloltek = nyitott_szalak(a.gyoker)
        except TablaHiba as e:
            print('Hibás tábla: %s' % e, file=sys.stderr)
            return 2
        if not jeloltek:
            print('Nincs nyitott, szerepes lépésű szál.')
            return 0
        if len(jeloltek) > 1:
            print('Válassz szálat: %s' % ', '.join(jeloltek), file=sys.stderr)
            return 2
        a.szal = jeloltek[0]
    if a.szal not in SZALAK:
        print('Ismeretlen szál: %s (ismert: %s)' % (a.szal, ', '.join(sorted(SZALAK))), file=sys.stderr)
        return 2
    try:
        f = Futtato(a.gyoker, a.szal, offline=a.offline)
    except TablaHiba as e:
        print('Hibás tábla: %s' % e, file=sys.stderr)
        return 2
    f.szamol_mind()
    most = datetime.datetime.now()
    hash_ = None if a.offline else main_hash(a.gyoker)
    cimzett = a.cimzett
    if a.parancs == 'szabad' and not cimzett:
        cimzett = '<CÍMZETT>'
        f.figyelmeztetesek.append('nincs --cimzett: a Címzett sorban a <CÍMZETT> helyőrző áll')
    if a.parancs == 'allapot':
        if a.json:
            print(json.dumps({'szal': a.szal, 'ido': most.isoformat(timespec='minutes'), 'main': hash_, 'figyelmeztetesek': f.figyelmeztetesek,
                              'lepesek': [lepes_rekord(f, s) for s in f.lathato(a.mind)]}, ensure_ascii=False, indent=1))
        else:
            print(allapot_kimenet(f, a.mind, most, hash_))
    else:
        szoveg, mezok = szabad_kimenet(f, cimzett, most, hash_)
        if a.json:
            print(json.dumps({'szal': a.szal, 'ido': most.isoformat(timespec='minutes'), 'main': hash_, 'figyelmeztetesek': f.figyelmeztetesek,
                              'szabad': mezok}, ensure_ascii=False, indent=1))
        else:
            print(szoveg)
    return 0


if __name__ == '__main__':
    sys.exit(main())
