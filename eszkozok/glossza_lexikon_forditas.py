#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/glossza_lexikon_forditas.py -- F121 GLOSSZA_FORDITAS (DT-F121c: a #140 eszkozetol kulon fajl):
a lexikonoldalak "(forditasra var)" jelolesu szotari egysegeinek listaja es rogzitese.

  lista --id ISTENTISZT-001 [--kimenet <repon kivuli konyvtar>] [--ki <lista.tsv>]
      A generator sajat forditas-keresesit (regi: forditas_ehhez; atallt motivum: lapgen Forditasok) naplozza egy
      repon kivuli lexikon-renderben, igy a
      kulcs es a forrasszoveg pontosan az, amit a lap keres. F203 (N-F12e): a hianyzo kulcs a renderben egyedi
      jelolot kap, es csak az a kulcs kerul a listara, amelynek jeloloje a renderelt lapon all (a lapon tenylegesen
      forditatlan egyseg; a mas forrasbol -- pl. a bdb_szakasz_hu.tsv-bol -- magyarul allo vagy a lapra nem kerulo
      hivas nem hiany). Atallt motivumnal (uj generator) csak a B14 (adat/forditasok.tsv) keresese figyelt, a lapra
      kerules nem merheto, ezert minden hianyzo kereses a listara kerul; az `elavult` allapotu forditas nem kesz: kulon
      szamolva, `elavult` allapottal all a listan. Nem figyelt, ezert a 0 hianyzo NEM jelent teljesen magyar lapot: a BDB
      magyar szovege (B18, adat/bdb_szakasz_hu.tsv), a heber szavak rovid jelentese (B15, adat/glosszak_heber_hu.tsv) es a
      Nave-temak magyar neve (B71, adat/nave_tema_hu.tsv); ezt a futas is mindig kiirja. Kimenet: a --ki, kulonben <kimenet>/F121_GLOSSZA_FORDITAS_lista.tsv (a repoba csak
      kifejezett --ki-vel ir); ha a lap nem renderelodott (pl. nincs res_forras-sora), megall.
  A forrasszoveg-feloldo (forras_szoveg) a 13. szabaly (ellenoriz.py) forrasa is: egy feloldo, nem ket masolat.

