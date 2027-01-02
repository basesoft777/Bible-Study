# A Thayer hibás görög alakjai
*Gépi kivonat a repóból; a számok az eredeti fájl sorszámai. Hivatkozz így: eredeti fájl:sor.*

## A hét görög alak javítása tanúkkal (PR 1551; a táblázat három cellát ír alakonként)
strong=G5351|sorszam=2 | ἔθη | ἤθη | betucsere | TAGNT::1Kor 15:33::igazol::ἤθη ;; MACULA_GOROG::1Kor 15:33::igazol::ἤθη
strong=G5351|sorszam=2 | ἐφθειρα | ἔφθειρα | ekezet | LSJ::G5351::igazol::ἔφθειρα ;; LXX_OS::1Krón 20:1::igazol::ἔφθειραν
strong=G1311|sorszam=2 | διεφθειρα | διέφθειρα | ekezet | LSJ::G1311::igazol::διέφθειρα ;; LXX_OS::2Sám 11:1::igazol::διέφθειραν
strong=G1311|sorszam=2 | διεφθαρμενος | διεφθαρμένος | ekezet | LSJ::G1311::igazol::διεφθαρμένος ;; TAGNT::1Tim 6:5::igazol::διεφθαρμένων
strong=G1311|sorszam=2 | διεφθαρην | διεφθάρην | ekezet | LSJ::G1311::igazol::διεφθάρησαν ;; TAGNT::Jel 8:9::igazol::διεφθάρησαν
strong=G1941|sorszam=2 | ἐπεκαλεσα | ἐπεκάλεσα | ekezet | TAGNT::Mt 10:25::igazol::ἐπεκάλεσαν ;; MACULA_GOROG::Mt 10:25::igazol::ἐπεκάλεσαν
strong=G1941|sorszam=2 | ἐπικεκλητο | ἐπικέκλητο | ekezet | TAGNT::ApCsel 26:32::igazol::ἐπεκέκλητο ;; MACULA_GOROG::ApCsel 26:32::igazol::ἐπεκέκλητο

### eszkozok/folt_szamlalo.py:351-381
351: def thayer_ocr_itelet(gy):
352:     """Az ítélettábla (`adat/thayer_ocr_itelet.tsv`, SEMA 2.100): {kulcs `strong|sz|alak`: (ítélet, osztály)}. Szigorú: hibás
353:     fejléc, mezőszám, kulcs, ítélet, osztály (a `nincs` osztály csak a `nem_eldontheto` soré), üres indoklás/döntés-hivatkozás,
354:     hibás proveniencia és ismétlődő kulcs ValueError. A tábla előtti fán {}."""
355:     ut = os.path.join(gy, 'adat', 'thayer_ocr_itelet.tsv')
356:     if not os.path.isfile(ut):
357:         return {}
358:     sorok = tsv(ut)
359:     if not sorok or sorok[0] != OCR_ITELET_FEJLEC:
360:         raise ValueError('thayer_ocr_itelet.tsv: a fejléc nem %s' % '\t'.join(OCR_ITELET_FEJLEC))
361:     ki = {}
362:     for i, s in enumerate(sorok[1:], 2):
363:         if len(s) != len(OCR_ITELET_FEJLEC):
364:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: %d mező (kell %d)' % (i, len(s), len(OCR_ITELET_FEJLEC)))
365:         kulcs, itelet, osztaly, indok, dref, prov = s
366:         if not re.match(r'^G\d{4}\|sz\d+\|\S(.*\S)?$', kulcs):
367:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás kulcs %r' % (i, kulcs))
368:         if itelet not in OCR_ITELETEK:
369:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás ítélet %r' % (i, itelet))
370:         if osztaly not in OCR_OSZTALYOK or (itelet == 'nem_hiba' and osztaly == 'nincs'):
371:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás osztály %r (ítélet: %s)' % (i, osztaly, itelet))
372:         if not indok.strip() or not dref.strip():
373:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: üres indoklás vagy döntés-hivatkozás' % i)
374:         if prov != 'manual' and not prov.startswith('scope='):
375:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás proveniencia' % i)
376:         if kulcs in ki:
377:             raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: ismétlődő kulcs %s' % (i, kulcs))
378:         ki[kulcs] = (itelet, osztaly)
379:     return ki
380: 
381: 

