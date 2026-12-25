"""folt_par.py — a magyar pár kapujának foltrészei a `folt_ir.py`-hoz (F241 KI23.5; a gazda 2. döntése, 2026-12-24).

A `magyar_par.py` `KOD` utáni részét szó szerint a `beolvaszt.py`-ba emeli, és köré írja a kaput, a bukó próbákat és a
leírást. Fájlt nem ír."""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT


def csere(s, regi, uj):
    assert s.count(regi) == 1, (s.count(regi), regi[:100])
    return s.replace(regi, uj)


METODUSOK = '''    # --- magyar mért tanú csak angol párral (a gazda 2. döntése, 2026-12-24) ---------------------------------------
    def _par_feljegyez(self, sor, ck, szoveg, p):
        """A `lep` elején: a BDB angol szakasztábláját író csere (lehetséges pár) és a `_HU` tanús magyar csere feljegyzése."""
        tabla, i, mezo = ck
        if (tabla, mezo) == (ATEMELT.SZAKASZOK, 'szoveg'):
            t = self.tablak.tabla(tabla)
            strong, sorszam = t.cella(i, 'strong'), t.cella(i, 'sorszam')
            k = elofordulasok(szoveg, sor['regi'])
            self.en_parok[sor['azon']] = {
                'lanc': sor['lanc'], 'kulcs': 'strong=%s|sorszam=%s' % (strong, sorszam), 'strong': strong,
                'sorszam': sorszam, 'i': i, 'kn': '%d/%d' % (k.index(p) + 1, len(k)) if p in k else '',
                'hash': par_hash(sor['regi'], sor['uj']), 'cserek': (szoveg, p, sor['regi'], sor['uj']), 'sor': sor}
        elif (tabla, mezo) == (FORDITASOK, 'forditas_hu') and _HU_TANU_RX.search(sor['tanuk']):
            self.hu_parok[sor['azon']] = (sor, ck, par_valtozas(szoveg, p, sor['regi'], sor['uj']))
            self.par_kotes[sor['azon']] = self._par_keres(sor, ck, self.hu_parok[sor['azon']][2])[0]

    def _par_keres(self, sor, ck, valtozas):
        """(az angol pár azonosítója vagy None, az elutasítás oka vagy None). A pár az `indok` `par=` jele szerinti, ennek a
        láncnak élő angol cseréje; a jelet a kapu nem hiszi el: a Strongot, a szakaszt, a változást és a helyet maga méri."""
        k = kulcs_bont(sor['kulcs'])
        jelek = PAR_RX.findall(sor['indok'])
        if k.get('szotar') != 'BDB' or len(jelek) != 1:
            return None, 'a magyar mért tanúhoz a BDB celláján pontosan egy `par=<angol kulcs>#<k/n>#<hash>` jel kell az `indok`-ban'
        kulcs, kn, h = jelek[0]
        el, meg, horgony, n = valtozas
        if not (el or meg):
            return None, 'a magyar csere nem változtat héber szót, számot vagy könyvnevet'
        ok = 'nincs ilyen elfogadott, élő angol csere a láncban: %s %s' % (kulcs, kn)
        foglalt = {self.par_kotes.get(a) for a, x in self.hu_parok.items()
                   if a != sor.get('azon') and a not in self.visszavont and x[1] == ck}
        for azon, e in self.en_parok.items():
            if (e['lanc'], e['kulcs'], e['kn'], e['hash']) != (sor['lanc'], kulcs, kn, h) or azon in self.visszavont:
                continue
            t = self.tablak.tabla(ATEMELT.SZAKASZOK)
            utvonal = t.cella(e['i'], 'utvonal') if 'utvonal' in t.oszlop else ''
            if e['strong'] != k.get('strong'):
                ok = 'eltérő Strong: %s' % e['strong']
                continue
            if not par_szakasz_illik(k.get('jelentes_szam', ''), e['sorszam'], utvonal):
                ok = 'eltérő szakasz: a magyar %s, az angol sz%s' % (k.get('jelentes_szam'), e['sorszam'])
                continue
            if 'valtozas' not in e:
                e['valtozas'] = par_valtozas(*e['cserek'])
            v = e['valtozas']
            if (v[0], v[1]) != (el, meg):
                ok = 'eltérő héber/hivatkozás-változás: a magyar %s -> %s, az angol %s -> %s' % (el, meg, v[0], v[1])
                continue
            n2 = v[3]
            if k.get('jelentes_szam') == 'teljes':
                n2 += self._par_elotte(e['strong'], int(e['sorszam']), v[2])
            if n2 != n:
                ok = 'eltérő hely: a magyar cellában a %d., az angol szerint a %d. előfordulás' % (n + 1, n2 + 1)
                continue
            if azon in foglalt:
                ok = 'az angol pár ebben a magyar cellában már egy másik soré: %s' % azon
                continue
            return azon, None
        return None, ok

    def _par_elotte(self, strong, sorszam, horgony):
        """A Strong `sorszam` előtti angol szakaszaiban (kiinduló szöveg) álló horgonyok száma: a `teljes` magyar cellához."""
        if self._par_szakaszok is None:
            t = self.tablak.tabla(ATEMELT.SZAKASZOK)
            self._par_szakaszok = collections.defaultdict(list)
            for i in t.adat_sorok():
                self._par_szakaszok[t.cella(i, 'strong')].append((int(t.cella(i, 'sorszam')), i))
        ki = 0
        for s, i in self._par_szakaszok[strong]:
            if s < sorszam:
                if i not in self._par_jelek:
                    ck = (ATEMELT.SZAKASZOK, i, 'szoveg')
                    self._par_jelek[i] = par_jelek(self.eredeti[ck] if ck in self.eredeti else self.cellaertek(ck))
                ki += par_darab(self._par_jelek[i], horgony)
        return ki

    def par_vizsgal(self, sor, szoveg, p):
        """A beadás előtt: a `_HU` tanús magyar csere elutasításának oka, vagy None."""
        if (sor['tabla'], sor['mezo']) != (FORDITASOK, 'forditas_hu') or not _HU_TANU_RX.search(sor['tanuk']):
            return None
        baj = self._par_keres(sor, self.cellakulcs(sor), par_valtozas(szoveg, p, sor['regi'], sor['uj']))[1]
        return baj and 'mert_par: %s' % baj

    def par_bajok(self, angol_ok=None):
        """{magyar sorazonosító: ok} a lánc ÉLŐ `_HU` tanús soraira, a mai (végső) állapot szerint: visszavont vagy elbukó angol
        pár a magyar sort is jelzi. `angol_ok(naplósor)`: a tanúkapu az angol páron (utómérés)."""
        ki = {}
        for azon, (sor, ck, valtozas) in self.hu_parok.items():
            if azon in self.visszavont:
                continue
            en, ok = self.par_kotes.get(azon), None
            if en is None or en in self.visszavont:
                uj, ok = self._par_keres(sor, ck, valtozas)
                if uj is None and en is not None:
                    ok = 'az angol pár (%s) vissza van vonva' % en
                en = self.par_kotes[azon] = uj
            if en is not None and angol_ok is not None and not angol_ok(self.en_parok[en]['sor']):
                ok = 'az angol pár (%s) nem megy át a tanúkapun' % en
            if ok:
                ki[azon] = 'mert_par: %s' % ok
        return ki

    def fej_lep(self, sor):
'''


