"""F241-KU28.9 (C): az elfogadott ítéletekből cserelista (angol és magyar pár) a közös beolvasztóhoz.

`epit(A, sorok, valasz, meres)`: A az `alap.Alap`, `sorok` az alap.tsv elfogadott sorai, `valasz` {id: (bizonyíték, indok)},
`meres` {fajta: 'százalék egy tizedesre'}. A cellában jobbról balra, a Strong szakaszain hátulról előre halad: így a k-adik
előfordulás száma a két nyelven a korábban sorra került cseréktől függetlenül azonos marad."""
import collections
import re

import alap as AL
B, lista, szures = AL.B, AL.lista, AL.szures

DATUM = '2026-12-30'
EREDMENY = ('kulcs', 'id', 'oldal', 'fajta', 'regi', 'uj', 'bizonyitek', 'indok')
ITELET_UT = 'naplok/SZOTAR_ALAP/masodik/itelet.tsv'
PROV = 'scope=naplok/SZOTAR_ALAP/masodik/alap.tsv %s | forras=claude-opus-5-6 ítélet (szotar_alap/masodik/kerdes.py) | ts=' + DATUM


def tanu_nev(fajta, hu=False):
    return 'OPUS_ITELET_%s%s' % (fajta.upper(), '_HU' if hu else '')


def valtozo_resz(regi, uj):
    """a (régi, új) eltérő része szóhatárig"""
    a, b = regi.split(' '), uj.split(' ')
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    return ' '.join(a[i:len(a) - j]), ' '.join(b[i:len(b) - j])