### eszkozok/folt_szamlalo.py:397-421
397: def thayer_ocr_nyers_talalatok(gy):
398:     """A THAYER-FORRAS-OCR nyers találatai az ítélettábla nélkül, `szakasz: típus alak` sorokban. Részmérések: ismeretlen
399:     héber szóalak (Macula-ban nincs), nyers sorrendű futam (`futam`, T1), fordított pár (a nem nyers sorrendű futamokon),
400:     német „fi” a „fl” helyett, szó végi maqaf (`maqaf-vég`, `VEGI_MAQAF_RX`)."""
401:     alakok, parok = _macula_heber(gy)
402:     angol = thayer_angol(gy)
403:     jav = b78(gy)
404:     ki = []
405:     for k, hu in thayer_hu(gy).items():
406:         for t in [massalhangzo(t) for t in _heber_tokenek(hu)]:
407:             if heber_ismeretlen(t, alakok):
408:                 ki.append('%s %s: ismeretlen %s' % (k[0], k[1], t))
409:         nyers = heber_nyers_sorrendu_futamok(hu, angol_betujavitott(jav, k, angol.get(k, '')))
410:         for futam in nyers:
411:             ki.append('%s %s: futam %s' % (k[0], k[1], futam))
412:         for x, y in heber_forditott_parok(hu, parok, frozenset(nyers)):
413:             ki.append('%s %s: fordított %s %s' % (k[0], k[1], x, y))
414:         for m in VEGI_MAQAF_RX.finditer(hu):
415:             ki.append('%s %s: maqaf-vég %s' % (k[0], k[1], massalhangzo(m.group(0)[:-1]) + '־'))
416:         for m in re.finditer(r'német ([^)]*)', hu):
417:             for t in re.findall(r'[A-ZÄÖÜ][a-zäöüß]*fi[uü][a-zäöüß]*', m.group(1)):
418:                 ki.append('%s %s: %s' % (k[0], k[1], t))
419:     return ki
420: 
421: 

### eszkozok/folt_szamlalo.py:428-438
428: def thayer_ocr_jeloltek(gy):
429:     """(találat, állapot) párok: állapot None (hiba), 'NEM_HIBA' vagy 'NYITOTT' (az ítélettábla `nem_hiba`, ill.
430:     `nem_eldontheto` sora; a kulcs minden azonos alakú előfordulásra érvényes)."""
431:     itelet = thayer_ocr_itelet(gy)
432:     ki = []
433:     for t in thayer_ocr_nyers_talalatok(gy):
434:         i = itelet.get(thayer_ocr_kulcs(t))
435:         ki.append((t, {'nem_hiba': 'NEM_HIBA', 'nem_eldontheto': 'NYITOTT'}.get(i[0]) if i else None))
436:     return ki
437: 
438: 

### eszkozok/folt_szamlalo.py:439-448
439: def ok_thayer_forras_ocr(gy):
440:     """A digitális Thayer-forrás OCR- és írásirány-hibája, amely a magyar szövegbe is átment: héber szó, amely a Macula
441:     héber szóalakjai és lemmái között nem áll (כְּלָלָה a קְלָלָה helyett); két szomszédos héber szó fordított sorrendben
442:     (a Macula a fordított párt ismeri, az állót nem: „יְהוָה בְּשֵׁם קָרָא”); ≥2 szavas héber futam, amely betűre
443:     egyezik a nyers angol szakasz futamával, vagyis a forrás vizuális (fordított) sorrendje a magyarban megmaradt (`futam`);
444:     német szó „fl” helyett „fi”-vel („Verfiuchung”). Nem számít: az ítélettábla (`adat/thayer_ocr_itelet.tsv`, SEMA 2.100)
445:     `nem_hiba` sora; a `nem_eldontheto` sor a `nyitott` sorban áll (`nyitott_thayer_forras_ocr`)."""
446:     return [t for t, ok in thayer_ocr_jeloltek(gy) if ok is None]
447: 
448: 

### eszkozok/folt_szamlalo.py:449-453
449: def nyitott_thayer_forras_ocr(gy):
450:     """A `nem_eldontheto` ítéletű THAYER-FORRAS-OCR találatok név szerint (nem hiba és nem nulla, külön sor)."""
451:     return [t for t, ok in thayer_ocr_jeloltek(gy) if ok == 'NYITOTT']
452: 
453: 