def kapu(s):
    """A `beolvaszt.py` (a `beolvaszt_egyenkent` többi cseréje után) a magyar pár kapujával."""
    with open(os.path.join(ITT, 'magyar_par.py'), encoding='utf-8') as f:
        kod = f.read().replace('\r\n', '\n').split('\n# --- KOD\n')[1]
    s = csere(s, '# A görög igekötők: közös tő csak az igekötőn TÚL számít',
              '# Magyar mért tanú (`…_HU`) csak elfogadott, élő angol párral (a gazda 2. döntése, 2026-12-24): a pár '
              'összevetése\n# a héber szavakon, a számokon és a könyvneveken.\n_HU_TANU_RX = re.compile(r\'(?:^| ;; )'
              '[A-Z0-9_]+_HU(?:@|::)\')\n' + kod + '\n\n# A görög igekötők: közös tő csak az igekötőn TÚL számít')
    # állapot
    a = s.index('class Allapot:')
    b = s.index('    def _alaki_mintak(self):', a)
    fej = s[a:b].rstrip('\n')
    s = s[:a] + fej + ('\n        self.en_parok, self.hu_parok, self.par_kotes = collections.OrderedDict(), '
                       'collections.OrderedDict(), {}\n        self._par_szakaszok, self._par_jelek = None, {}\n\n') + s[b:]
    s = csere(s, '    def fej_lep(self, sor):\n', METODUSOK)
    s = csere(s, """        cella = self.cellak.get(ck)
        if cella is None:
            cella = self.cellak[ck] = Cella(len(szoveg))
        if sor['fajta'] == 'csere':
""", """        cella = self.cellak.get(ck)
        if cella is None:
            cella = self.cellak[ck] = Cella(len(szoveg))
        if sor['fajta'] == 'csere':
            self._par_feljegyez(sor, ck, szoveg, p)
""")
    # beadás: a magyar sor elutasítása
    s = csere(s, """            sor = {o: r.get(o, '') for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                                             'proveniencia')}
""", """            baj = allapot.par_vizsgal(dict(r, lanc=lanc), szoveg, pozik[k - 1]) if kapu else None
            if baj:
                elutasitott.append((r, baj))
                continue
            sor = {o: r.get(o, '') for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                                             'proveniencia')}
""")
    # kiírás előtt: az új magyar sorok
    s = csere(s, """    a.idegen = idegen_hatasok(e.gyoker, e.naplo_ut, uj.alap, nevek)     # a naplók frissen olvasva
""", """    for azon, ok in a.par_bajok().items():
        if azon in ujak:
            raise Hiba('%s: a tanúkapun nem megy át (%s)' % (azon, ok))
    a.idegen = idegen_hatasok(e.gyoker, e.naplo_ut, uj.alap, nevek)     # a naplók frissen olvasva
""")
    # utómérés
    s = csere(s, """        szamok['tanu_bukott'] += len(szel)
        hibak += szel + x.fej_bajok(Tablak(gyoker))
""", """        szamok['tanu_bukott'] += len(szel)
        par = ['%s: tanúkapu: %s' % y for y in x.par_bajok(lambda s: _tanu(s, jegyzek, gyoker)[0]).items()]
        szamok['tanu_bukott'] += len(par)
        hibak += szel + par + x.fej_bajok(Tablak(gyoker))
""")
    # idegen lánc
    s = csere(s, """        ki += _szel_hibak(allapot) + allapot.fej_bajok(Tablak(gyoker))
""", """        ki += _szel_hibak(allapot) + allapot.fej_bajok(Tablak(gyoker))
        ki += ['%s: tanúkapu: %s' % y for y in allapot.par_bajok(lambda s: _tanu(s, jegyzek, gyoker)[0]).items()]
""")
    # visszajátszás parancs
    s = csere(s, """            _kiir_tovabbi(allapot.tovabbi)
            print('EGYEZIK: %d napló""", """            _kiir_tovabbi(allapot.tovabbi)
            par = [y for x in getattr(allapot, 'allapotok', [allapot]) for y in x.par_bajok().items()]
            for y in par:
                print('HIBA %s: %s' % y)
            if par:
                print('HIBA: %d magyar sornak nincs élő angol párja' % len(par))
                return 1
            print('EGYEZIK: %d napló""")
    return s