Olvasas split('\\t')-bel (CLAUDE.md: a csv modul tilos).
"""
import sys
import os
import re
import hashlib
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KONKORDANCIA = os.path.join(GYOKER, 'konkordancia')
LISTA_NEV = 'F121_GLOSSZA_FORDITAS_lista.tsv'      # F203: a render könyvtárában (repón kívül), hacsak a --ki mást nem mond
JELOLO = '⟦GLF:%d⟧'                                 # F203: a hiányzó kulcs helye a renderben (csak a lista futásában)
ELAVULT = 'elavult'                                 # az új generátor útján a jelölő helyén: van fordítás, de elavult
KORLAT_UJ = ('  uj generator, a lista korlátja: csak a B14 (adat/forditasok.tsv) keresése figyelt, és a lapra kerülés nem '
             'mérhető (minden hiányzó keresés a listán áll). NEM figyelt: a BDB magyar szövege (B18, '
             'adat/bdb_szakasz_hu.tsv), a héber szavak rövid jelentése (B15, adat/glosszak_heber_hu.tsv), a Nave-témák '
             'magyar neve (B71, adat/nave_tema_hu.tsv).')
DBH_JELENTESEK = os.path.join(KONKORDANCIA, 'UBS_DBH_jelentesek.tsv')
FEJLEC = ['szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forras_hossz',
          'allapot', 'forrasszoveg']
EM_DASH = '—'

# szotar -> melyik forrasoszlopbol szarmazik a mezo forrasszovege (SEMA 2.14)
DBH_MEZOK = {'definicio_hu': 'definicio_rovid', 'glosszak_hu': 'glosszak'}


def sha1(szoveg):
    return hashlib.sha1(szoveg.encode('utf-8')).hexdigest()


def tsv_sorok(path):
    """Fejlecsoros TSV, '#'-megjegyzessorok nelkul; split('\\t')."""
    with open(path, encoding='utf-8') as f:
        sorok = [s.rstrip('\n') for s in f if s.strip() and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


_dbh_idx = None


def dbh_forras_idx(konkordancia_dir=KONKORDANCIA):
    """{(strong, lexid, mezo): forrasszoveg} az UBS_DBH_jelentesek.tsv-bol (strongonkent az elso sor)."""
    global _dbh_idx
    idx = {}
    for r in tsv_sorok(os.path.join(konkordancia_dir, 'UBS_DBH_jelentesek.tsv')):
        for mezo, oszlop in DBH_MEZOK.items():
            idx.setdefault((r['strong'], r['lexid'], mezo), r.get(oszlop, ''))
    return idx


def forras_szoveg_dbh(sor, idx):
    """Az UBS_DBH forditasok.tsv-sor forrasszovege (entry_id = lexid, jelentes_szam = '—'), kulonben None."""
    if sor.get('szotar') != 'UBS_DBH' or sor.get('jelentes_szam') != EM_DASH:
        return None
    return idx.get((sor['strong'], sor['entry_id'], sor['mezo']))


TOVABBI_FAJL = {'TBESH': 'TBESH.txt', 'TBESG': 'TBESG.txt', 'tW_szocikkek': 'tW_szocikkek.tsv', 'MCGED': 'MCGED_teljes.tsv',
                'LSJ': 'LSJ_teljes.tsv', 'BDB': 'BDB_etimologia_kezi_hatarok.tsv',
                'SDBH': 'SDBH_domenek.tsv', 'SDGNT': 'SDGNT_domenek.tsv'}


def _tbes_tisztit(szoveg):
    """A TBESH/TBESG-sor 7. és 8. oszlopa (rövid glossza + szócikk), címke nélkül: a TBESH oldalon megjelenő szöveg
    (`tbesh_konszolidalt_import.clean`: a HTML-jelölők szóközzé, a szóközök összevonva)."""
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
    import tbesh_konszolidalt_import as TI
    return TI.clean(szoveg)


def tovabbi_forras(sor, konkordancia_dir=KONKORDANCIA, cache=None):
    """F121 (DT-F121k, ALVIL-001 menet): a forditasok.tsv-sor forrásszövege azokból a konkordancia-fájlokból, amelyekhez
    nincs lexikon_hivatkozasok-sor (SEMA 2.14); None, ha a sor nem ilyen. Kulcsolás:
      TBESG rovid  (DT-F121o) entry_id = Strong, jelentes_szam rovid, mezo glosszak_hu: a TBESG.txt sor 7. oszlopa (Strongonként az első sor);
      TBESH/TBESG  entry_id = Strong, jelentes_szam teljes: a Strong sora(i) 7. és 8. oszlopa tisztítva (több sornál egyedítve: glosszák „; ”, szócikkek „ | ”), szóközzel egybefűzve;
      tW_szocikkek entry_id = tw_id, a strong a cikk `strong` oszlopának első eleme (H7585+G0086 -> H7585), jelentes_szam em-dash;
      MCGED        entry_id = gk_szam, jelentes_szam em-dash, mezo glosszak_hu: a `glossza`;
      LSJ          entry_id = a Strong (Strong_padded), jelentes_szam teljes: a `Teljes_szocikk`;
      BDB          jelentes_szam nyelvi_hatter (entry_id = Strong): a BDB_etimologia_kezi_hatarok.tsv `nyelvi_hatter`-e."""
    szotar, strong, eid, jsz, mezo = (sor.get(k, '') for k in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))
    fajl = TOVABBI_FAJL.get(szotar)
    if not fajl or not (os.path.exists(os.path.join(konkordancia_dir, fajl))):
        return None
    cache = cache if cache is not None else {}
    ut = os.path.join(konkordancia_dir, fajl)
    if szotar == 'TBESG' and jsz == 'rovid' and mezo == 'glosszak_hu' and eid == strong:
        # F121 (DT-F121o): a görög rövid jelentés = a TBESG.txt sor 7. oszlopa (a generátor `tbesg_rovid_glossza`: Strongonként az első sor)
        if 'TBESG_rovid' not in cache:
            idx = {}
            with open(ut, encoding='utf-8', errors='replace') as f:
                for l in f:
                    c = l.rstrip('\n').split('\t')
                    if len(c) >= 7:
                        idx.setdefault(c[0][:5], c[6].strip())
            cache['TBESG_rovid'] = idx
        return cache['TBESG_rovid'].get(strong) or None
    if szotar in ('TBESH', 'TBESG'):
        if jsz != 'teljes' or mezo != 'forditas_hu' or eid != strong:
            return None
        if szotar not in cache:
            idx = {}
            with open(ut, encoding='utf-8', errors='replace') as f:
                for l in f:
                    c = l.rstrip('\n').split('\t')
                    if len(c) >= 8:
                        idx.setdefault(c[0], []).append((c[6], c[7]))
            cache[szotar] = idx
        t = cache[szotar].get(strong)
        if not t:
            return None
        # a generátor (tbesh_konszolidalt_import.txt_betolt) azonos Strong sorait egyedítve fűzi: glosszák '; ', szócikkek ' | '
        rovid = list(dict.fromkeys(x for x in (_tbes_tisztit(r[0]) for r in t) if x))
        teljes = list(dict.fromkeys(x for x in (_tbes_tisztit(r[1]) for r in t) if x))
        return ('; '.join(rovid) + ' ' + ' | '.join(teljes)).strip()
    if szotar == 'tW_szocikkek' and jsz == 'cim' and mezo == 'glosszak_hu':
        # F182 (A11): a tW-szócikk címe (a `cim` oszlop); a strong a cikk `strong` oszlopának első eleme
        if 'tW_cim' not in cache:
            cache['tW_cim'] = {r['tw_id']: (r['strong'].split('+')[0], r['cim']) for r in tsv_sorok(ut)}
        t = cache['tW_cim'].get(eid)
        return t[1] if t and t[0] == strong else None
    if szotar in ('SDBH', 'SDGNT'):
        # F182 (A12): a szemantikai domén neve (`domen`), kulcs: strong = a szó Strongja, entry_id = domen_kod,
        # jelentes_szam domen; a forrás a Strong azon sora, amelyen ez a domén áll
        if jsz != 'domen' or mezo != 'glosszak_hu':
            return None
        k = szotar + '_domen'
        if k not in cache:
            idx = {}
            for r in tsv_sorok(ut):
                idx.setdefault((r['strong'], r['domen_kod']), r['domen'])
            cache[k] = idx
        return cache[k].get((strong, eid))
    if szotar == 'tW_szocikkek':
        if jsz != EM_DASH or mezo != 'forditas_hu':
            return None
        if szotar not in cache:
            cache[szotar] = {r['tw_id']: (r['strong'].split('+')[0], r['szoveg']) for r in tsv_sorok(ut)}
        t = cache[szotar].get(eid)
        return t[1] if t and t[0] == strong else None
    if szotar == 'MCGED':
        if jsz != EM_DASH or mezo != 'glosszak_hu':
            return None
        if szotar not in cache:
            cache[szotar] = {(r['strong'], r['gk_szam']): r['glossza'] for r in tsv_sorok(ut)}
        return cache[szotar].get((strong, eid))
    if szotar == 'LSJ':
        if jsz != 'teljes' or mezo != 'forditas_hu' or eid != strong:
            return None
        if szotar not in cache:
            idx = {}
            with open(ut, encoding='utf-8') as f:
                f.readline()
                for l in f:
                    c = l.rstrip('\n').split('\t')
                    if len(c) >= 3:
                        idx.setdefault(c[0], c[2])
            cache[szotar] = idx
        return cache[szotar].get(_strong_padded(strong))
    if szotar == 'BDB' and jsz == 'nyelvi_hatter' and mezo == 'forditas_hu' and eid == strong:
        if szotar not in cache:
            cache[szotar] = {r['strong']: r['nyelvi_hatter'] for r in tsv_sorok(ut)}
        return cache[szotar].get(strong)
    return None


def forras_szoveg(sor, konkordancia_dir=KONKORDANCIA, cache=None):
    """F161: egy forditasok.tsv-kulcs forrásszövege, egy feloldóval — UBS_DBH (`dbh_forras_idx`), UBS_DNTG (lexid +
    L–N kód), minden más a `tovabbi_forras` (a 13. szabály feloldója; így a TBESG rövid jelentés is). None: nem oldható fel."""
    cache = cache if cache is not None else {}
    szotar, mezo = sor.get('szotar'), sor.get('mezo')
    if szotar == 'UBS_DBH':
        if 'UBS_DBH' not in cache:
            cache['UBS_DBH'] = dbh_forras_idx(konkordancia_dir)
        return cache['UBS_DBH'].get((sor['strong'], sor['entry_id'], mezo))
    if szotar == 'UBS_DNTG':
        if 'UBS_DNTG' not in cache:
            cache['UBS_DNTG'] = {(r['strong'], r['lexid'], r['entry_kod']): r
                                 for r in tsv_sorok(os.path.join(konkordancia_dir, 'UBS_DNTG_jelentesek.tsv'))}
        r = cache['UBS_DNTG'].get((sor['strong'], sor['entry_id'], sor['jelentes_szam']))
        return r.get(DBH_MEZOK.get(mezo, ''), None) if r else None
    return tovabbi_forras(sor, konkordancia_dir, cache)


def _strong_padded(s):
    m = re.match(r'^([GH])0*(\d{1,4})([a-z]?)$', s or '')
    return '%s%04d%s' % (m.group(1), int(m.group(2)), m.group(3)) if m else None


def lista_keszit(motivum_id, kimenet):
    """A generator forditas_ehhez() hivasait naplozva rendereli a lapot kimenet-be (repon kivuli konyvtar).
    -> {kulcs: (van_forditas, jelolo)}; a hiányzó kulcs a fordítás helyett egyedi jelölőt kap (`JELOLO`), így a renderből
    kiolvasható, hogy a hiány a lapra került-e (F203, N-F12e)."""
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
    import general
    if general.lexikon_generator(motivum_id) == 'uj':
        return lista_keszit_uj(motivum_id, kimenet)
    import lexikon_general as lg
    hivasok = {}
    eredeti = lg.forditas_ehhez

    def naplozo(szotar, strong, entry_id, jelentes_szam, mezo):
        hu = eredeti(szotar, strong, entry_id, jelentes_szam, mezo)
        k = (szotar, strong, entry_id, jelentes_szam, mezo)
        if k not in hivasok:
            hivasok[k] = (bool(hu), None if hu else JELOLO % len(hivasok))
        return hu or hivasok[k][1]

    lg.forditas_ehhez = naplozo
    regi_argv = sys.argv
    # a régi generátor belső függvényét naplózza: a régi cél (F241.2; az archiválás a #241 C szeletében)
    sys.argv = ['general.py', '--cel', 'lexikon_regi', '--id', motivum_id, '--kimenet', kimenet]
    try:
        general.main()
    finally:
        sys.argv = regi_argv
        lg.forditas_ehhez = eredeti
    return hivasok


def lista_keszit_uj(motivum_id, kimenet):
    """Az új generátor (átállt motívum): a B14 (`forditasok.tsv`) keresésének egyetlen helye a
    `lapgen.bemenet.ubs.Forditasok` (`forditas`, `nyers`); ezt csomagolja futásidőben, és munka módban rendereli a lapot
    (kiadás módban a hiányzó fordítás BUKÁS). -> {kulcs: (van_forditas, None | ELAVULT)}: jelölő nincs, a lapra kerülés
    nem mérhető, ezért minden hiányzó keresés a listára kerül; az `elavult` állapotú fordítás nem kész
    (`(False, ELAVULT)`). A B14-en kívüli fordítás nem látszik itt (`KORLAT_UJ`)."""
    from lapgen import fo as lapgen_fo
    from lapgen.bemenet import ubs
    import gepsor
    talalt = {}

    def jegyez(kulcs, rang):   # rang: 0 hiányzik, 1 elavult, 2 kész
        # a Thayer-szakasz keresése kétszer fut (kitöltött és nullák nélküli szám): egy egység
        n = tuple(re.sub(r'^([GH])0+(?=\d)', r'\1', x) for x in kulcs)
        # a listára a találatot adó próba kulcsa kerül (a forditasok.tsv-ben így áll a sor); hiányzónál az elsőé
        if n not in talalt or rang > talalt[n][1]:
            talalt[n] = (kulcs, rang)

    e_forditas, e_nyers = ubs.Forditasok.forditas, ubs.Forditasok.nyers

    def forditas(self, szotar, strong_kod, entry_id, jelentes_szam, mezo, hely):
        ki = e_forditas(self, szotar, strong_kod, entry_id, jelentes_szam, mezo, hely)
        jegyez((szotar, strong_kod, entry_id, jelentes_szam, mezo),
               0 if ki is None else 1 if e_nyers(self, szotar, strong_kod, entry_id, jelentes_szam, mezo)[1] == ELAVULT
               else 2)
        return ki

    def nyers(self, szotar, strong_kod, entry_id, jelentes_szam, mezo):
        ki = e_nyers(self, szotar, strong_kod, entry_id, jelentes_szam, mezo)
        jegyez((szotar, strong_kod, entry_id, jelentes_szam, mezo),
               0 if not (ki and ki[0]) else 1 if ki[1] == ELAVULT else 2)
        return ki

    ubs.Forditasok.forditas, ubs.Forditasok.nyers = forditas, nyers
    try:
        with gepsor.Sor('glossza_lexikon_forditas.py lista --id %s (%s)' % (motivum_id, GYOKER), fej_kotes=False):
            kod = lapgen_fo.futtat(GYOKER, motivum_id, kimenet, 'munka')
    finally:
        ubs.Forditasok.forditas, ubs.Forditasok.nyers = e_forditas, e_nyers
    if kod != 0:
        raise SystemExit('a lap nem renderelodott (%s): az uj generator %d koddal allt le -- a lista nem keszult'
                         % (motivum_id, kod))
    return {kulcs: (rang == 2, ELAVULT if rang == 1 else None) for kulcs, rang in talalt.values()}


def render_szoveg(kimenet):
    """A render könyvtár szövegfájljai egybefűzve (a lista a jelölőket ebben keresi)."""
    ki = []
    for gy, _, fajlok in os.walk(kimenet):
        for nev in sorted(fajlok):
            if nev == LISTA_NEV or not nev.endswith(('.md', '.html', '.txt')):
                continue
            with open(os.path.join(gy, nev), encoding='utf-8', errors='replace') as f:
                ki.append(f.read())
    return '\n'.join(ki)


def latszo_hianyok(hivasok, szoveg):
    """(látszó, rejtett): a hiányzó kulcsok közül azok, amelyeknek a jelölője a renderelt szövegben áll (a lapon látszó
    hiány), és azok, amelyeké nem (a hívás eredménye nem került a lapra, vagy más forrás adja a magyar szöveget)."""
    latszo, rejtett = [], []
    for kulcs, (van, jel) in sorted(hivasok.items()):
        if van:
            continue
        (latszo if jel is None or jel == ELAVULT or jel in szoveg else rejtett).append(kulcs)
    return latszo, rejtett


def kimeneti_ut(kimenet, ki=None):
    """F203 (N-F12e (3)): a lista útja — a `--ki`, különben a render (repón kívüli) könyvtára; a repóba csak kifejezett
    `--ki` ír."""
    return ki or os.path.join(kimenet, LISTA_NEV)


def lista(motivum_id, kimenet=None, ki=None):
    kimenet = kimenet or tempfile.mkdtemp(prefix='F121_lista_')
    if os.path.abspath(kimenet).startswith(GYOKER):
        raise SystemExit('a --kimenet a repon kivuli konyvtar legyen')
    hivasok = lista_keszit(motivum_id, kimenet)
    szoveg = render_szoveg(kimenet)
    if not hivasok or not szoveg.strip():
        # N-F12e (4): a render kihagyva (pl. nincs res_forras-sor) — üres lista helyett megáll
        raise SystemExit('a lap nem renderelodott (%s): nincs forditas_ehhez-hivas vagy kimenet -- a lista nem keszult'
                         % motivum_id)
    latszo, rejtett = latszo_hianyok(hivasok, szoveg)
    cache = {}
    kimeneti = []
    for kulcs in latszo:
        kimeneti.append((kulcs, forras_szoveg(dict(zip(('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'), kulcs)),
                                              cache=cache)))
    lista_ut = kimeneti_ut(kimenet, ki)
    with open(lista_ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(FEJLEC) + '\n')
        for kulcs, forras in kimeneti:
            if forras is None:
                sor = list(kulcs) + ['', '', 'nincs_forras', '']
            else:
                sor = list(kulcs) + [sha1(forras), str(len(forras)), 'hianyzik', forras.replace('\t', ' ')]
            if hivasok[kulcs][1] == ELAVULT:
                sor[FEJLEC.index('allapot')] = ELAVULT
            f.write('\t'.join(sor) + '\n')
    elavult = sum(1 for kulcs, _f in kimeneti if hivasok[kulcs][1] == ELAVULT)
    print('hianyzo egyedi egyseg a lapon: %d; elavult forditas (nem kesz, a listan): %d (a lapra nem kerulo vagy mas '
          'forrasbol magyarul allo hivas: %d; lista: %s; render: %s)'
          % (len(kimeneti) - elavult, elavult, len(rejtett), lista_ut, kimenet))
    import general
    if general.lexikon_generator(motivum_id) == 'uj':
        print(KORLAT_UJ)
    for kulcs, forras in kimeneti:
        print(' ', kulcs, '-- elavult' if hivasok[kulcs][1] == ELAVULT else '',
              '' if forras is not None else '-- nincs forrasszoveg')
    return kimeneti


# ---------------------------------------------------------------------------
# F121 mankók (brief 2a, DT239–DT242; a felhasználó 2026-10-29: „nem engedem el”): `manko`, `szojegyzek`, `visszamenoleges`.
# A mankó javasol és jelez, NEM ír át: az eltérő sor kézi ítéletre áll meg.
# ---------------------------------------------------------------------------
import re
from collections import Counter, defaultdict

FORDITASOK = os.path.join(GYOKER, 'adat', 'forditasok.tsv')
TERMINOLOGIA = os.path.join(GYOKER, 'adat', 'terminologia.tsv')
GLOSSZAK_HEBER = os.path.join(GYOKER, 'adat', 'glosszak_heber_hu.tsv')
KAROLI_PAROK = os.path.join(GYOKER, 'adat', 'karoli_strong')
MANKO_KI = os.path.join(GYOKER, 'naplok', 'F121_GLOSSZA_FORDITAS_manko.tsv')
SZOJEGYZEK_KI = os.path.join(GYOKER, 'naplok', 'F121_GLOSSZA_FORDITAS_szojegyzek_javaslat.tsv')
VISSZA_KI = os.path.join(GYOKER, 'naplok', 'F121_GLOSSZA_FORDITAS_visszamenoleges.tsv')
SZAMJEL = ('F121 (DT393)', 'F121.8', 'F121.14', 'F121.18', 'F121.21')          # a megjegyzes mező eleje: a menet új / cserélt sorai
KOTOSZO = {'valaki', 'valakinek', 'valakit', 'valakivel', 'valakire', 'valahol', 'valamit', 'valaminek', 'lenni', 'szó',
           'szerint', 'innen', 'olyan', 'amellyel', 'cselekvés', 'állapot', 'folyamat', 'egy', 'vagy', 'azt', 'hogy'}


def elemek(glossza):
    """A ';'-tagolt glossza elemei, a zárójeles pontosítás nélkül: 'nevezni; nevet adni' -> ['nevezni', 'nevet adni']."""
    ki = [re.sub(r'\([^)]*\)', '', e).strip() for e in glossza.split(';')]
    return [e for e in ki if e]


def tovek(szoveg, minhossz=4):
    """A tartalmas szavak tövei (első 4 betű): a magyar toldalékolás ellen, a Károli-alakokkal való összevetéshez."""
    return {w[:4] for w in re.findall(r'[a-záéíóöőúüű]+', szoveg.lower()) if len(w) >= minhossz and w not in KOTOSZO}


def ellenorzendo_szavak(mezo, hu):
    """Az a magyar szövegrész, amelynek szóhasználatát a szójegyzék/Károli/BDB ellen mérjük: glosszánál az egész, definíciónál
    a „szó szerint: …;” rész (a leíró „olyan cselekvés, amellyel…” rész nem szójegyzéki szó). Üres, ha nincs ilyen."""
    if mezo == 'glosszak_hu':
        return hu
    m = re.match(r'szó szerint:\s*([^;]+);', hu)
    return m.group(1) if m else ''


def egyenertek_tabla(kizar=None):
    """{angol_elem: Counter(magyar_elem)} a gyorsítótár már elfogadott glosszáiból: UBS_DNTG (angol glosszák ';'-elemei, elemszám
    egyezésénél páronként), a TBESH-glosszák (glosszak_heber_hu, fo=igen) és a v1–v4 terminológia. A menet saját sorai kimaradnak
    (`kizar`: a megjegyzés-előtagok; alapértelmezés: SZAMJEL, az összes eddigi menet)."""
    kizar = tuple(kizar or SZAMJEL)
    d = defaultdict(Counter)
    dntg = {(r['strong'], r['lexid'], r['entry_kod']): r['glosszak']
            for r in tsv_sorok(os.path.join(KONKORDANCIA, 'UBS_DNTG_jelentesek.tsv'))}
    for r in tsv_sorok(FORDITASOK):
        if r['szotar'] == 'UBS_DNTG' and r['mezo'] == 'glosszak_hu' and not r['megjegyzes'].startswith(kizar):
            en = [e.strip() for e in dntg.get((r['strong'], r['entry_id'], r['jelentes_szam']), '').split(';') if e.strip()]
            hu = [e.strip() for e in r['forditas_hu'].split(';') if e.strip()]
            if en and len(en) == len(hu):
                for a, b in zip(en, hu):
                    d[a.lower()][b.lower()] += 1
    for r in tsv_sorok(GLOSSZAK_HEBER):
        if r['glossza_en'] and r['glossza_hu'] and r['fo'] == 'igen':
            d[r['glossza_en'].lower()][r['glossza_hu'].lower()] += 1
    for r in tsv_sorok(TERMINOLOGIA):
        d[r['angol'].lower()][r['magyar'].lower()] += 1
    return d


def szojegyzek_ellenorzes(sor, angol, tabla):
    """-> (allapot, reszlet). A sor glosszaelemei közül azokat nézi, amelyeknek az angol megfelelője a táblában már szerepel:
    egyezik / utkozik (versengő magyar alak) / nincs_adat; definíciónál nem_glossza."""
    if sor['mezo'] != 'glosszak_hu':
        return 'nem_glossza', ''
    en = [e.lower() for e in elemek(angol)]
    hu = [e.strip().lower() for e in sor['forditas_hu'].split(';')]
    van, utkozes = 0, []
    for e in en:
        if e not in tabla:
            continue
        van += 1
        elfogadott = tabla[e]
        if not any(h == a or h in a or a in h for a in elfogadott for h in hu):
            utkozes.append('%s: a tábla %s, a sor %s' % (e, '/'.join('%s×%d' % x for x in elfogadott.most_common(3)), '; '.join(hu)))
    if utkozes:
        return 'utkozik', ' | '.join(utkozes)
    return ('egyezik', '%d elem egyezik' % van) if van else ('nincs_adat', '')


_KAROLI_IDX = {}


def _karoli_index(mappa):
    """N177: a #22 párosítás egyszeri beolvasása Strong szerint ({cel: Counter}); korábban minden hívás újraolvasta a 133 fájlt
    (~2 mp / Strong, a 5000 egységes futásnál 80 perc)."""
    if mappa not in _KAROLI_IDX:
        idx = {}
        for fn in sorted(os.listdir(mappa)):
            if not fn.startswith('parok_'):
                continue
            with open(os.path.join(mappa, fn), encoding='utf-8') as f:
                for l in f:
                    if l.startswith('#') or l.startswith('vers\t'):
                        continue
                    m = l.rstrip('\n').split('\t')
                    if len(m) > 5 and len(m[5]) >= 5 and m[5][1:5].isdigit():
                        idx.setdefault(m[5][0] + str(int(m[5][1:5])), Counter())[m[2].lower()] += 1
        _KAROLI_IDX[mappa] = idx
    return _KAROLI_IDX[mappa]


def karoli_alakok_strongra(strong, mappa=None):
    """Counter(kisbetűs Károli-alak) a #22 párosításból (adat/karoli_strong/parok_*.tsv) — H és G Strongra is; a Strong
    nullával kitöltött és kitöltetlen alakja is egyezik (H0430 ~ H430). Az index egyszer épül (N177)."""
    mappa = mappa or KAROLI_PAROK
    cel = strong[0] + str(int(strong[1:5]))
    return Counter(_karoli_index(mappa).get(cel, ()))


def karoli_ellenorzes(sor, karoli):
    """egyezik: a vizsgált magyar szövegrész valamelyik töve megvan a Strong Károli-alakjai között; nem_talal: nincs
    (a leggyakoribb alakok a részletben); nincs_ellenorzendo: leíró definíció."""
    t = tovek(ellenorzendo_szavak(sor['mezo'], sor['forditas_hu']))
    if not t:
        return 'nincs_ellenorzendo', ''
    talalat = Counter()
    for alak, n in karoli.items():
        if alak[:4] in t:
            talalat[alak[:4]] += n
    if talalat:
        return 'egyezik', ', '.join('%s×%d' % x for x in talalat.most_common(3))
    return 'nem_talal', 'a Strong leggyakoribb Károli-alakjai: ' + ', '.join('%s×%d' % x for x in karoli.most_common(6))


def bdb_hu_szoveg(strong):
    """A Strong BDB-magyar szövege a gyorsítótárból (a nem elavult sorok összefűzve) -- a rangsor 3. szintje."""
    return ' '.join(r['forditas_hu'] for r in tsv_sorok(FORDITASOK)
                    if r['szotar'] == 'BDB' and r['strong'] == strong and r['allapot'] != 'elavult')


def bdb_ellenorzes(sor, bdb_szoveg):
    if not sor['strong'].startswith('H'):
        return 'nem_heber', ''
    t = tovek(ellenorzendo_szavak(sor['mezo'], sor['forditas_hu']))
    if not t:
        return 'nincs_ellenorzendo', ''
    kozos = sorted(t & tovek(bdb_szoveg))
    return ('egyezik', ', '.join(kozos)) if kozos else ('nem_talal', 'a vizsgált tövek: ' + ', '.join(sorted(t)))


def menet_sorai(jel=None):
    return [r for r in tsv_sorok(FORDITASOK) if r['megjegyzes'].startswith(tuple(jel or SZAMJEL))]


def kulcsszo_ellenorzes(sor, angol, term, karoli, bdb_szoveg):
    """Hosszú (nem glossza/definíció) sorokra, ahol az 'ellenőrizendő szó' nem egy glosszaelem: a terminológia-tábla azon kulcsai,
    amelyek az angol forrásban szó szerint előfordulnak, és a magyar alakjuk tartalmas (>= 4 betűs) szava. Soronként
    [(angol, magyar, karoli: egyezik/nem_talal, bdb: egyezik/nem_talal/nem_heber)]; a szójegyzék rangja a Károlié fölött van,
    ezért a `nem_talal` tájékoztató, nem hiba (DT239)."""
    ki = []
    for angol_kulcs, magyar in term:
        if not re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(angol_kulcs), angol, re.IGNORECASE):
            continue
        t = tovek(magyar)
        if not t:
            continue
        k = 'egyezik' if any(alak[:4] in t for alak in karoli) else 'nem_talal'
        if not sor['strong'].startswith('H'):
            b = 'nem_heber'
        else:
            b = 'egyezik' if (t & tovek(bdb_szoveg)) else 'nem_talal'
        ki.append((angol_kulcs, magyar, k, b))
    return ki


def parancs_manko(jel=None, ki_ut=None):
    jelek = (jel,) if jel else None
    sorok = menet_sorai(jelek)
    tabla = egyenertek_tabla(jelek)
    term = [(r['angol'], r['magyar']) for r in tsv_sorok(TERMINOLOGIA)]
    tovabbi_c = {}
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
    import ellenoriz as E
    lex_idx = E._forditasok_forras_szoveg_idx(os.path.join(GYOKER, 'adat'))   # a lexikon_hivatkozasok.tsv szoveg_en-je (pl. TBESG jelentésszámmal)
    forras = {}
    for r in tsv_sorok(os.path.join(KONKORDANCIA, 'UBS_DBH_jelentesek.tsv')):
        for mezo, o in DBH_MEZOK.items():
            forras.setdefault(('UBS_DBH', r['strong'], r['lexid'], EM_DASH, mezo), r[o])
    for r in tsv_sorok(os.path.join(KONKORDANCIA, 'UBS_DNTG_jelentesek.tsv')):
        for mezo, o in DBH_MEZOK.items():
            forras.setdefault(('UBS_DNTG', r['strong'], r['lexid'], r['entry_kod'], mezo), r[o])
    karoli_cache, bdb_cache = {}, {}
    testver = defaultdict(set)      # lexid -> a lexidet osztó Strongok (az UBS egy jelentést több Strongnak ad: qara I/II, H7121/H7122/H7125)
    for fn in ('UBS_DBH_jelentesek.tsv', 'UBS_DNTG_jelentesek.tsv'):
        for r_ in tsv_sorok(os.path.join(KONKORDANCIA, fn)):
            testver[r_['lexid']].add(r_['strong'])
    ki = []
    for s in sorok:
        k = (s['szotar'], s['strong'], s['entry_id'], s['jelentes_szam'], s['mezo'])
        angol = forras.get(k, '') or tovabbi_forras(s, KONKORDANCIA, tovabbi_c) or ''
        strongok = sorted(testver.get(s['entry_id'], set()) | {s['strong']})
        for st in strongok:
            if st not in karoli_cache:
                karoli_cache[st] = karoli_alakok_strongra(st)
                bdb_cache[st] = bdb_hu_szoveg(st) if st.startswith('H') else ''
        karoli = sum((karoli_cache[st] for st in strongok), Counter())
        bdb_sz = ' '.join(bdb_cache[st] for st in strongok)
        if s['mezo'] == 'forditas_hu':
            # hosszú szócikk-szöveg: a terminológia-kulcsok szintjén (kulcsszo_ellenorzes); a forrás a 13. szabály feloldójáé
            angol = tovabbi_forras(s, KONKORDANCIA, tovabbi_c) or lex_idx.get(k, '')
            kk = kulcsszo_ellenorzes(s, angol, term, karoli, bdb_sz)
            sz = ('egyezik', '%d szójegyzéki kulcs a forrásban (a 5. kapu a fordításban megköveteli)' % len(kk)) if kk else ('nincs_adat', '')
            hi_k = [x for x in kk if x[2] == 'nem_talal']
            hi_b = [x for x in kk if x[3] == 'nem_talal']
            ka = ('nem_talal', 'Károli: ' + ', '.join('%s→%s' % (x[0], x[1]) for x in hi_k)) if hi_k else (
                ('egyezik', '%d kulcs' % len(kk)) if kk else ('nincs_ellenorzendo', ''))
            bd = ('nem_talal', 'BDB: ' + ', '.join('%s→%s' % (x[0], x[1]) for x in hi_b)) if hi_b else (
                ('egyezik', '%d kulcs' % len(kk)) if kk else ('nincs_ellenorzendo', ''))
        else:
            sz = szojegyzek_ellenorzes(s, angol, tabla)
            ka = karoli_ellenorzes(s, karoli)
            bd = bdb_ellenorzes(s, bdb_sz)
        eltero = [n for n, (a, _) in (('szojegyzek', sz), ('karoli', ka), ('bdb', bd)) if a in ('utkozik', 'nem_talal')]
        ki.append(list(k) + [s['forditas_hu'], '%s: %s' % sz, '%s: %s' % ka, '%s: %s' % bd,
                             ('kezi_iteletre: ' + ','.join(eltero)) if eltero else 'egyezik'])
    ki_ut = ki_ut or MANKO_KI
    with open(ki_ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(['szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forditas_hu', 'szojegyzek', 'karoli',
                           'bdb', 'osszegzes']) + '\n')
        for r in ki:
            f.write('\t'.join(c.replace('\t', ' ') for c in r) + '\n')
    szamlalo = Counter(r[-1].split(':')[0] for r in ki)
    print('mankó: %d sor; %s (%s)' % (len(ki), dict(szamlalo), ki_ut))
    return ki


def parancs_szojegyzek(jel=None, ki_ut=None):
    """DT240: a gyorsítótárból kigyűjti azokat az angol glosszaelemeket, amelyek többféle magyar alakot kaptak."""
    tabla = egyenertek_tabla((jel,) if jel else None)
    verseng = [(en, c) for en, c in sorted(tabla.items()) if len(c) > 1]
    ki_ut = ki_ut or SZOJEGYZEK_KI
    with open(ki_ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(['angol_kulcs', 'magyar_alakok_gyakorisaggal', 'javasolt_sor']) + '\n')
        for en, c in verseng:
            f.write('\t'.join([en, '; '.join('%s×%d' % x for x in c.most_common()), c.most_common(1)[0][0]]) + '\n')
    print('szójegyzék-javaslat: %d versengő angol kulcs (%s)' % (len(verseng), ki_ut))
    return verseng


def parancs_visszamenoleges(jel=None, ki_ut=None, uj_term=None):
    """DT242: (a) a tiltott fordulatok mintái a teljes gyorsítótáron; (b) az új v4 `deity` -> `istenség` sor a régi sorokon
    (a forrásszöveg-feloldó az ellenoriz.py 13. szabályáé: egy feloldó); (c) `uj_term`: azok a terminológia-sorok, amelyek
    megjegyzése ezzel az előtaggal kezdődik -- a régi sorok forrásában előforduló angol kulcs és a fordításban hiányzó magyar
    alak. Csak javaslat, a táblát nem írja."""
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
    import ellenoriz as E
    import forditas_kapuk as K
    adat = os.path.join(GYOKER, 'adat')
    idx = E._forditasok_forras_szoveg_idx(adat)
    teljes_c, szak_c = {}, {}
    tiltott = K.tiltott_betolt()
    deity = re.compile(r'(?<![A-Za-z])deity(?![A-Za-z])')
    kizar = (jel,) if jel else SZAMJEL
    uj_sorok = []
    if uj_term:
        uj_sorok = [(r['angol'], r['magyar'], re.compile(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(r['angol']), re.IGNORECASE))
                    for r in tsv_sorok(TERMINOLOGIA) if r['megjegyzes'].startswith(uj_term) and r.get('kapu') == 'igen']
    tovabbi_c = {}
    ki = []
    for s in tsv_sorok(FORDITASOK):
        if s['megjegyzes'].startswith(kizar):
            continue
        kulcs = (s['szotar'], s['strong'], s['entry_id'], s['jelentes_szam'], s['mezo'])
        for alak, minta, helyette, _v in tiltott:
            m = minta.search(s['forditas_hu'])
            if m:
                ki.append(list(kulcs) + ['DT241 tiltott', m.group(0), helyette, 'tiltott minta: ' + alak])
        forras = idx.get(kulcs)
        if forras is None:
            forras = E._teljes_szocikk(adat, s, teljes_c)
        if forras is None:
            forras = E._szakasz_szoveg(adat, s, szak_c)
        if forras is None and uj_sorok:
            forras = tovabbi_forras(s, KONKORDANCIA, tovabbi_c)
        if forras and deity.search(forras) and 'istenség' not in s['forditas_hu'].lower():
            ki.append(list(kulcs) + ['DT238 deity -> istenség', s['forditas_hu'][:80],
                                     '(kézi ítélet: a „deity” itt más alakban áll)', 'a forrásban „deity” áll, a fordításban „istenség” nincs'])
        if forras and s['allapot'] != 'elavult':
            for angol, magyar, minta in uj_sorok:
                if minta.search(forras) and magyar.lower() not in s['forditas_hu'].lower():
                    ki.append(list(kulcs) + ['új terminológia: %s -> %s' % (angol, magyar), s['forditas_hu'][:80],
                                             '(kézi ítélet: a „%s” itt más alakban áll)' % angol,
                                             'a forrásban „%s” áll, a fordításban „%s” nincs' % (angol, magyar)])
    ki_ut = ki_ut or VISSZA_KI
    with open(ki_ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(['szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'elv', 'mai_alak', 'javasolt_alak', 'indoklas']) + '\n')
        for r in ki:
            f.write('\t'.join(c.replace('\t', ' ').replace('\n', ' ') for c in r) + '\n')
    print('visszamenőleges felmérés: %d tétel (%s)' % (len(ki), ki_ut))
    return ki


NAVE_KI = os.path.join(GYOKER, 'naplok', 'NAVE_tema_hu_manko.tsv')
KAROLI_LEXIKON = os.path.join(GYOKER, 'adat', 'szoto', 'karoli_lexikon.tsv')


def parancs_nave(be_ut, ki_ut=None):
    """A 12. szerep (Nave) téma- és altételnév-tervezetének kapui és mankói (ISTENTISZT-001 arany lap, 2026-10-29). A
    bemenet TSV (`tema_id`, `cimke_en` — a témanév sorában üres —, `angol`, `magyar`); a tervezet nem a gyorsítótárba megy,
    hanem a jóváhagyás után az `adat/nave_tema_hu.tsv`-be. Soronként: (1) a tiltott fordulatok (`forditas_kapuk`, DT241);
    (2) a terminológia (`terminologia.tsv`): az angolban szó szerint álló kulcs magyar alakja a fordításban; (3) a szójegyzék
    (`egyenertek_tabla`: az egész angol kifejezés elfogadott magyar alakja); (4) a Károli (a rangsor 2. szintje): a fordítás
    tartalmas szavainak töve (első 4 betű) a Károli-korpusz lexikonjában (`adat/szoto/karoli_lexikon.tsv`) —
    tájékoztató, a `nem_talal` nem hiba (DT239)."""
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
    import forditas_kapuk as K
    tiltott = K.tiltott_betolt()
    term = [(r['angol'], r['magyar']) for r in tsv_sorok(TERMINOLOGIA)]
    tabla = egyenertek_tabla()
    lex = {r['alak'].lower()[:4] for r in tsv_sorok(KAROLI_LEXIKON) if len(r['alak']) >= 4}
    ki = []
    for s in tsv_sorok(be_ut):
        angol, magyar = s['angol'], s['magyar']
        t = ['%s → %s' % (alak, helyette) for alak, minta, helyette, _v in tiltott if minta.search(magyar)]
        ti = ('tiltott: ' + '; '.join(t)) if t else 'rendben'
        tk = [(a, m) for a, m in term if re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(a), angol, re.IGNORECASE)]
        hiany = ['%s→%s' % (a, m) for a, m in tk if m.lower() not in magyar.lower()]
        te = ('utkozik: ' + ', '.join(hiany)) if hiany else (('egyezik: %d kulcs' % len(tk)) if tk else 'nincs_adat')
        el = tabla.get(angol.lower())
        if el:
            sz = 'egyezik' if any(a in magyar.lower() for a in el) else 'utkozik: a tábla %s' % '/'.join(
                '%s×%d' % x for x in el.most_common(3))
        else:
            sz = 'nincs_adat'
        szavak_ = [w for w in re.findall(r'[A-Za-zÀ-ž]+', magyar) if len(w) >= 4 and w.lower() not in KOTOSZO]
        nem = [w for w in szavak_ if w.lower()[:4] not in lex]
        ka = ('nem_talal: ' + ', '.join(nem)) if nem else (('egyezik: %d szó' % len(szavak_)) if szavak_ else
                                                            'nincs_ellenorzendo')
        eltero = [n for n, v in (('tiltott', ti), ('terminologia', te), ('szojegyzek', sz), ('karoli', ka))
                  if v.startswith(('tiltott', 'utkozik', 'nem_talal'))]
        ki.append([s['tema_id'], s['cimke_en'], angol, magyar, ti, te, sz, ka,
                   ('kezi_iteletre: ' + ','.join(eltero)) if eltero else 'egyezik'])
    ki_ut = ki_ut or NAVE_KI
    with open(ki_ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(['tema_id', 'cimke_en', 'angol', 'magyar', 'tiltott', 'terminologia', 'szojegyzek', 'karoli',
                           'osszegzes']) + '\n')
        for r in ki:
            f.write('\t'.join(c.replace('\t', ' ') for c in r) + '\n')
    print('Nave-mankó: %d sor; %s (%s)' % (len(ki), dict(Counter(r[-1].split(':')[0] for r in ki)), ki_ut))
    return ki


def main():
    a = sys.argv[1:]

    def opt(nev):
        return a[a.index(nev) + 1] if nev in a else None
    if a and a[0] == 'manko':
        return parancs_manko(opt('--jel'), opt('--ki'))
    if a and a[0] == 'szojegyzek':
        return parancs_szojegyzek(opt('--jel'), opt('--ki'))
    if a and a[0] == 'visszamenoleges':
        return parancs_visszamenoleges(opt('--jel'), opt('--ki'), opt('--uj-term'))
    if a and a[0] == 'nave':
        return parancs_nave(opt('--be'), opt('--ki'))
    if not a or a[0] != 'lista' or '--id' not in a:
        raise SystemExit('hasznalat: glossza_lexikon_forditas.py lista --id <ID> [--kimenet <konyvtar>] [--ki <lista.tsv>] | manko | szojegyzek | '
                         'visszamenoleges | nave --be <tervezet.tsv> [--ki <kimenet>]')
    kim = a[a.index('--kimenet') + 1] if '--kimenet' in a else None
    lista(a[a.index('--id') + 1], kim, opt('--ki'))


if __name__ == '__main__':
    main()