### eszkozok/folt_szamlalo.py:689-765
689: def sece_betucsere_jeloltek(gy):
690:     """A SECE-HEBER-BETUCSERE jelöltjei rétegenként: (jelölt, kizárás oka vagy None) párok. Rétegek (a mintavétel,
691:     `naplok/F241_D20_team_jegyzetek/sece_betucsere/minta.tsv`; az integrátor döntése, 2026-12-12):
692:     S1 — a Macula-alak maga is a SECE-lista eleme: külön listatétel, nem betűcsere (mintán 12/12 nem_hiba);
693:     VALTOZAT — ו/י vagy ת/ה, a teljes Maculán igazolt helyesírási változat (`sece_valtozat`);
694:     BETUPAR — az egyetlen eltérő betűpár nem a legalább ötször javított párok egyike (ע/א, ב/ו, ט/ת, ס/ש), vagy a Macula-alak a הוא névmás: kizárt; BETUPAR-szomszéd után a következő egybetűs szomszéd jön;
695:     NEM_HIBA, NYITOTT — az ítélettábla (`adat/sece_betucsere_itelet.tsv`, SEMA 2.96; DT1171) `nem_hiba`, ill.
696:     `nem_eldontheto` sora; kulcs: (görög Strong, a SECE-elem nyers alakja, a Macula-alak mássalhangzói)."""
697:     javitas = sece_javitas_tabla(gy)
698:     itelet = sece_itelet_tabla(gy)
699:     # a Macula görög párja csak a segéden át (F240 L1, `lxx_strong_javitas`: a javítótábla cseréivel)
700:     sys.path.insert(0, os.path.join(ITT, 'eszkozok'))
701:     import lxx_strong_javitas as LXJ
702:     kd = os.path.join(gy, 'konkordancia')
703:     par = collections.Counter()
704:     lemma_strong = collections.defaultdict(set)
705:     for r, g, _javitva in LXJ.macula_tokenek(kd, LXJ.javitasok(gy)):
706:         l = massalhangzo(r['lemma'])
707:         if r.get('strong'):
708:             lemma_strong[l].add(r['strong'])
709:         if g:
710:             par[(g, l)] += 1
711:     gorog_lemmak = collections.defaultdict(set)
712:     for (g, l), _n in par.items():
713:         gorog_lemmak[g].add(l)
714:     rx = re.compile(r'\sHebrew:\s(.*?)\sDerivation:')
715:     ki = []
716:     for s in tsv(os.path.join(kd, 'SECE_G_teljes.tsv')):
717:         if len(s) < 3 or not re.match(r'^G\d{4}$', s[0]):
718:             continue
719:         m = rx.search(' ' + s[2] + ' ')
720:         if not m:
721:             continue
722:         # A javítás kulcsa a SECE-elem nyers alakja, NFC nélkül, ahogy a generátor hasonlít (B82): a csak NFC-ben
723:         # egyező kulcs nem számít javítottnak. Az NFC csak a javítás után, a Macula-összevetéshez kell.
724:         nyersek = [e.strip() for e in m.group(1).split(',')]
725:         # A generátor (`szotari.py` b28_sece) a javítás utáni nyers alakra egyedít: az ismétlődő elem egyszer számít.
726:         elemek, latott = [], set()
727:         for nyers in nyersek:
728:             jav = javitas.get((s[0], nyers), nyers)
729:             if jav and jav not in latott:
730:                 latott.add(jav)
731:                 elemek.append((nyers, nfc(jav)))
732:         lista = {massalhangzo(e) for _n, e in elemek}
733:         for nyers, elem in elemek:
734:             l = massalhangzo(elem)
735:             if not l or par[(s[0], l)]:
736:                 continue
737:             utolso_betupar = None  # a BETUPAR-ág továbbnéz: az utolsó ilyen szomszéd alakja (kapitány (i), 2026-12-20)
738:             for masik in sorted(gorog_lemmak[s[0]]):
739:                 if len(masik) == len(l) and sum(1 for a, b in zip(masik, l) if a != b) == 1:
740:                     elteres = [frozenset((a, b)) for a, b in zip(l, masik) if a != b]
741:                     if masik in lista:
742:                         ok = 'S1'
743:                     elif sece_valtozat(l, masik, lemma_strong):
744:                         ok = 'VALTOZAT'
745:                     # BETUPAR: csak a legalább ötször javított betűpárok maradnak jelöltek, és a הוא névmás nem
746:                     elif masik == 'הוא' or len(elteres) != 1 or elteres[0] not in SECE_BETUCSERE_PAROK:
747:                         ok = 'BETUPAR'
748:                     else:
749:                         ok = {'nem_hiba': 'NEM_HIBA', 'nem_eldontheto': 'NYITOTT'}.get(
750:                             (itelet.get((s[0], nyers, masik)) or ('',))[0])
751:                     jelolt = ('%s: %s ~ %s' % (s[0], nyers, masik), ok)  # nyers: az ítélettábla kulcsa
752:                     # Csak a BETUPAR-ág néz tovább (a kapitány (i) hatókör-döntése, 2026-12-20): a ciklus a következő
753:                     # egybetűs szomszédra lép. Minden más kód (S1, VALTOZAT, NEM_HIBA, NYITOTT, None) végleges.
754:                     if ok == 'BETUPAR':
755:                         utolso_betupar = jelolt
756:                         continue
757:                     ki.append(jelolt)
758:                     break
759:             else:
760:                 # egy szomszéd sem döntött: ha volt BETUPAR-szomszéd, az utolsó alakjával egy jelölt kerül be
761:                 if utolso_betupar is not None:
762:                     ki.append(utolso_betupar)
763:     return ki
764: 
765: 