README = '''
**Magyar mért tanú (`NÉV_HU`): csak angol párral** (a gazda, 2026-12-24). Elfogadás feltétele, hogy ugyanennek a láncnak (a futásnak vagy a naplójának) legyen elfogadott, élő angol cseréje a `adat/bdb_szakaszok.tsv`-ben: ugyanaz a Strong, szakasz (`teljes` magyar cellánál a pár szakasza) és hely, ugyanaz a héber szó-, szám- és könyvnév-változás; egy angol sor egy magyar cellában egyszer pár. A magyar sor `indok`-ában: `par=<angol kulcs>#<k/n>#<sha1(regi TAB uj) első 12 jele>`; a kapu a jelet nem hiszi el, a feltételeket maga méri. Az angol sor álljon előbb. Okkód: `mert_par`. A visszajátszás és az utómérés a végső állapotot méri: visszavont vagy elbukó angol pár a magyar sort is hibának jelzi (előbb a magyart kell visszavonni, vagy az angolt újra beadni). A `BDB_VERS_IGEHELY_HU` ezen felül csak a zárt, egyenként átnézett lista (`egyenkent_atnezett.tsv`, F241-D86, F241-D96) „igazolt” során tanú, a mérésétől függetlenül; okkód: `mert_zart`.
'''


def readme(s):
    return csere(s, '\n## Alaki osztály: csere tanú nélkül\n', README + '\n## Alaki osztály: csere tanú nélkül\n')


