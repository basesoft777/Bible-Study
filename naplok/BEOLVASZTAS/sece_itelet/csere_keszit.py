#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Csere-TSV a KI22.3 kétszer igazolt SECE-HEBER-BETUCSERE ítéleteiből a közös beolvasztónak (F241 KI23.11).

Bemenet: `naplok/JELOLT_ITELET/sece_itelet.tsv` azon kulcsai, ahol minden kéz sora `hiba`, és a `javaslat` azonos.
Az új alak írásmódját a tanú-token héber Strongjának SECE_H címszava adja; ha az a javaslattal nem egyezik, a sor
kimarad, és a jelentés mindkét alakot megnevezi. Tanúhiányos és kétszer álló elem is kimarad, név szerint.
Adatot nem ír; csak a `--ki` és a `--jelentes` fájlt. A segédfüggvények a `../sece/csere_keszit.py`-ból jönnek.

    python naplok/BEOLVASZTAS/sece_itelet/csere_keszit.py --ki UT.tsv [--jelentes UT.tsv] [--ts ISO]
        [--tovabbi FAJL] [--csak-tovabbi] [--sin] [--kezi FAJL] [--kihagy FAJL]
    python naplok/BEOLVASZTAS/sece_itelet/csere_keszit.py --atvizsgal NAPLO --jelentes UT.tsv