### eszkozok/folt_szamlalo.py:922-930
922: def lsj_cimszo(szoveg):
923:     """A cella feje: a „a(z) X szócikke” utalásnál X, egyébként az első görög szó."""
924:     u = re.search(r'a\(z\) (%s) szócikke' % LSJ_GOROG_RX.pattern, szoveg)
925:     if u:
926:         return u.group(1)
927:     m = LSJ_GOROG_RX.search(szoveg)
928:     return m.group(0) if m else ''
929: 
930: 

### eszkozok/folt_szamlalo.py:931-959
931: def lsj_hibas_alak(alak, cimszo):
932:     """Igaz, ha a kötőjeles alak előtagja nem a címszó megfelelő eleje. LSJ-konvenció: a kötőjel utáni rész a címszó
933:     végét váltja. Hiba: (a) az előtag nem a címszó eleje; vagy (b) mássalhangzóval kezdődő végződés eleje (két betűje,
934:     ill. első betűje) a címszóban máshol áll, mint az előtag végén; vagy (c) magánhangzóval kezdődő végződés eleje az
935:     előtag betűit ismétli. Nem hiba: a több kötőjeles (szóelemző) alak, az
936:     egybetűs előtag mássalhangzó előtt, az igekötős alak egyszerű címszó szócikkében, és az az összetett, amelynek
937:     utótagja a címszóval kezdődik."""
938:     if alak.count('-') != 1:
939:         return False
940:     elotag, _k, veg = alak.partition('-')
941:     e, v, c = _lsj_alap(elotag), _lsj_alap(veg), _lsj_alap(cimszo)
942:     if not e or not v or not c:
943:         return False
944:     massal = v[0] not in 'αεηιουω'
945:     if len(e) == 1 and massal:
946:         return False
947:     if not c.startswith(e):
948:         return not (e in LSJ_IGEKOTOK or (len(e) >= 2 and len(v) >= 2 and c.startswith(v[:2])))
949:     n = len(e)
950:     if c[n:n + 2] == v[:2]:
951:         return False
952:     if not massal:
953:         # a végződés eleje az előtag végét ismétli („ἀπελευθερ-έρη”, „προνο-οίη”)
954:         return (len(v) >= 3 and e.find(v[:2], 1) >= 0) or (e[-1] == v[0] and c[n:n + 1] != v[0] and len(v) >= 3)
955:     if len(v) >= 2 and c.find(v[:2], 1) >= 0:
956:         return True
957:     return c[n:n + 1] != v[0] and c.find(v[0], 1) >= 0
958: 
959: 