TESZTEK = '''def test_y3f_magyar_par_kapu():
    """A `_HU` tanú csak elfogadott, élő angol párral: azonos Strong, szakasz, változás és hely; bukó próbák."""
    alap = dict(MAGABAN, nev='M1', csalad='m1')
    par = dict(alap, nev='M1_HU', tabla=F_, mezo='forditas_hu')
    en_t = 'see Gen 1:2; and Gen 1:2; end'
    hu_t = 'lásd 1Móz 1:2; és 1Móz 1:2; vége'
    bdb_k = lambda sz, js='sz1': 'szotar=BDB|strong=H0001|entry_id=H1|jelentes_szam=%s|mezo=forditas_hu' % js
    en_k = 'strong=H0001|sorszam=%s'
    with ideiglenes_repo() as g:
        _ir(g, BSZ_, [_sor('strong', 'sorszam', 'jel', 'szoveg'), _sor('H0001', '1', '', en_t), _sor('H0001', '2', '', en_t)])
        _ir(g, F_, [_sor('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo', 'forras_hash', 'forditas_hu'),
                    _sor('BDB', 'H0001', 'H1', 'sz1', 'forditas_hu', '-', hu_t),
                    _sor('BDB', 'H0001', 'H1', 'sz2', 'forditas_hu', '-', hu_t),
                    _sor('BDB', 'H0001', 'H1', 'teljes', 'forditas_hu', '-', hu_t + ' || ' + hu_t)])
        _mert_repo(g, alap, par)
        _ir(g, 'naplok/M/eredmeny.tsv', [_sor('kulcs', 'alak')] + [_sor(x, '1:3') for x in (
            en_k % 1, en_k % 2, bdb_k(1), bdb_k(1, 'sz2'), bdb_k(1, 'teljes'))])
        _git(g, 'add', '-A')
        _git(g, 'commit', '-q', '-m', 'alap')

        def en(sz=1, hely=1, uj='1:3', tanu='M1'):
            return dict(cs('1:2', uj, '%d/2' % hely, '%s@99.1::%s::igazol::1:3' % (tanu, en_k % sz), BSZ_, en_k % sz, 'szoveg'),
                        indok='teszt angol')

        def hu(k=None, hely=1, jel=None, n=2, uj='1:3'):
            k = k or bdb_k(1)
            indok = 'teszt magyar' + (' | par=%s#%d/2#%s' % (jel[0], jel[1], B.par_hash('1:2', '1:3')) if jel else '')
            return dict(cs('1:2', uj, '%d/%d' % (hely, n), 'M1_HU@99.1::%s::igazol::1:3' % k, F_, k, 'forditas_hu'),
                        indok=indok)

        def futtat(*sorok):
            _regi_listara(g, sorok)
            a = B.Allapot(B.Tablak(g))
            el = B.cserek_alkalmazasa(a, [dict(x, _sor=i) for i, x in enumerate(sorok, 2)], 'proba', 1,
                                      B.Jegyzek.betolt(g))[1]
            return a, [ok for _r, ok in el]

        def bukik(resz, *sorok):
            el = futtat(*sorok)[1]
            assert el and el[-1].startswith('mert_par') and resz in el[-1], el

        jo = hu(jel=(en_k % 1, 1))
        a, el = futtat(en(), jo)
        assert not el and not a.par_bajok(), el
        a, el = futtat(en(2), hu(bdb_k(1, 'teljes'), 3, (en_k % 2, 1), 4))      # `teljes`: a pár szakasza
        assert not el and not a.par_bajok(), el
        bukik('pontosan egy `par=', en(), hu())                                 # pár nélküli magyar sor
        bukik('nincs ilyen elfogadott', jo)                                     # nincs angol csere
        bukik('eltérő hely', en(), hu(hely=2, jel=(en_k % 1, 1)))               # eltérő hely
        bukik('eltérő szakasz', en(), hu(bdb_k(1, 'sz2'), jel=(en_k % 1, 1)))   # eltérő szakasz
        bukik('eltérő hely', en(2), hu(bdb_k(1, 'teljes'), 1, (en_k % 2, 1), 4))    # `teljes`: másik szakasz helye
        bukik('eltérő héber/hivatkozás-változás', en(), hu(jel=(en_k % 1, 1), uj='1:4'))
        el = futtat(en(tanu='NINCS'), jo)[1]                                    # elutasított angol pár
        assert len(el) == 2 and el[0].startswith('tanu_ismeretlen') and 'nincs ilyen elfogadott' in el[1], el
        a, el = futtat(en(), jo)                                                # egy angol sor egyszer pár
        assert 'egy másik soré' in a.par_vizsgal(dict(jo, lanc='proba'), hu_t, hu_t.index('1:2'))
        # Thayer-cella: a `_HU` tanú ott nem számít
        ok = B.tanu_itelet(hu(kulcs('G0001', 'sz1'), jel=(en_k % 1, 1)), B.Jegyzek.betolt(g), g)
        assert not ok[0] and ok[1].startswith('mert_hatokor'), ok
        a, el = futtat(en(), jo)                                                # elbukó angol pár (utómérés)
        assert list(a.par_bajok(lambda s: False).values())[0].startswith('mert_par: az angol pár')

        # beadás, majd a visszavont angol pár: az utómérés és a visszajátszás is jelzi a magyart
        var = cli(g, 'beolvaszt', csere_fajl(g, [en(), jo]), '--lanc', 'proba', '--ir')
        assert var[0] == 0, var
        n = os.path.join(g, 'naplok', 'BEOLVASZTAS', 'proba', 'naplo.tsv')
        for parancs in ('utomeres', 'visszajatszas'):
            var = cli(g, parancs, n)
            assert var[0] == 0, var
        var = cli(g, 'visszavon', n, B.Naplo.olvas(n).sorok[0]['azon'], '--indok', 'teszt', '--ir')
        assert var[0] == 0, var
        for parancs in ('utomeres', 'visszajatszas'):
            var = cli(g, parancs, n)
            assert var[0] == 1 and 'vissza van vonva' in var[1], var

'''