class Lista:
    def __init__(self, A, meres, hu_kint=()):
        self.A, self.meres, self.hu_kint = A, meres, hu_kint
        self.angol, self.magyar, self.eredmeny, self.kihagyott = [], [], [], []
        self.utak = collections.defaultdict(set)            # id -> a magyar pár útjai
        self.mai_en = dict(A.cel)
        self.mai_hu = {}
        # magyar szónak látszó betűsor: legalább három olyan magyar cellában áll, amelynek angol szócikkében nincs meg
        szo = re.compile(r'[a-z]+')
        self.magyar_szo = collections.Counter()
        for strong, cellak in A.ford.items():
            angol = set(szo.findall(' '.join(A.cel[strong, x] for x in A.sorrend.get(strong, ()))))
            for r in cellak:
                self.magyar_szo.update(set(szo.findall(r['forditas_hu'])) - angol)

    def proba_mezo(self, sor, szoveg, p, helyek, kezi, indok, hivat):
        """a `regi_proba` mező; None, ha nem adható. Ahol a kapu a régi alakot a versben találja, a modell soronkénti indoka
        a kézi ítélet (a szerkesztő, 2026-12-30: „Mehet mindhárom”)."""
        szavak, szosor = B.valtozo_heber(szoveg, p, sor['regi'], sor['uj'])
        if not szavak and not szosor:
            return 'hibas::%s::nem_keresheto: nem héber szó változik' % hivat
        if not helyek:
            return None
        mezo = 'hibas::%s::gepi' % helyek
        baj = B.regi_proba_baj(dict(sor, regi_proba=mezo), self.A.J, szoveg, p) if kezi is not None else None
        if baj and B.okkod(baj) == 'regi_proba_nem_eldontheto':
            return 'nem_eldontheto::%s::gepi::kezi: claude-opus-5-6 | %s | %s' % (helyek, DATUM, indok) if kezi else None
        return None if baj else mezo

    def sor(self, r, tabla, kulcs, mezo, elof, regi, uj, biz, indok, par=''):
        hu = bool(par)
        idezet = lista.idezet_alak(uj)
        if len(B._norm(idezet)) < 2:
            idezet = indok
        return dict(tabla=tabla, kulcs=kulcs, mezo=mezo, elofordulas=elof, regi=regi, uj=uj, ok=r['fajta'],
                    tanuk='%s@%s::%s::igazol::%s' % (tanu_nev(r['fajta'], hu), self.meres[r['fajta']], kulcs, idezet),
                    indok='F241-KU28.9 %s: %s (%s: %s)%s' % (r['id'], 'az angol javítás magyar párja' if hu else 'modell-ítélet',
                                                             biz, indok, '; ' + par if hu else ''),
                    proveniencia=PROV % r['leletek'], _id=r['id'], _fajta=r['fajta'])

    def egy(self, r, biz, indok, proba=True):
        """egy elfogadott csere; `proba=False`: csak az utak felmérése (a régi alak keresése nélkül)"""
        k = r['strong'], r['sorszam']
        szoveg, p, regi, uj = self.mai_en[k], int(r['kezdet']), r['regi'], r['uj']
        if szoveg[p:p + len(regi)] != regi:
            self.kihagyott.append((r['id'], 'angol', 'elavult'))
            return
        if szures.kettozes(szoveg, p, p + len(regi), regi, uj, r['sefaria_idezet']):       # a szomszéd elfogadott csere után is
            self.kihagyott.append((r['id'], 'angol', 'kettozes'))
            return
        kulcs = 'strong=%s|sorszam=%s' % k
        pozik = B.elofordulasok(szoveg, regi)
        elof = '%d/%d' % (pozik.index(p) + 1, len(pozik))
        kezi = (r['kezi'] != '-') if proba else None
        s = self.sor(r, lista.BDB, kulcs, 'szoveg', elof, regi, uj, biz, indok)
        s['regi_proba'] = self.proba_mezo(s, szoveg, p, r['helyek'], kezi, indok, 'BDB %s' % k[0])
        s['cella_hash'] = B.cella_hash(self.A.cel[k])
        if s['regi_proba'] is None:
            self.kihagyott.append((r['id'], 'angol', 'proba_nem_adhato'))
            return
        uj_szoveg = szoveg[:p] + uj + szoveg[p + len(regi):]
        if proba and self.A.rov.veszit(k[0], uj_szoveg, sorszam=k[1]):
            self.kihagyott.append((r['id'], 'angol', 'elo_rovidites_tanuja'))
            return
        self.angol.append(s)
        self.eredmeny.append((kulcs, r['id'], 'angol', r['fajta'], regi, uj, biz, indok))
        self.par(r, k, szoveg, p, elof, kezi, biz, indok)
        self.mai_en[k] = uj_szoveg
        self.A.rov.ir(k[0], uj_szoveg, sorszam=k[1])

    def par(self, r, k, szoveg, p, elof, kezi, biz, indok):
        """a magyar cella párja: héber szó, szám, könyvnév; vagy betűre azonos (latin betűs) szó"""
        A, regi, uj = self.A, r['regi'], r['uj']
        if r['id'] in self.hu_kint:
            self.kihagyott.append((r['id'], 'magyar', 'tiltolista'))
            return
        el, meg, horgony, n = B.par_valtozas(szoveg, p, regi, uj)
        betu = None if el or meg else B.par_betu(szoveg, p, regi, uj)
        if betu:
            ut, resz = 'hu_latin', betu[:2]
        elif el or meg:
            ut, resz = 'hu_heber', lista.magyar_resz(regi, uj)
            if resz is None:                                # latin szó is változik: csak betűre azonos szövegrész cserélhető
                ut, resz = 'hu_latin', valtozo_resz(regi, uj)
        else:
            self.kihagyott.append((r['id'], 'magyar', 'csak_irasjel_vagy_koz'))
            return
        if not resz[0] or resz[0] == resz[1]:
            self.kihagyott.append((r['id'], 'magyar', 'nincs_atviheto_resz'))
            return
        if ut == 'hu_latin' and self.magyar_szo[resz[0].strip('.,;:()')] >= 3:
            self.kihagyott.append((r['id'], 'magyar', 'magyar_szonak_latszik'))
            return
        cellak = [c for c in A.ford.get(k[0], ()) if B.par_szakasz_illik(c['jelentes_szam'], k[1], A.utvonal[k])]
        ok = 'nincs_magyar_cella'                           # itt lép be a 470 üres cella, ha a szövegük betöltődött
        for c in cellak:
            teljes = c['jelentes_szam'] == 'teljes'
            hk = 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (k[0], c['entry_id'], c['jelentes_szam'])
            szov = self.mai_hu.get(hk, c['forditas_hu'])
            helyek = [q for q in B.elofordulasok(szov, resz[0]) if lista.hataron(szov, q, resz[0])]
            if not helyek:
                ok = 'hu_regi_alak_nincs'
                continue
            tobbi = [x for x in A.sorrend[k[0]] if x != k[1]] if teljes else []
            if betu:
                db = {x: B._par_betu_db(self.mai_en[k[0], x], betu[0]) for x in tobbi}
                vart = betu[:2] + (betu[2] + sum(v for x, v in db.items() if int(x) < int(k[1])), betu[3] + sum(db.values()))
                jo = [q for q in helyek if B.par_betu(szov, q, *resz) == vart]
                egyezik = True                              # a darabszám a négyes része
            else:
                elozok = [x for x in tobbi if int(x) < int(k[1])]
                elotte = sum(B.par_darab(B.par_jelek(self.mai_en[k[0], x]), horgony) for x in elozok)
                if elotte != sum(B.par_darab(B.par_jelek(A.regi_szoveg((k[0], x))[0]), horgony) for x in elozok):
                    ok = 'hu_visszajatszas_elterne'         # a kapu a lánc kezdő állapotát számolja újra
                    continue
                jo = [q for q in helyek if B.par_valtozas(szov, q, *resz) == (el, meg, horgony, n + elotte)]
                ossz = B.par_darab(B.par_jelek(szoveg), horgony) + sum(
                    B.par_darab(B.par_jelek(self.mai_en[k[0], x]), horgony) for x in tobbi)
                egyezik = len(helyek) == 1 or ossz == B.par_darab(B.par_jelek(szov), horgony)
            if len(jo) != 1 or not egyezik:
                ok = 'hu_hely_vagy_darabszam_elter'
                continue
            q = jo[0]
            if szures.kettozes(szov, q, q + len(resz[0]), *resz, r['sefaria_idezet']):
                ok = 'kettozes'
                continue
            pozik = B.elofordulasok(szov, resz[0])
            s = self.sor(r, lista.FORD, hk, 'forditas_hu', '%d/%d' % (pozik.index(q) + 1, len(pozik)), resz[0], resz[1], biz, indok,
                         'par=strong=%s|sorszam=%s#%s#%s' % (k + (elof, B.par_hash(regi, uj))))
            s['regi_proba'] = self.proba_mezo(s, szov, q, r['helyek'], kezi, indok, 'BDB %s' % k[0])
            s['cella_hash'] = B.cella_hash(c['forditas_hu'])
            if s['regi_proba'] is None:
                ok = 'hu_proba_nem_adhato'
                continue
            uj_szov = szov[:q] + resz[1] + szov[q + len(resz[0]):]
            hely = dict(szotar='BDB', entry_id=c['entry_id'], jelentes_szam=c['jelentes_szam'], mezo='forditas_hu')
            if kezi is not None and A.rov.veszit(k[0], uj_szov, **hely):
                ok = 'elo_rovidites_tanuja'
                continue
            self.magyar.append(s)
            self.eredmeny.append((hk, r['id'], 'magyar', r['fajta'], resz[0], resz[1], biz, indok))
            self.mai_hu[hk] = uj_szov
            A.rov.ir(k[0], uj_szov, **hely)
            self.utak[r['id']] |= {ut} | ({'hu_sorszam'} if len(helyek) > 1 else set())
            ok = None
        if ok and not self.utak.get(r['id']):
            self.kihagyott.append((r['id'], 'magyar', ok))


def hu_kint(W):
    """az alap.tsv sorai (id), amelyeknek csak a magyar párja ütközik a tiltólistával"""
    return {r['id'] for r in AL.t(W + AL.KI + 'elbiralt.tsv') if r['allapot'] == 'hu_kint'}


def epit(A, sorok, valasz, meres, proba=True, hu_kint=()):
    L = Lista(A, meres, hu_kint)
    for r in sorted(sorok, key=lambda r: (r['strong'], -int(r['sorszam']), -int(r['kezdet']))):
        L.egy(r, *valasz[r['id']], proba=proba)
    return L