### eszkozok/folt_szamlalo.py:960-980
960: def lsj_atiras_talalatok(gy):
961:     """[(strong, alak, címszó, szövegkörnyezet)] a teljes LSJ-adaton: a `LSJ_teljes.tsv` minden cellája és az
962:     `lsj_forras_javitas.tsv` `szoveg` mezője; egy hely (Strong + alak) egyszer."""
963:     cellak = []
964:     for s in tsv(os.path.join(gy, 'konkordancia', 'LSJ_teljes.tsv'))[1:]:
965:         cellak += [(s[0], x) for x in s[2:]]
966:     sorok = tsv(os.path.join(gy, 'adat', 'lsj_forras_javitas.tsv'))
967:     i_st, i_sz = sorok[0].index('strong'), sorok[0].index('szoveg')
968:     cellak += [(s[i_st], s[i_sz]) for s in sorok[1:] if len(s) > i_sz]
969:     ki = {}
970:     for st, szoveg in cellak:
971:         cimszo = lsj_cimszo(szoveg)
972:         hibak = [m for m in LSJ_KOTOJELES_RX.finditer(szoveg)
973:                  if m.group(0) != cimszo and lsj_hibas_alak(m.group(0), cimszo)]
974:         hibak += LSJ_BETA_SZAM_RX.finditer(szoveg)
975:         for m in hibak:
976:             korny = szoveg[max(0, m.start() - 70):m.end() + 70]
977:             ki.setdefault((st, nfc(m.group(0))), (st, m.group(0), cimszo, ' '.join(korny.split())))
978:     return sorted(ki.values())
979: 
980: 

### eszkozok/folt_szamlalo.py:1102-1122
1102: def kivetelek(gy, ok_id, igazolt=True):
1103:     """A kivétellista (`adat/hibaok_kivetel.tsv`, SEMA 2.93) kulcsai az adott okra (a számláló találat-azonosítójával pontosan
1104:     egyezők). `igazolt=True`: csak az igazolt `forras-egyedi` sorok (`osztaly`, kitöltött `besorolta`), ezek kerülnek ki a fő
1105:     értékből külön számként; `igazolt=False`: a többi, besorolatlan sor, amely a fő értékben marad (KI16-K; a szerkesztő,
1106:     2026-12-22: „Szerintem ez a cél megkerülése.”: a kivétel nem nulláz). Hiányzó tábla: nincs kivétel."""
1107:     ut = os.path.join(gy, KIVETEL_TABLA)
1108:     if not os.path.isfile(ut):
1109:         return set()
1110:     sorok = tsv(ut)
1111:     if not sorok:
1112:         return set()
1113:     fej = sorok[0]
1114:     ki = set()
1115:     for s in sorok[1:]:
1116:         d = dict(zip(fej, s))
1117:         jo = d.get('osztaly', '') == 'forras-egyedi' and d.get('besorolta', '').strip() not in ('', '-')
1118:         if d.get('ok_id') == ok_id and 'kulcs' in d and jo == igazolt:
1119:             ki.add(d['kulcs'])
1120:     return ki
1121: 
1122: 

### eszkozok/folt_szamlalo.py:1123-1132
1123: def kivetel_szetvalaszt(talalat, kulcsok):
1124:     """(fő találatok, kivételes találatok, elavult kivételkulcsok): a kivételes találat azonosítója pontosan egyezik egy
1125:     kivételkulccsal; az elavult kulcshoz nincs találat."""
1126:     fo = [t for t in talalat if t not in kulcsok]
1127:     kivett = [t for t in talalat if t in kulcsok]
1128:     elavult = sorted(set(kulcsok) - set(talalat))
1129:     return fo, kivett, elavult
1130: 
1131: 
1132: # Okok, amelyeknek a hibán kívül név szerinti nyitott tételük is van (nem hiba, nem nulla; DT1171).