`--tovabbi`: soronként `strong<TAB>forras_alak<TAB>javitott_alak<TAB>igazolas` (a 4. mező az `indok` eleje).
`--kihagy`: soronként `strong<TAB>forras_alak<TAB>indok`; a sor kimarad, a jelentésben `nyitott`. A bemeneti fájlokban
`#` kezdetű sor megengedett. `--atvizsgal`: egy beolvasztási napló élő cseréinek `regi` alakjára futtatott keresés,
csere-TSV nélkül. `--sin`: a KI23.2-ben bontott sin/shin-pontos
betűvel bevitt elemek egybeírt kódpontra igazítása, a `sece` napló élő sorainak tanúival. `--kezi`: soronként
`strong<TAB>forras_alak<TAB>ki<TAB>dátum<TAB>miért`; a sor regi_proba mezője `nem_eldontheto` kézi ítélettel.
`TARTALEK` és `CSAK_ELSO`: név szerinti kivételek (lent).
"""
import argparse
import datetime
import importlib.util
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('sece_csere', os.path.join(ITT, os.pardir, 'sece', 'csere_keszit.py'))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)
B, LXJ, GYOKER = S.B, S.LXJ, S.GYOKER
KONK = os.path.join(GYOKER, 'konkordancia')

ITELET = 'naplok/JELOLT_ITELET/sece_itelet.tsv'
NAPLO = 'naplok/BEOLVASZTAS/sece/naplo.tsv'
SECE_H = 'konkordancia/SECE_H_teljes.tsv'
OK_ID = 'SECE-HEBER-BETUCSERE'
VART = 40
SIN_STRONGOK = 'G0161 G0163 G0447 G0994 G1282 G2062 G2380 G2896 G2933 G2983 G3727 G4907'.split()
# Tartalék tanúút, ha a szokásos nincs meg: kizárólag az ítélet megnevezett `tanu_hely` tokenjére.
# 'gorog_lxx': TAHOT héber szó + a Macula görög szóalakja (LXX_OS-sel igazolva); 'tahot_strong': TAHOT Strong-szám és
# ragozott alak + a Macula görög Strongja (a TAHOT szótöve eltér a javított alaktól).
TARTALEK = {'G3182': ('gorog_lxx', 'o240310140012'), 'G3708': ('gorog_lxx', 'o230400050012'),
            'G2513': ('tahot_strong', 'o140090150111')}
# Kétszer álló régi elemből csak az első cserélhető (KI23.2 G2309/G3474 mintája); minden más kétszer álló kimarad.
CSAK_ELSO = {('G3568', 'עָטָה')}
OSZLOPOK = S.OSZLOPOK[:-1] + ['regi_proba', S.OSZLOPOK[-1]]
JEL_OSZLOPOK = ['strong', 'forras_alak', 'javitott_alak', 'uj_alak', 'allapot', 'megjegyzes', 'tanuhely', 'itelet_token',
                'kettozes', 'kozos_versek', 'gyanus_versek']
ATV_OSZLOPOK = ['azon', 'strong', 'regi', 'uj', 'kozos_versek', 'gyanus_versek', 'nulla_elofordulas']
# Görög igekötők: közös tő csak az igekötőn TÚL számít (különben minden κατα-/προσ- szó rokonnak látszana).
IGEKOTOK = 'προσ προ ανα αντι απο δια εισ εκ εξ εν επι κατα μετα παρα περι συν συγ συμ υπερ υπο'.split()
TO_HOSSZ = 4


def beolvas_itelet():
    """[{strong, forras_alak, javitott_alak, xml}] a minden kéz szerint egyezően hibás kulcsokra."""
    d = {}
    for r in S.tsv(ITELET):
        if r['ok_id'] == OK_ID:
            d.setdefault((r['kulcs'], r['forras_alak']), []).append(r)
    ki = []
    for (kulcs, forras), v in d.items():
        if all(x['itelet'] == 'hiba' for x in v) and len({x['javaslat'] for x in v}) == 1:
            ki.append({'strong': kulcs.split()[0], 'forras_alak': forras, 'javitott_alak': v[0]['javaslat'],
                       'xml': {x['tanu_hely'] for x in v if x['tanu_hely']}})
    if len(ki) != VART:
        raise SystemExit('HIBA: %d kétszer igazolt kulcs a várt %d helyett' % (len(ki), VART))
    return ki


def sorok_be(ut, oszlopok):
    """A bemeneti TSV sorai `split('\\t')`-tel; üres és `#` kezdetű sor bárhol megengedett. Hibás sorra megáll."""
    ki = []
    with open(ut, encoding='utf-8-sig', newline='') as f:
        for x in f.read().split('\n'):
            x = x.rstrip('\r')
            if not x.strip() or x.startswith('#'):
                continue
            m = x.split('\t')
            if len(m) != len(oszlopok) or not all(y.strip() for y in m):
                raise SystemExit('HIBA: %s: a sor nem %s: %r' % (ut, '<TAB>'.join(oszlopok), x))
            ki.append(m)
    return ki


def beolvas_tovabbi(ut):
    ki = [{'strong': g, 'forras_alak': regi, 'javitott_alak': uj, 'xml': set(), 'kezek': kezek}
          for g, regi, uj, kezek in sorok_be(ut, ('strong', 'forras_alak', 'javitott_alak', 'igazolas'))]
    if not ki:
        raise SystemExit('HIBA: a --tovabbi fájl üres: %s' % ut)
    return ki


def beolvas_kihagy(ut):
    """{(strong, forras_alak): indok}."""
    ki = {}
    for g, regi, indok in sorok_be(ut, ('strong', 'forras_alak', 'indok')):
        if (g, regi) in ki:
            raise SystemExit('HIBA: a --kihagy kétszer nevezi meg: %s %s' % (g, regi))
        ki[g, regi] = indok
    return ki


def kihagy_maradek(kihagy, hasznalt):
    if set(kihagy) - hasznalt:
        raise SystemExit('HIBA: a --kihagy sora nincs a listán: %s' % ', '.join(
            '%s %s' % k for k in sorted(set(kihagy) - hasznalt)))


def elemek(cella):
    m = re.search(r'Hebrew:(.*?)Derivation:', cella)
    return [x.strip() for x in m.group(1).split(',')] if m else []


def cimszo(sece_h, strong):
    """A SECE_H címszava(i) a `[Heb]`/`[Arc]`/`[pn]` jelölő után, vagy ''."""
    m = re.search(r'\[(?:Heb|Arc|pn)\]\s+(.+?)\s+(?:ETCBC|OSHL|TWOT|GK|Greek|Derivation|Strong|KJV)\b', sece_h.get(strong, ''))
    return m.group(1).strip() if m else ''


def mas_strongu(sorok, tokenek):
    """Az ítélet `tanu_hely` tokenjei, ahol a TAHOT ugyanazt a szót (betű és pontozás) más Strong alatt hozza: a token
    a TAHOT Strongjával, a Macula sajátja a `macula_strong` mezőben."""
    ids = set().union(*(r['xml'] for r in sorok))
    jel = [x for x in tokenek if x[0]['xml_id'] in ids and x[0].get('karoli')]
    versek = {v for x in jel for v in x[0]['karoli'].split(';')}
    tahot = {}
    for t in S.tsv(S.TAHOT):
        if t['Igehely'] in versek:
            tahot.setdefault(t['Igehely'], []).append(t)
    ki = []
    for r, g, javitva in jel:
        for v in r['karoli'].split(';'):
            for t in tahot.get(v, ()):
                if t['Strong-szám'] != r['strong'] and S.alap_alak(t['Ragozott alak']) == S.alap_alak(r['szo']):
                    ki.append((dict(r, strong=t['Strong-szám'], macula_strong=r['strong'] or '-'), g, javitva))
    return ki


def parositas(sorok, tokenek):
    """A minta `jeloltek`-je: először az ítélet `tanu_hely` tokenjeivel, a maradékra az összes tokennel."""
    eredeti = LXJ.macula_tokenek
    ids = set().union(*(r['xml'] for r in sorok))
    try:
        LXJ.macula_tokenek = lambda konk, jt: (x for x in tokenek if x[0]['xml_id'] in ids)
        par = S.jeloltek(sorok)
        jo = {k: v for k, v in par.items() if max(v['szintek']) < 2}
        LXJ.macula_tokenek = lambda konk, jt: iter(tokenek)
        maradek = [r for r in sorok if (r['strong'], r['forras_alak']) not in jo]
        if maradek:
            jo.update(S.jeloltek(maradek))
        maradek = [r for r in sorok if (r['strong'], r['forras_alak']) not in jo]
        if maradek:
            mas = mas_strongu(maradek, tokenek)
            LXJ.macula_tokenek = lambda konk, jt: iter(mas)
            jo.update(S.jeloltek(maradek))
    finally:
        LXJ.macula_tokenek = eredeti
    return jo


def tartalek(r, tokenek, lxx):
    """A `TARTALEK` szerinti tanúpár a `jeloltek` alakjában, vagy None."""
    mod, xml = TARTALEK.get(r['strong'], (None, None))
    if not mod or xml not in r['xml']:
        return None
    g, uj = r['strong'], r['javitott_alak']
    for m, gg, javitva in tokenek:
        if m['xml_id'] != xml:
            continue
        for vers in m['karoli'].split(';'):
            for t in S.tsv(S.TAHOT):
                if t['Igehely'] != vers or t['Strong-szám'] != m['strong'] or \
                        S.alap_alak(t['Ragozott alak']) != S.alap_alak(m['szo']):
                    continue
                p = {'m': m, 't': t, 'mvers': vers, 'tvers': vers, 'lxx': None, 'szintek': (0, 0), 'tartalek': mod}
                if mod == 'gorog_lxx':
                    tt = S.szint(uj, t['Szótő'], t['Ragozott alak'])
                    alak = m['gorog_lxx']
                    strongok = {s for s, _l in lxx.get(vers, {}).get(LXJ.alak_norm(alak), ())}
                    if not tt or tt[0] == 2 or 'G%04d' % int(g[1:]) not in strongok:
                        continue
                    p['tanuk'] = [('TAHOT', vers, tt[2]), ('MACULA_HEBER', vers, alak)]
                    p['indok'] = (' Tartalék tanúút: a Macula görög Strongja %s; a görög szóalak (%s) az LXX_OS-ben '
                                  'ugyanebben a versben %s alatt áll.' % (gg or 'üres', alak, g))
                else:
                    if javitva or g not in gg.split('+'):
                        continue
                    p['tanuk'] = [('TAHOT', vers, t['Strong-szám']), ('TAHOT', vers, t['Ragozott alak']),
                                  ('MACULA_HEBER', vers, g)]
                    p['indok'] = (' Tartalék tanúút: a TAHOT szótöve %s, nem %s; a TAHOT a Strong-számmal (%s) és a '
                                  'ragozott alakkal tanú.' % (t['Szótő'], uj, t['Strong-szám']))
                return p
    return None


def rokon_gorog(szo, lemmak):
    """Igaz, ha a (normalizált) görög szó valamelyik lemmával azonos, vagy az igekötőn túl legalább `TO_HOSSZ` betűs
    közös kezdetük van."""
    for lem in lemmak:
        if szo == lem:
            return True
        ik = next((i for i in IGEKOTOK if lem.startswith(i)), '')
        n = len(ik) + TO_HOSSZ
        if ik:                          # rövid lemma (καταρα): ne érje be magával az igekötővel
            n = min(n, max(len(ik) + 2, len(lem) - 1))
        if len(lem) >= n and szo.startswith(lem[:n]):
            return True
    return False


class Kozos:
    """Azok a versek, ahol a görög szó és a régi héber alak (Macula vagy TAHOT) is áll.

    `biztos`: a görög szó Strong-számmal áll ott (vagy a hely a sor saját tanúhelye), és a régi alak pontozással
    egyezik. `gyanus` (csak jelzés): a görög szó Strong nélküli LXX_OS-alakja rokon, vagy a régi alak a saját
    pontozásával sehol nem áll, ezért csak mássalhangzóban kereshető."""

    def __init__(self, tokenek):
        self.jegyzek = B.Jegyzek.betolt(GYOKER)
        lxx = self.lxx = LXJ.lxx_os_index(KONK)[0]
        self.parok, self.g_versek, self.g_lemmak = {}, {}, {}
        egesz = {}
        self.alakok = set()
        for r, gg, _j in tokenek:
            self.alakok.update(B._heber_szavak(r['szo']), B._heber_szavak(r['lemma']))
            egesz[r['ref']] = egesz.get(r['ref'], '') + r['szo']
            for gs in filter(None, gg.split('+')):
                for v in r['karoli'].split(';'):
                    if v:
                        self.parok.setdefault((gs, v), []).append(
                            '%s %s (%s)' % (r['szo'], r['strong'] or '-', r['ref']))
                        self.g_versek.setdefault(gs, set()).add(v)
        for x in egesz.values():
            self.alakok.update(B._heber_szavak(x))
        for t in S.tsv(S.TAHOT):
            self.alakok.update(B._heber_szavak(t['Ragozott alak']), B._heber_szavak(t['Szótő']))
        self.strongtalan = {}
        for v, alakok in lxx.items():
            for alak, c in alakok.items():
                for gs, lem in c:
                    if gs:
                        self.g_versek.setdefault(gs, set()).add(v)
                        self.g_lemmak.setdefault(gs, set()).add(LXJ.alak_norm(lem))
                    else:
                        self.strongtalan.setdefault((alak, lem), set()).add(v)
        for gs, szt in LXJ.strong_szotar(KONK).items():
            self.g_lemmak.setdefault(gs, set()).update(LXJ.alak_norm(x) for x in szt.split(','))
        self._gyanus = {}

    def gyanus_gorog(self, gs):
        """{vers: {'szóalak (LXX-lemma)'}} a Strong nélküli, rokon LXX_OS-szavakra."""
        if gs not in self._gyanus:
            lemmak = {x for x in self.g_lemmak.get(gs, ()) if x}
            ki = {}
            for (alak, lem), versek in self.strongtalan.items():
                if rokon_gorog(alak, lemmak) or rokon_gorog(LXJ.alak_norm(lem), lemmak):
                    for v in versek:
                        ki.setdefault(v, set()).add('%s (%s)' % (alak, lem or '-'))
            self._gyanus[gs] = ki
        return self._gyanus[gs]

    def nincs_pontos(self, regi):
        """Igaz, ha az egy szóból álló régi alak a saját pontozásával sem a TAHOT-ban, sem a Maculában nem áll."""
        szavak = B._heber_szavak(regi)
        return len(szavak) == 1 and szavak[0] not in self.alakok

    def versek(self, g, regi, sajat):
        """(biztos, gyanús): mindkettő [(vers, leírás)]."""
        gs = 'G%04d' % int(g[1:])
        sajat = set(sajat)
        erosek = self.g_versek.get(gs, set()) | sajat
        rokon = self.gyanus_gorog(gs)
        gyengek = set(rokon) - erosek
        nincs = self.nincs_pontos(regi)
        keresett = B._massalhangzok(regi) if nincs else regi
        biztos, gyanus = [], []
        for v in sorted(erosek | gyengek):
            t = B.regi_alak_helyen(keresett, v, self.jegyzek)
            if not (t and t[0]):
                continue
            jelek = []
            if v in sajat:
                jelek.append('saját tanúhely')
            if v in gyengek:
                jelek.append('Strong nélküli rokon görög szó: ' + ', '.join(sorted(rokon[v])))
            if nincs:
                jelek.append('csak mássalhangzós egyezés')
            leiras = '%s ~ %s' % (t[1].split(': ', 1)[-1], ' + '.join(self.parok.get((gs, v), [])) or 'nincs Macula-pár')
            if jelek:
                leiras += ' [%s]' % '; '.join(jelek)
            (gyanus if v in gyengek or nincs else biztos).append((v, leiras))
        return biztos, gyanus


def atvizsgal(naplo_ut):
    """A napló élő `csere` sorainak `regi` alakjára futtatott keresés; [sor] az `ATV_OSZLOPOK` szerint."""
    naplo = S.tsv(naplo_ut)
    vissza = {r['vonatkozik'] for r in naplo if r['fajta'] == 'visszavonas'}
    kozos = Kozos(list(LXJ.macula_tokenek(KONK, LXJ.javitasok(GYOKER))))
    ki = []
    for r in naplo:
        g = next((v for v in B.kulcs_bont(r['kulcs']).values() if re.fullmatch(r'G\d+', v)), None)
        if r['fajta'] != 'csere' or r['azon'] in vissza or not g:
            continue
        sajat = [h for nev, h, _i, _q in B.tanu_bont(r['tanuk']) or () if nev in B.HEBER_TANUK]
        k, gyanus = kozos.versek(g, r['regi'], sajat)
        ki.append([r['azon'], g, r['regi'], r['uj'], '; '.join('%s: %s' % x for x in k),
                   '; '.join('%s: %s' % x for x in gyanus),
                   'pontozással sehol nem áll' if kozos.nincs_pontos(r['regi']) else ''])
    return ki


def ir(ut, fej, adat):
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write(''.join('\t'.join(x) + '\n' for x in [fej] + adat))


def csere_sor(g, elof, regi, uj, tanuk, indok, prov, proba, hash_):
    return [S.SECE, 'Strong_padded=' + g, 'Teljes_szocikk', elof, regi, uj, OK_ID, tanuk, indok, prov, proba, hash_]


def beolvas_kezi(ut):
    """{(strong, forras_alak): a `kezi: …` mező}."""
    ki = {}
    for m in sorok_be(ut, ('strong', 'forras_alak', 'ki', 'dátum', 'miért')):
        if any('|' in y or '::' in y for y in m[2:]):
            raise SystemExit('HIBA: a --kezi mezőiben nem állhat | és ::: %s %s' % (m[0], m[1]))
        if (m[0], m[1]) in ki:
            raise SystemExit('HIBA: a --kezi kétszer nevezi meg: %s %s' % (m[0], m[1]))
        kezi = 'kezi: %s | %s | %s' % tuple(m[2:])
        if B.kezi_itelet_baj(kezi):
            raise SystemExit('HIBA: %s %s: %s' % (m[0], m[1], B.kezi_itelet_baj(kezi)))
        ki[m[0], m[1]] = kezi
    return ki


def proba_mezo(helyek, kezi):
    h = '; '.join(helyek)
    return 'nem_eldontheto::%s::gepi::%s' % (h, kezi) if kezi else 'hibas::%s::gepi' % h


def kezi_maradek(kezi, hasznalt):
    if set(kezi) - hasznalt:
        raise SystemExit('HIBA: a --kezi sora nincs a csere-listán: %s' % ', '.join(
            '%s %s' % k for k in sorted(set(kezi) - hasznalt)))


def itelet_mod(sorok, ts, kezi, kihagy):
    jt = LXJ.javitasok(GYOKER)
    tokenek = list(LXJ.macula_tokenek(KONK, jt))
    cache, eredeti_tsv = {}, S.tsv
    S.tsv = lambda rel: cache[rel] if rel in cache else cache.setdefault(rel, eredeti_tsv(rel))
    par = parositas(sorok, tokenek)
    cellak = {x['Strong_padded']: x['Teljes_szocikk'] for x in S.tsv(S.SECE)}
    sece_h = {x['Strong_padded']: x['Teljes_szocikk'] for x in S.tsv(SECE_H)}
    token_id = {x[0]['xml_id']: x for x in tokenek}
    kozos = Kozos(tokenek)
    mai, ki, jel, hasznalt = {}, [], [], set()
    for r in sorok:
        g, regi, jav = r['strong'], r['forras_alak'], r['javitott_alak']
        tok = ['%s %s %s gorog=%s' % (i, token_id[i][0]['strong'] or '-', token_id[i][0]['szo'], token_id[i][1] or '-')
               for i in sorted(r['xml']) if i in token_id]
        sor = dict.fromkeys(JEL_OSZLOPOK, '')
        sor.update(strong=g, forras_alak=regi, javitott_alak=jav, itelet_token=' | '.join(tok), allapot='csere')
        jel.append(sor)
        if (g, regi) in kihagy:
            sor.update(allapot='nyitott', megjegyzes=kihagy[g, regi])
            continue
        cella = mai.get(g, cellak[g])
        darab = len(S.elem_pozicio(cella, regi))
        elso = darab == 2 and (g, regi) in CSAK_ELSO
        if darab != 1 and not elso:
            sor.update(allapot='ketszer_allo' if darab else 'nincs_elem', megjegyzes='%d listaelem' % darab)
            continue
        p = par.get((g, regi))
        if not p or max(p['szintek']) == 2 and g not in S.MASSALHANGZOS:
            p = tartalek(r, tokenek, kozos.lxx) or p
        if not p:
            sor['allapot'] = 'nincs_ket_tanu'
            continue
        m, t = p['m'], p['t']
        mstrong = m.get('macula_strong', m['strong'])
        megj = []
        if 'macula_strong' in m:
            megj.append('Macula %s, TAHOT %s ugyanarra a szóra' % (mstrong, m['strong']))
        if 'tartalek' in p:
            megj.append('tartalék tanúút: ' + p['tartalek'])
        if elso:
            megj.append('kétszer álló elem: csak az első cserélve, a MÁSODIK NYITOTT')
        sor['megjegyzes'] = '; '.join(megj)
        sor['tanuhely'] = '%s %s %s; TAHOT %s %s' % (m['ref'], mstrong, m['szo'], p['tvers'], t['Ragozott alak'])
        if max(p['szintek']) == 2 and g not in S.MASSALHANGZOS:
            sor.update(allapot='nincs_ket_tanu', megjegyzes='a tanúszó csak mássalhangzóban egyezik')
            continue
        h = m['strong'] if m['strong'].startswith('H') else 'H' + m['strong']
        h = 'H%04d' % int(re.sub(r'\D', '', h))
        cim = cimszo(sece_h, h)
        cim = next((c.strip() for c in cim.split(',') if B._heber_szavak(c) == B._heber_szavak(jav)), None) or cim
        if not cim or B._heber_szavak(cim) != B._heber_szavak(jav):
            sor.update(allapot='irasmod_elter', megjegyzes='javaslat %s / SECE_H %s címszó: %s' % (jav, h, cim or '-'))
            continue
        uj = sor['uj_alak'] = cim
        kettoz = [e for e in elemek(cella) if B._heber_szavak(e) == B._heber_szavak(uj)]
        if kettoz:
            sor['kettozes'] = 'az új alak már áll a listán: ' + ', '.join(kettoz)
        hely = S.elem_pozicio(cella, regi)[0]
        elof = B.elofordulasok(cella, regi)
        tanuk = p['tanuk'] if 'tartalek' in p else [
            ('MACULA_HEBER', p['mvers'], p['midezet']), ('TAHOT', p['tvers'], p['tidezet']),
            ('MACULA_HEBER', p['mvers'], g)]
        if p['lxx']:
            tanuk.append(('LXX_PAROK', p['tvers'], p['lxx']))
        k, gyanus = kozos.versek(g, regi, [p['mvers'], p['tvers']])
        sor['kozos_versek'] = '; '.join('%s: %s' % x for x in k)
        sor['gyanus_versek'] = '; '.join('%s: %s' % x for x in gyanus)
        if kozos.nincs_pontos(regi):
            sor['megjegyzes'] = '; '.join(filter(None, [
                sor['megjegyzes'], 'a régi alak pontozással sehol nem áll: mássalhangzós keresés']))
        if (g, regi) in kezi:
            if not (k or gyanus):
                raise SystemExit('HIBA: --kezi olyan sorra, amelynél nincs közös vagy gyanús vers: %s %s' % (g, regi))
            hasznalt.add((g, regi))
        proba = proba_mezo(list(dict.fromkeys(v for v, _ in k + gyanus)) or [p['tvers']], kezi.get((g, regi)))
        indok = r.get('kezek', 'KI22.3 két kéz: hiba.') + ' Macula %s: %s %s; TAHOT %s: %s; a %s görög szónál álló %s elem helyett %s.' % (
            m['ref'], mstrong, m['szo'], p['tvers'], t['Ragozott alak'], g, regi, uj)
        indok += p.get('indok', '')
        if elso:
            indok += ' Az elem kétszer áll: csak az első cserélve, a második nyitott.'
        if 'macula_strong' in m:
            indok += ' A TAHOT a szót %s alatt hozza.' % m['strong']
        prov = 'scope=%s %s | forras=konkordancia/Macula_heber_*.tsv (%s) × %s | ts=%s' % (g, p['tvers'], m['ref'],
                                                                                           S.TAHOT, ts)
        ki.append(csere_sor(g, '%d/%d' % (elof.index(hely) + 1, len(elof)), regi, uj,
                            ' ;; '.join('%s::%s::igazol::%s' % x for x in tanuk), indok, prov, proba,
                            B.cella_hash(cellak[g])))
        mai[g] = cella[:hely] + uj + cella[hely + len(regi):]
    kezi_maradek(kezi, hasznalt)
    kihagy_maradek(kihagy, {(x['strong'], x['forras_alak']) for x in jel})
    return ki, jel


def egybeirt(szo):
    """ש + jelek, köztük U+05C1/U+05C2 -> U+FB2A/U+FB2B + a többi jel."""
    def csere(m):
        jelek = m.group(1)
        for pont, betu in (('\u05c1', '\ufb2a'), ('\u05c2', '\ufb2b')):
            if pont in jelek:
                return betu + jelek.replace(pont, '')
        return m.group(0)
    return re.sub('\u05e9([\u0591-\u05c7]*)', csere, szo)


def sin_mod(ts, kezi, kihagy):
    cellak = {x['Strong_padded']: x['Teljes_szocikk'] for x in S.tsv(S.SECE)}
    naplo = S.tsv(NAPLO)
    vissza = {r['vonatkozik'] for r in naplo if r['fajta'] == 'visszavonas'}
    mai, ki, jel, hasznalt = {}, [], [], set()
    for r in naplo:
        g = r['kulcs'].split('=')[1]
        regi = r['uj']
        uj = egybeirt(regi)
        if r['fajta'] != 'csere' or r['azon'] in vissza or g not in SIN_STRONGOK or uj == regi:
            continue
        cella = mai.get(g, cellak[g])
        helyek = S.elem_pozicio(cella, regi)
        sor = dict.fromkeys(JEL_OSZLOPOK, '')
        sor.update(strong=g, forras_alak=regi, javitott_alak=uj, uj_alak=uj, allapot='csere', megjegyzes=r['azon'])
        jel.append(sor)
        if (g, regi) in kihagy:
            sor.update(allapot='nyitott', megjegyzes=kihagy[g, regi])
            continue
        if len(helyek) != 1:
            sor.update(allapot='ketszer_allo' if helyek else 'nincs_elem')
            continue
        tanu = B.tanu_bont(r['tanuk'])
        sajat = list(dict.fromkeys(h for _n, h, _i, _q in tanu))
        sor['tanuhely'] = '; '.join(sajat)
        elof = B.elofordulasok(cella, regi)
        indok = 'Írásmód (KI23.11): a %s elem sin/shin-pontos betűje egybeírt kódpontra, a SECE_G szokása szerint.' % regi
        prov = 'scope=%s | forras=%s (%s) | ts=%s' % (g, NAPLO, r['azon'], ts)
        ki.append(csere_sor(g, '%d/%d' % (elof.index(helyek[0]) + 1, len(elof)), regi, uj, r['tanuk'], indok, prov,
                            proba_mezo(sajat, kezi.get((g, regi))), B.cella_hash(cellak[g])))
        hasznalt.add((g, regi))
        mai[g] = cella[:helyek[0]] + uj + cella[helyek[0] + len(regi):]
    kezi_maradek(kezi, hasznalt)
    kihagy_maradek(kihagy, {(x['strong'], x['forras_alak']) for x in jel})
    return ki, jel


def meres():
    """A SECE_G Hebrew: listaelemeinek írásmódja (elemszám)."""
    mintak = {'egybeirt sin/shin': '[\ufb2a-\ufb2d]', 'bontott sin/shin': '\u05e9[\u0591-\u05c0]*[\u05c1\u05c2]',
              'holam a vav elott': '\u05b9\u05d5', 'vav utan holam': '\u05d5\u05bc?\u05b9'}
    osszes = [e for x in S.tsv(S.SECE) for e in elemek(x['Teljes_szocikk'])]
    return 'SECE_G elemek: %d; %s' % (len(osszes), '; '.join(
        '%s: %d' % (n, sum(bool(re.search(m, e)) for e in osszes)) for n, m in mintak.items()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ki')
    ap.add_argument('--jelentes')
    ap.add_argument('--ts', default=datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
    ap.add_argument('--tovabbi')
    ap.add_argument('--csak-tovabbi', action='store_true')
    ap.add_argument('--sin', action='store_true')
    ap.add_argument('--kezi')
    ap.add_argument('--kihagy')
    ap.add_argument('--atvizsgal', metavar='NAPLO')
    a = ap.parse_args()
    tiltott = os.path.realpath(os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS')) + os.sep
    for ut in (a.ki, a.jelentes):
        if ut and os.path.realpath(ut).startswith(tiltott):
            raise SystemExit('HIBA: a %s alá nem írható TSV: %s' % (tiltott, ut))
    if a.atvizsgal:
        if not a.jelentes or a.ki:
            raise SystemExit('HIBA: --atvizsgal mellé --jelentes kell, --ki nélkül')
        adat = atvizsgal(os.path.abspath(a.atvizsgal))
        ir(a.jelentes, ATV_OSZLOPOK, adat)
        print('átvizsgált élő csere: %d; közös verssel: %d; gyanús verssel: %d; pontozással sehol: %d' % (
            len(adat), sum(bool(x[4]) for x in adat), sum(bool(x[5]) for x in adat), sum(bool(x[6]) for x in adat)))
        return
    if not a.ki:
        raise SystemExit('HIBA: --ki kell')
    if a.csak_tovabbi and not a.tovabbi:
        raise SystemExit('HIBA: --csak-tovabbi mellé --tovabbi kell')
    kezi = beolvas_kezi(a.kezi) if a.kezi else {}
    kihagy = beolvas_kihagy(a.kihagy) if a.kihagy else {}
    if a.sin:
        ki, jel = sin_mod(a.ts, kezi, kihagy)
    else:
        sorok = [] if a.csak_tovabbi else beolvas_itelet()
        if a.tovabbi:
            sorok += beolvas_tovabbi(a.tovabbi)
        ki, jel = itelet_mod(sorok, a.ts, kezi, kihagy)
    ir(a.ki, OSZLOPOK, ki)
    if a.jelentes:
        ir(a.jelentes, JEL_OSZLOPOK, [[x[o] for o in JEL_OSZLOPOK] for x in jel])
    print('csere-sor: %d / %d elem' % (len(ki), len(jel)))
    print(meres())
    for x in jel:
        if x['megjegyzes'] and x['allapot'] == 'csere' and not a.sin:
            print('  + %s %s: %s' % (x['strong'], x['forras_alak'], x['megjegyzes']))
        if x['allapot'] != 'csere' or x['kettozes'] or x['kozos_versek'] or x['gyanus_versek'] or x['megjegyzes'] and x['javitott_alak'] != x['uj_alak']:
            print('  %s %s -> %s | %s | %s %s | tanúhely: %s | token: %s | közös: %s | gyanús: %s' % (
                x['strong'], x['forras_alak'], x['javitott_alak'], x['allapot'], x['megjegyzes'], x['kettozes'],
                x['tanuhely'], x['itelet_token'] if x['allapot'] != 'csere' else '-', x['kozos_versek'],
                x['gyanus_versek']))


if __name__ == '__main__':
    main()