### eszkozok/folt_szamlalo.py:1137-1178
1137: def main():
1138:     ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
1139:     ap.add_argument('--ok', choices=list(OKOK))
1140:     ap.add_argument('--gyoker', default=ITT)
1141:     ap.add_argument('--peldak', type=int, default=0)
1142:     ap.add_argument('--lista', action='store_true')
1143:     ap.add_argument('--teljes', action='store_true', help='KAROLI-SZOTARI-ALAK: a ragvizsgálat is a teljes táblán fut')
1144:     a = ap.parse_args()
1145:     if a.teljes and a.ok != 'KAROLI-SZOTARI-ALAK':
1146:         ap.error('A --teljes kapcsolóhoz a --ok KAROLI-SZOTARI-ALAK szükséges.')
1147:     if a.lista or not a.ok:
1148:         for k, f in OKOK.items():
1149:             print('%s\t%s' % (k, ' '.join(f.__doc__.split())))
1150:         return 0
1151:     gy = os.path.abspath(a.gyoker)
1152:     nyers = ok_karoli_szotari_alak(gy, teljes=True) if a.teljes else OKOK[a.ok](gy)
1153:     talalat, kivett, elavult = kivetel_szetvalaszt(nyers, kivetelek(gy, a.ok))
1154:     besorolatlan_kulcsok = kivetelek(gy, a.ok, igazolt=False)
1155:     _fo, besorolatlan, elavult_b = kivetel_szetvalaszt(nyers, besorolatlan_kulcsok)
1156:     elavult = sorted(set(elavult) | set(elavult_b))
1157:     for t in talalat[:a.peldak]:
1158:         print('  ' + t)
1159:     # A kivételes és az elavult sor a záró szám ELŐTT áll: a `folt_kapu.py --futtat` az utolsó egész számot olvassa.
1160:     print('kivétel (adat/hibaok_kivetel.tsv): %d' % len(kivett))
1161:     print('besorolatlan kivétel (a fő értékben marad): %d' % len(besorolatlan))
1162:     if elavult:
1163:         print('elavult kivétel: %d' % len(elavult))
1164:         for k in elavult[:a.peldak]:
1165:             print('  ' + k)
1166:     if a.ok == 'BDB-HIVATKOZAS-STRONG-NINCS':
1167:         for lap, n in bdb_hivatkozas_kuszobos_lapok(gy, talalat).items():
1168:             print('  küszöbös lap %s: %d találat (a lap Strongjain)' % (lap, n))
1169:     if a.ok in NYITOTT:
1170:         nyitott = NYITOTT[a.ok](os.path.abspath(a.gyoker))
1171:         for t in nyitott:
1172:             print('  nyitott: ' + t)
1173:         print('%s nyitott: %d' % (a.ok, len(nyitott)))
1174:     print('%s: %d' % (a.ok, len(talalat)))
1175:     print(len(talalat))
1176:     return 0
1177: 
1178: 

## Adatforrások a görög alakokhoz (fájl: adatsorok száma; fejléc)
adat/thayer_szakaszok.tsv: 17220; strong | sorszam | utvonal | jel | szoveg | illesztes | forras | forras_hash | proveniencia
Mérve most: a Thayer angol szakaszszövegében 69018 legalább négybetűs görög szó áll, ebből 7184 (4802 különböző alak) ékezet nélküli (éles, tompa vagy hajtott ékezet egy sincs). Ez jelöltszám, nem hibaszám: töredék, végződés és szándékosan ékezet nélküli alak is lehet.
Minta: ΑΡΓΩ, ΘΡΑΩ, Μελχισεδεκης, Σιδονιος, βεβαιω, γονατος, διαρησσων, διωδευον, θρεαρ, καταπονουμενος, κερματα, κυβη, μαστιγουσθαι, μυλικη, παραβ, πεμπταιοι, πληροι, προηρχομην, πυριπνευστος, σταδιοι, συνειπομην, σφρηγισσατο, τοπαζιος, φρωνημα, ψευδομαρτυριων, ἀναμερος, ἀνωρθωσα, ἀποκριτος, ἀυχμηρα, Ἀσπασια, ἐιδεια, ἐληι, ἐνσαρκωσις, ἐπεος, ἐριθια, ἐυσεβεως, Ἐπικουριος, ἰταλικον, ὀμματος, ὑπαρξοντα, ῾ρεφ᾿
konkordancia\LSJ_teljes.tsv
konkordancia\LXX_OS
konkordancia\LXX_hid_lezaras_2026-09-05.md
konkordancia\LXX_tobblet_szakaszok.tsv
konkordancia\LXX_versificacios_terkep.tsv
konkordancia\LXX_versszintu_parok.tsv
konkordancia\Macula_gorog.tsv
konkordancia\TAGNT_kivonat.tsv
konkordancia\TAGNT_valtozatok.tsv
konkordancia\TAHOT_TAGNT_README.md
