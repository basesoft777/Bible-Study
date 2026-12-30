# A tizennégy ok számlálói
*Gépi kivonat a repóból; a számok az eredeti fájl sorszámai. Hivatkozz így: eredeti fájl:sor.*

### eszkozok/ki16_szamlalo/adat.py:1-330
1: #!/usr/bin/env python3
2: # -*- coding: utf-8 -*-
3: """
4: adat.py -- KI16.2: a 6 adat-eredetu ok lapszoveg-szamlaloja (F241 D53, KI16 terv 3. pont).
5: 
6: Az ok szamlaloja a KESZ LAP SZOVEGET nezi (`lexikon/<ID>_TUDOMANYOS.md`, soronkent), nem a tablat. A modul tiszta:
7: `talalatok(lap_id, szoveg)` nem hiv halot/DB-t es fajlt sem olvas; a hibalistakat modulszinten tolti be (egyszer, import-
8: kor, a repo gyokerehez viszonyitva, nem a CWD-hez). Kotelezo interfesz (a KI16.4 kapu importalja): `OK_IDK`, `talalatok`.
9: 
10: A hibat a lapon kerestem; a hiba alakjat a forras-helybol ertettem meg. Okonkent: a hiba alakja, a minta oka, a kizart
11: alpozitiv-osztaly.
12: 
13: K-INDOK (adat/jeloltek.tsv:660,661,693; adat/elutasitasi_okok.tsv:31,67)
14:   Hiba alakja: hibas kizarasi indok-szoveg a lapon. (1) A jeloltek.tsv:659 (1Kir 13:34) indoka, amelyben a vers tenyleg
15:   a „fold szineről” fordulatot tartalmazza, szo szerint at van masolva a :660 (1Kir 14:15-16) es :661 (2Kir 17:22-23)
16:   sorba, de azok a versek nem ezt a fordulatot mondjak (a 14:15 „erről a jó foldről”, a 2Kir 17:23 „foldjerol”) -> a lap
17:   738. es 740. sora. (2) A jeloltek.tsv:693 (1Moz 41:52) indoka szerint a קָרָא es a שֵׁם „nem egy szerkezetben” all, holott
18:   a 41:52 nevadas (a vers neve a קָרָא targya); a hamis indok az elutasitasi_okok.tsv:31 osszesito mintajan at kerul a lap
19:   409. soraba.
20:   Minta oka: az indok-mondat a (vers, szoveg) parhoz kotott: az 1Kir 13:34 sorban ugyanez a mondat IGAZ (737. sor), a
21:   tobbi csoporttag soraban az „egy versben, de nem egy szerkezetben” allitas lehet igaz. Ezert a minta a sor ELEJERE kotott
22:   `| <igehely> |` cella + a mondat egyutt.
23:   Kizart alpozitiv: az 1Kir 13:34 sor (igaz indok); a csoportcimke es az osszegzo tabla sora („A hivas es a nev nem egy
24:   szerkezetben | 21 | ...”, 147. es 392. sor): a cimke a tobbi 20 versre igaz marad, a 41:52 kikerulese utan is.
25:   (3) H6 (javitokor): a HAMART 795. sor (Jóel 1:10) „a fold gyaszol” sora a „...megnevezett bun es a lanc szava nelkul”
26:   cimkevel hamis (a TAHOT Jóel 1:10 tartalmazza az אֲדָמָה-t, H0127; elutasitasi_okok.tsv:67, jeloltek.tsv:927); a masik
27:   negy ilyen cimkejű vers (Jer 12:11, Jer 14:2, Hós 10:5, Ámós 1:2) igaz -> a minta a `| Jóel 1:10 |` cellahoz kotott.
28:   A H6 a vizsgalistan nincs (nem proba-sor).
29: 
30: THAYER-OCR (konkordancia/Thayer_teljes.tsv:2627 -> adat/forditasok.tsv:8053)
31:   Hiba alakja: a G2671 (κατάρα) Thayer-szocikk OCR-hibas angol szovege („near by God”; „opposed to εὐλογία to being cursed”,
32:   az eredetiben „near to a curse”, „opposed to εὐλογία; to be cursed”) hibas magyar forditast ad a lapon (1095. sor).
33:   Minta oka: az OCR-hiba a forditasba beolvadt, mondatreszletekke vaslt: a ket hibas magyar fordulat es a nyers OCR-token
34:   (`Verfiuchung`, fl -> fi) szo szerint rogzitve.
35:   Kizart alpozitiv: a hibas fordulatok csak a szocikk ezen mondataiban allnak, mashol nem ertelmesek.
36:   Biztossag: a `γῆ κατάρας ἐγγύς, Isten közelében` (H11) valodi hiba; a `szemben εὐλογία szóval: átkozottnak lenni`
37:   (H12) a szamlalo-ellenor szerint NEM ELDONTHETO (a nyomtatott Thayer-szoveg nincs a repoban; a nyers OCR szo szerinti,
38:   ertelmes forditasa) -- a vizsgalista resze, ezert marad.
39: 
40: L11-SORREND (adat/bdb_forras_javitas.tsv: `heber_sorrend` / `jelolt_marad` sorok)
41:   Hiba alakja: a BDB-forras tobbszavas heber futamainak szosorrendje fordit (a forrasban vizualis sorrend), a
42:   forras_javit.py csak azt a futamot javitja, amelynek a megforditott alakjat a TAHOT igazolja (`javitva`); a `jelolt_marad`
43:   sor forras_alakja valtozatlanul kerul a lapra (pl. `מִן־הָא ׳עָפָר` az `עָפָר מִן־הָא׳` helyett).
44:   A vizsgalista 7 sora a lapon szemmel talalt 7 hely; a TENYLEGES populacio nagyobb (ugyanazon sorokban tovabbi forditott
45:   futamok: pl. `רעה מַעֲשֵׂה`, `הים מי`), ezert a minta a tabla osszes alkalmas sorabol epul.
46:   Minta: a rogzitett kulcslista `naplok/KI16_meres/adat/l11_sorrend_kulcsok.tsv` (a `--epit-l11` allitja elo az
47:   adat/bdb_forras_javitas.tsv-bol): minden `heber_sorrend` / `jelolt_marad` sor forras_alakja, ahol a „heber Biblia nem
48:   dont” (egyik alak sem all / mindket alak all), >= 2 szoval (szo = >= 2 heber betu; az egybetus rovidites `׳א` nem szo),
49:   magan- es mellekhangzo-jelek nelkuli „csontvaz”-kulccsal (maqaf/rafe nelkul, a ד/ר osszevonva, mert a res_dalet javitas
50:   a lapon mar lefutott a tablasor forras_alakjan nem). A kulcs szohatarhoz kotott (elotte/utana nem heber betu); a
51:   kulcsok tartalmazasa (hosszabb futam resze) nem kulon talalat.
52:   Javitokor: (5) A gepi „hivatkozott TAHOT-versben a lap sorrendjeben allo” kizaras ALAPBOL KI (technikai dontes, a
53:   mero-gazda): a szamlalo-ellenor merese szerint a lazitott valtozat 13/325 erosen hibas kizarast adott (valodi forditott
54:   futamok: `המלך ׃חי ארני חי` 2Sam 15:21, `צר לא` Ezs 63:9 stb.), a szukitett (egesz TAHOT-morfema-hatarra igazitott szavak,
55:   rovidites csak elotagkent, forditott sorrend nelkul, res <= 12 betu; `illeszkedik`) is szivarog: mintan 5/56 (8,9%) erosen
56:   hibas, a 253 gepi kizartban legalabb 11 hibas (>= 4,3%). A kapu fo kockazata az alnegativ, ezert az `--epit-l11` alapbol
57:   semmit nem zar ki gepileg; a kod az opcionalis `--epit-l11 --kizar-elore` kapcsolo mogott maradt (kimenet:
58:   l11_kizart_elore.tsv; a repoban a gepi kizartak fajlja torolve). (5b) KIZARAS csak az EXPLICIT, kezzel igazolt lista
59:   (l11_kizart_kezi.tsv: kulcs, vers, miert): `בח ׳דבק` (2Kir 3:3), `׳וְשׁ אַרְצָה` (1Moz 38:9), `׳מש מטה` (Peld 15:24),
60:   `׳הש רים` (Jer 49:9) -- a sorrend a hivatkozott versben a lap sorrendje, csak a rovidites-jel (׳) csuszott el.
61:   (6) KI22.8, levalasztas a javitotablakrol: a kulcslista ROGZITETT PILLANATKEP, a meres bemenete. Sem a `talalatok`,
62:   sem a CLI nem olvassa a javitotablat, es nem veti ossze a listaval: adatvaltozas a mert szamot es a tesztet nem
63:   erinti. A fejlec forras-sha-ja csak proveniencia. A listat adatlanc NEM irja (mero-fajl: az E56 F6 nem engedi egy
64:   PR-ban a lapbemenettel); ujraepiteni mero-feladat (KI26.3): `--epit-l11`, atnevezett tablanal `--forras <ut>`.
65:   Kizart alpozitiv: (1) az `irasjel vagy sziglum a futamban` sorok (felsorolasok, pl. `שְׁמָא שֵׁם,`: a sorrend
66:   jelentestelen); (2) az egy szavas / egybetus rovidites-sorok (`׳א`, `׳י`); (3) minden kulcs, amely egy `javitva` sor
67:   javitott alakja vagy egy `valodi_sorrend` sor forras_alakja (ott a „megforditott” alak a helyes sorrend); (4) a
68:   szohatar-szabaly (`ישמח לב` nem talalat a `שמח לב` kulcsra).
69: 
70: L12-BETUCSERE (konkordancia/BDB_teljes_unabridged.tsv:6660,6966,7501)
71:   Hiba alakja: betucserés heber alak a BDB-szovegben, a lapra valtozatlanul atkerul: `אושׁ` (אִישׁ helyett, י -> ו),
72:   `וְקָרָזת` (וְקָרָאת helyett, א -> ז), `אַוְּכִּיר` (אַזְכִּיר helyett, ז -> ו), `קְלרא` (arami קְרָא, extra ל), `וִיפֵהַ` (Zsolt
73:   27:12, וִיפֵחַ helyett, ה -> ח), `בְּאֵשׁ` (Zsolt 118:12, כְּאֵשׁ helyett, ב -> כ), `מאת־שְׁמִי` (2Moz 20:24, אֶת־שְׁמִי helyett,
74:   betoldott מ) es tovabbi alakok (`מפגי`, `אֲוַמֵּר`, `וֶה` stb.).
75:   Minta (KI16.7-M: versszintu, nem alaklista): a lapon a heber futam MELLETT allo vershivatkozas TAHOT-versen kell ellenorizni
76:   (`_vers_talalatok`): egy szo (a futam szavai: a rovidites-jeles, a szogletes zarojeles es az egyetlen betus token nem szo)
77:   talalat, ha (1) a hivatkozott TAHOT-versben nincs meg (morfema-hatarra igazitva, 1-4 egymas utani morfema osszeolvasztva),
78:   (2) egyetlen betucserevel (`_L12_CSERE`: ה/ח, ב/כ, ו/ז, י/ו, א/ז, ג/נ, ז/ן, צ/ע, נ/ב) vagy egy betoldott מ elhagyasaval
79:   megvan a versben, ES (3) a futam egy MASIK szava (>= 2 betu) a versben pontosan megvan (horgony: igy a hivatkozas a futamra
80:   vonatkozik). A lapon kozismert, onmagaban letezo szo (`בְּאֵשׁ`) is talalat, ha a versben nincs meg es a csereje igen.
81:   Rogzitett alak csak ott marad, ahol versszintu ellenorzes nem lehetseges (`_L12_VERS_NELKUL`: arami / a lapon hivatkozas
82:   nelkuli fejlec-kivonatban allo alak); a lista nem bovul.
83:   Kizart alpozitiv: a TAHOT-ban nem tamasztott, de jo alakok (arami, kesei heber, tulajdonnev: nincs hivatkozas vagy nincs horgony);
84:   a javitott alak maga; az a szo, amely a versben megvan.
85:   Hatokor: `lap` (lapszoveget nez; a teljes forrason nem futtathato kozvetlenul: a lap sorai a forras kivonatai).
86: 
87: KI16.7-M, Opus 4-8. (2026-12-22): (4) a szoszintu `javitva` csere utani L11-kulcs orokli a forras-kulcs tanu-versét, es a
88: `valodi_sorrend` kulcs nem talalat ott sem, ahol a hivatkozott vers a lap sorrendjét igazolja; (5) a heber (MT) versszám a
89: `Karoli_versmegfeleltetes.tsv` `igehely_mt` oszlopan at a Karoli-vershez is vethető (Jób 41); (6) a tartomany (`65:11-15`) es a
90: lista (`65:11, 15`) minden verse szamit, a normalizaloban nem szereplő konyv (Sir, Bolcs, 1Makk) versszama nem orokli az elozo
91: konyvet; (7) a qere perpetuum (הִוא = היא) es a rogzitett lista kettos szamolasa; (8) L11: a futam utani hivatkozas-LANC
92: minden tagja vizsgalt (a tovabbiak csak a megforditott sorrend eseten talalat).
93: 
94: BDB-VERSHIV (BDB_teljes_unabridged.tsv:7327 Deut 4:28 -> 4:25; :7501 Gen 32:9 -> 32:29; Ezs 65:15, a lapon `vö. 65:11`)
95:   Hiba alakja: hibas vershivatkozas a BDB-szovegben; a lapon `5Móz 4:28 (+ a cselekedet igéje)`, `שִׁמְךָ 1Móz 32:8 (héber számozás:
96:   32:9)` es `vö. 65:11 (שֵׁם אַחֵר (sém achér))` (az Ezs 65:15 helyett).
97:   Minta (KI16.7-M: versszintu): a heber futam (a hivatkozas ELOTT, vagy a hivatkozas UTAN zarojelben) es a mellette allo
98:   hivatkozas osszevetese a TAHOT-verssel (`_vers_talalatok`): talalat, ha (1) a futam egyetlen szava sincs meg a hivatkozott versben
99:   (sem pontosan, sem azonos 3 betus elotaggal), (2) a futam MINDEN szava megvan EGY MASIK, a hivatkozottol >= 3 versre levo versben
100:   ugyanabban a fejezetben (a +1/+2 elteres a szamozasi rend: nem hiba), legfeljebb 3 ilyen vers van, es (3) a futam ritka
101:   (az egesz TAHOT-ban legfeljebb `_RITKA_VERS` versben all: a gyakori szo egy versszamnal nem bizonyit).
102:   Maradek rogzitett mondat: `5Móz 4:28 (+ a cselekedet igéje)` -- nincs mellette heber futam (a BDB „+ ige” megjegyzese), a TAHOT-tal
103:   nem vethető ossze; ugyanaz marad, mint volt.
104:   Kizart alpozitiv: 5Moz 4:28 mas kozegben; 1Moz 32:8 / 32:9 mas kozegben (Jakab imaja); olyan hivatkozas, amelynek versszama
105:   a TAHOT-ban nincs; szamozasi elteres (+1/+2).
106:   Hatokor: `lap` (a teljes forrason nem futtathato: a forras vershivatkozasai nem a lap futam+hivatkozas alakjaban allnak).
107: 
108: USZ-ONOMA (adat/lapgen_sablonok.tsv:622,917; eszkozok/lapgen/szamitas/szotari_karoli.py:138)
109:   Hiba alakja: az ISTENTISZT-lap ujszovetsegi sorainak `strong` mezojebol hianyzik a formula ὄνομα-tagja, ezert harom
110:   gepi mondat hamis allitast ir a שֵׁם-rol: (1) `a szonak a motivumban nincs ujszovetsegi parja, ezert egyezes nem
111:   varhato` (s4.p6.szo.nincs_par, 884. sor); (2) a Karoli-szavak tablaja `**nev** (16)` (az UJSZ-i versek nelkul; 1041.
112:   sor); (3) `nincs a fordulat szavat erinto valtozat` (s9.usz.valt.nincs.szopar, 1442. sor).
113:   Javitokor (kapitanyi dontes, D53 harom sablonmondata): az 1444. sor `csak a fordulat szavait erinto elteresek
114:   szerepelnek` allando modszertani labjegyzet (lapgen_sablonok.tsv:887), NEM talalat; a `--proba-ki15` az I26 sort akkor
115:   tekinti MEGTALALTnak, ha az 1442 talalat (PROBA_KIVETEL; a vizsgalista-fajl valtozatlan). A (1) mondat sablonvaltozatai
116:   (`s4.p6.szo.nincs_par(.helyek)`, `.ures(.helyek)`) mind `nincs ujszovetsegi parja` + `,` / `.` veggel: a `.ures` valtozat
117:   (`... nincs ujszovetsegi parja. Ezek gorog forditasat ...`) a ", ezert egyezes nem varhato" nelkul ugyanazt a hamis
118:   allitast irja -> szinten talalat (a `שֵׁם (sém)` szora kotve).
119:   Szabaly (KI22.17, adatbol; `formula_motivumok_szamol`): a lap motivuma formula-motivum, ha azonossag_tipusa formulaikus, van
120:   tobbtagu OSZ-strong-kombinacioja es van UJSZ-i sora (az UJSZ-i sorok strong-szamaitol fuggetlenul). A formula-sorok szama:
121:   a leggyakoribb tobbtagu kombinaciot hordozo OSZ-sorok. Formula-motivum lapjan lelet: (1) a `... a motívum N ószövetségi
122:   versében áll; a szónak a motívumban nincs újszövetségi párja` mondat barmely szora, ha N*2 > formula-sorok; (2) a
123:   `- **szó** (n) — …` sor, ha n*2 > formula-sorok, a Karoli-szavak blokk mas soraban van UJSZ-i igehely, ebben nincs; (3) a
124:   `nincs a fordulat szavát érintő változat` mondat (kuszob nelkul).
125:   Kizart alpozitiv: a nem formula-motivum lapja (pl. a HAMART-lap igaz mondatai); a ritkabb szo (N*2 <= formula-sorok);
126:   `nincs az itt vizsgalt szot erinto valtozat` (a szukitett mondat); `**szó**` sor UJSZ-i igehellyel.
127: 
128: Hasznalat: python eszkozok/ki16_szamlalo/adat.py --elonezet <mappa> [--lap HAMART-001 ...] [--tsv <ki>]
129:            [--proba-ki15 <ki15_leletek.tsv>] | --epit-l11 [--forras <tsv>] (a kulcslista ujraepitese)
130: """
131: import argparse
132: import hashlib
133: import os
134: import re
135: import sys
136: import unicodedata
137: 
138: if hasattr(sys.stdout, 'reconfigure'):
139:     sys.stdout.reconfigure(encoding='utf-8')
140: if hasattr(sys.stderr, 'reconfigure'):
141:     sys.stderr.reconfigure(encoding='utf-8')
142: 
143: REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
144: L11_LISTA = os.path.join(REPO, 'naplok', 'KI16_meres', 'adat', 'l11_sorrend_kulcsok.tsv')
145: L11_KEZI = os.path.join(os.path.dirname(L11_LISTA), 'l11_kizart_kezi.tsv')
146: FORRAS_JAVITAS = os.path.join(REPO, 'adat', 'bdb_forras_javitas.tsv')
147: LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
148: 
149: OK_IDK = ('K-INDOK', 'THAYER-OCR', 'L11-SORREND', 'L12-BETUCSERE', 'BDB-VERSHIV', 'USZ-ONOMA')
150: 
151: 
152: def _nfc(s):
153:     return unicodedata.normalize('NFC', s)
154: 
155: 
156: _TAG = re.compile(r'<[^>]*>')
157: _HEB = re.compile('[\u05d0-\u05ea]')
158: 
159: 
160: def _betu(c):
161:     return '\u05d0' <= c <= '\u05ea'
162: 
163: 
164: # ---------------------------------------------------------------------------------------------------------------------
165: # Csontvaz (L11): magan- es kozjegyek, maqaf, rafe, LRM/RLM nelkul; ד -> ר osszevonva; szokozfutam = 1 szokoz.
166: 
167: def _csontvaz(szoveg):
168:     """(csontvaz, idx): idx[i] = a csontvaz i. karakterenek helye a `szoveg`-ben."""
169:     ki, idx = [], []
170:     for i, c in enumerate(szoveg):
171:         for d in unicodedata.normalize('NFD', c):
172:             if unicodedata.combining(d) or d in '\u05be\u05bf\u200e\u200f\u200b':
173:                 continue
174:             if d.isspace():
175:                 if ki and ki[-1] != ' ':
176:                     ki.append(' ')
177:                     idx.append(i)
178:                 continue
179:             ki.append('\u05e8' if d == '\u05d3' else d)
180:             idx.append(i)
181:     return ''.join(ki), idx
182: 
183: 
184: def _szavak(kulcs):
185:     return [t for t in kulcs.split() if len(_HEB.findall(t)) >= 2]
186: 
187: 
188: def _l11_betolt():
189:     """A rogzitett kulcslista (modulszinten, egyszer): {az elso 3 karakter: [(kulcs, oszt, kivetel_versek), ...]}.
190:     `oszt`: egyik_alak_sem / mindket_alak (a vers nem dont) / valodi_sorrend (a kulcs egy vershez kotott kivetellel) /
191:     irasjel (irasjeles vagy sziglumos futam: csak a hivatkozott versben megforditva allo szavak talalat)."""
192:     if not os.path.isfile(L11_LISTA):
193:         return None     # a talalatok() hibaval all meg; a --epit-l11 elotte is futhat
194:     idx = {}
195:     with open(L11_LISTA, encoding='utf-8') as f:
196:         fej = None
197:         for sor in f:
198:             sor = sor.rstrip('\n')
199:             if not sor or sor.startswith('#'):
200:                 continue
201:             if fej is None:
202:                 fej = sor.split('\t')
203:                 continue
204:             p = sor.split('\t')
205:             oszt = p[3] if len(p) > 3 else ''
206:             kiv = frozenset(x for x in (p[4].split(';') if len(p) > 4 else []) if x)
207:             idx.setdefault(p[0][:3], []).append((p[0], oszt, kiv))
208:     for lista in idx.values():
209:         lista.sort(key=lambda x: len(x[0]), reverse=True)
210:     return idx
211: 
212: 
213: _L11_IDX = _l11_betolt()
214: 
215: # ---------------------------------------------------------------------------------------------------------------------
216: # Rogzitett mintak (a lap tag-mentes, NFC szovegere)
217: 
218: _KINDOK_MINTAK = (
219:     (('1Kir 14:15-16', '2Kir 17:22-23'), _nfc('a „föld színéről” fordulat itt a szövetségi rendben áll')),      # H5
220:     (('1Móz 41:52',), _nfc('egy versben áll, de nem egy szerkezetben')),                                       # I6
221:     (('Jóel 1:10',), _nfc('megnevezett bűn és a lánc szava nélkül')),                                          # H6
222: )
223: 
224: _THAYER = tuple(_nfc(x) for x in (
225:     'γῆ κατάρας ἐγγύς, Isten közelében',
226:     'szemben εὐλογία szóval: átkozottnak lenni',
227:     'Verfiuchung',
228: ))
229: 
230: # L12: versszinten NEM ellenorizheto alakok (KI16.7-M): arami (nincs TAHOT-vers) vagy a lapon hivatkozas nelkuli fejlec-kivonatban
231: # allo alak. A lista nem bovul; minden mas L12-hely a `_vers_talalatok` versszintu ellenorzesebol jon.
232: _L12_VERS_NELKUL = tuple(_nfc(x) for x in (
233:     'קְלרא',        # arami, a TAHOT-ban nincs (ISTENTISZT 709)
234:     'וְקָרָזת',       # fejlec-kivonat, a hivatkozas levagva (ISTENTISZT 714)
235:     'בְּאָוְבֵי',     # fejlec-kivonat (753)
236:     'הִןכִּיר',       # hivatkozas nelkuli felsorolas (831)
237:     'עְבָאוֺת',      # a futam egyetlen teljes szava: nincs horgony (831)
238:     'עָשָׂח',        # egy szavas futam: nincs horgony (HAMART 1709)
239: ))
240: _L12_RE = re.compile('(?<![\u0590-\u05ff])(?:' + '|'.join(re.escape(a) for a in _L12_VERS_NELKUL) + ')(?![\u0590-\u05ff])')
241: 
242: # BDB-VERSHIV: a kotott mondat (nincs mellette heber futam: a TAHOT nem vethető ossze vele)
243: _VERSHIV = (
244:     re.compile(re.escape('5Móz 4:28 (+ a cselekedet igéje)')),
245: )
246: 
247: _USZ_NEV = re.compile(r'(?:[\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff]+ \([^()]*\) )?a motívum (?:[^;]{0,60}?[^\d\s;] )?'
248:                       r'(\d[\d \u00a0\u202f]*?) ószövetségi versében áll; '
249:                       r'a szónak a motívumban nincs újszövetségi párja[,.]')
250: _USZ_MONDATOK = ('nincs a fordulat szavát érintő változat',)
251: _USZ_NEV_SOR = re.compile(r'^- \*\*[^*]+\*\* \((\d[\d \u00a0\u202f]*)\) — ')
252: MOTIVUMOK_UT = os.path.join(REPO, 'adat', 'motivumok.tsv')
253: ELOFORDULAS_UT = os.path.join(REPO, 'adat', 'elofordulasok.tsv')
254: _FORMULA = None
255: _UJSZ_KONYV = re.compile(r'(?<![\w])(?:Mt|Mk|Luk|Ján|ApCsel|Róm|[12]Kor|Gal|Ef|Fil|Kol|[12]Thessz|[12]Tim|Tit|Filem|Zsid|Jak|'
256:                          r'[12]Pét|[123]Ján|Júd|Jel) \d+:\d+')
257: _SOR_CELLA = re.compile(r'^\| ([^|]+?) \|')
258: 
259: 
260: def _kivag(plain, a, b):
261:     s = plain[a:b].replace('\t', ' ').strip()
262:     return s if len(s) <= 160 else s[:157] + '...'
263: 
264: 
265: _L11_KOZ = re.compile('^[\\s\u200e\u200f,;:.)\\]]*$')
266: 
267: 
268: _L11_LANC = re.compile('^(?:[\\s\u200e\u200f,;.]|\\([^()\u0590-\u05ff]*\\)|vö\\.|és|l\\.)*$')
269: 
270: 
271: def _kovetkezo_refek(plain, poz, tavol=False):
272:     """A `poz` utan allo vershivatkozas-LANC: csoportonkent a versek listaja ([] ha nincs). Az elso hivatkozas elott alapbol
273:     csak szokoz/LRM/irasjel lehet (kozvetlenul mellette all); `tavol`: barmilyen nem heber szoveg (pl. magyar forditas)
274:     lehet koztuk, de heber betu nem. A tovabbi hivatkozasok irasjellel / zarojeles megjegyzessel fuzodnek."""
275:     ki, vege = [], None
276:     for s, e, _v, versek in _refek(plain):
277:         if vege is None:
278:             if s < poz:
279:                 continue
280:             koz = plain[poz:s]
281:             if not (not _HEB.search(koz) if tavol else _L11_KOZ.match(koz)):
282:                 break
283:         elif not _L11_LANC.match(plain[vege:s]):
284:             break
285:         ki.append(versek)
286:         vege = e
287:     return ki
288: 
289: 
290: def _megforditva(szavak, v):
291:     """A `v` versben a `szavak` megforditva allnak, a lap sorrendjeben nem."""
292:     return _halmaz(v) is not None and _lanc(szavak[::-1], v) and not _lanc(szavak, v)
293: 
294: 
295: def _l11_hibas_hivatkozas(plain, poz, oszt, kulcs, kiv):
296:     """Vershez kotott / irasjeles kulcs: hiba-e a futam a mellette allo hivatkozas-lanc valamelyik verseben?"""
297:     lanc = _kovetkezo_refek(plain, poz)
298:     if kiv and not lanc:
299:         lanc = _kovetkezo_refek(plain, poz, tavol=True)
300:     if not lanc:
301:         return False        # hivatkozas nelkul nem eldontheto
302:     szavak = _kulcs_szavai(kulcs)
303:     if oszt == 'irasjel':
304:         return len(szavak) >= 2 and any(_megforditva(szavak, v) for g in lanc for v in _jeloltversek(g))
305:     elso = _jeloltversek(lanc[0])
306:     if not any(v in kiv or (len(szavak) >= 2 and _lanc(szavak, v)) for v in elso):
307:         return True         # az elso hivatkozott vers nem tanu es a lap sorrendjet sem igazolja
308:     return len(szavak) >= 2 and any(_megforditva(szavak, v) for g in lanc[1:] for v in _jeloltversek(g) if v not in kiv)
309: 
310: 
311: def _kulcs_szavai(kulcs):
312:     """A kulcs teljes szavai (a rovidites-jeles / 1 betus token nem szo), a lap sorrendjeben, a vers-csontvaz alakjaban."""
313:     return [w for w in (_heb(t) for t in kulcs.split() if '\u05f3' not in t and "'" not in t) if len(w) >= 2]
314: 
315: 
316: def _l11_talalatok(plain):
317:     if _L11_IDX is None:
318:         raise FileNotFoundError('hianyzik az L11 kulcslista: %s (python eszkozok/ki16_szamlalo/adat.py --epit-l11)'
319:                                 % L11_LISTA)
320:     s, idx = _csontvaz(plain)
321:     tal = []
322:     for p in range(len(s)):
323:         jel = _L11_IDX.get(s[p:p + 3])
324:         if not jel:
325:             continue
326:         if _betu(s[p]) and p > 0 and _betu(s[p - 1]):
327:             continue
328:         for k, oszt, kiv in jel:
329:             if not s.startswith(k, p):
330:                 continue

### eszkozok/ki16_szamlalo/generator.py:1-150
1: """KI16.1 — a 7 generátor-ok lapszöveg-számlálója (F241 D53, `naplok/F241_KI16_TERV_2026-12-21.md` 3. pont).
2: 
3: A számláló a KÉSZ LAP SZÖVEGÉT (`lexikon/<ID>_TUDOMANYOS.md`) olvassa soronként, nem a táblát és nem a generátort:
4: az ok MINDEN előfordulását keresi, nem csak a vizsgalista idézeteit (`naplok/KI16_meres/ki15_leletek.tsv`, a teljességi
5: mérce). A minta az ok oka szerint készült (a hiba a generátorban vagy a sablonban van), nem a vizsgalista szövege szerint;
6: a találat a lapon valódi hiba legyen: ahol a lap maga nem bizonyítja a hibát, ott nincs találat (ez az álnegatív kockázat,
7: okonként lent). Kimenet: `talalatok(lap_id, szoveg)` -> [(ok_id, sor_szam (1-tol), idezet)], tiszta függvény.
8: 
9: Közös szabály: a HTML-megjegyzések (`<!-- ... -->`, a kimenetben rejtett proveniencia-szöveg) a keresésnél üresek
10: (a sorszám megmarad); a találat idézete a lap sora vagy mondata, whitespace-egységesítve.
11: 
12: Az okok (hiba alakja · a minta oka · kizárt álpozitív-osztály · az álnegatív kockázat)
13: 
14: KI-ATLAG (`lapgen/megjelenites/md/kizart.py:138,145`)
15:   Hiba alakja: a 3. szakasz „A motívum minden helyére átlagosan N vizsgált vers jut.” mondatának N-je nem az 1.3 pont
16:   „Megvizsgált versek összesen” számából számolódik, hanem `egyen+csoport+nyitva`-ból (a bent lévő versek nélkül):
17:   HAMART 1784/49 = 36 a 1840/49 = 38 helyett.
18:   Minta: a mondat N-jét a lap saját 1.3 táblájából újraszámolja: T = „Megvizsgált versek összesen” sor, H = „A motívumhoz
19:   tartozik” sor „<H> igehely” része; várt = round(T/H). Találat, ha N != várt (a generátor is `round`-ot használ), vagy ha a
20:   mondat áll, de T vagy H nem olvasható ki (ellenőrizhetetlen átlag-állítás: a hibakapu inkább zajos, mint néma).
21:   Kizárt álpozitív: a helyes N-ű mondat (a javítás után is a lapon maradhat); ha a mondat nem áll a lapon (TEREMT-001:
22:   KIZART_ATLAG_HATAR alatt nincs), nincs találat.
23:   Álnegatív kockázat: ha a javítás az 1.3 tábla szövegét átírja, a mondat ellenőrizhetetlenné válik és találat lesz
24:   (ez szándékos: a számláló és a kapu együtt igazodik).
25: 
26: EREDET-SZURO (`lapgen/bemenet/szo_eredet.py:41,99-104`)
27:   Hiba alakja: „Thayer megjegyzést fűz hozzá, de abból az eredet nem olvasható ki biztosan.” (`Hallgatas.SZURT`), holott a
28:   Thayer-szócikk nyelvi bevezetője a lapon ugyanott megnevezi az eredetet: a `_GOROG_ELEJE` a zárójel elején csak
29:   vesszős felsorolást enged, a kötőszavas („κατά és ἄρα, vö. …”, angolul „and”/„or”) alakot nem, pedig az a Strong
30:   származtatását (κατα, αρα) szó szerint megerősíti.
31:   Minta: a „**szó (átírás)** · eredete: Strong szerint: <szavak> · Thayer megjegyzést fűz hozzá …” sor; a lemmához tartozó
32:   „##### G… — <szó (átírás)> · Thayer-szótár” fejezet első „A szócikk nyelvi bevezetője.” sorának első zárójele; találat, ha
33:   ez kötőszó (és/vagy/and/or) nélküli vagy kötőszavas görög szavak felsorolásával kezdődik, amelynek legalább egy kötőszava
34:   van, a felsorolást vessző/pontosvessző/zárás követi, és a szavak (ékezet és kisbetű nélkül) pontosan a Strong-származtatás
35:   szavai.
36:   Kizárt álpozitív: az a Thayer-megjegyzés, amelynek zárójele nem szólista (pl. „ἐπικαταράομαι átkot mondani …”,
37:   „a ὁ βύσσος = βυθός szóból”), vagy amely nem a Strong szavait adja: ott a „nem olvasható ki biztosan” igaz. Az LSJ- és a
38:   Strong-változat (Az LSJ megjegyzést …; Strong megjegyzést …) sem találat: a lapon nincs forrás, amelyből a hiba igazolható.
39:   Álnegatív kockázat: az a Thayer-fej, amely más (nem a fenti) okból szűrődik ki, itt nem számít.
40: 
41: F-TART (`adat/lapgen_sablonok.tsv:476` <- `lapgen/megjelenites/md/kartya.py:159`)
42:   Hiba alakja: „Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: <hely>.” (`s4.p2.helyein.tartomany`),
43:   holott ugyanaz a kártya „ⓘ Megjegyzés: <hely>: a BDB a helyet nem önállóan idézi, hanem a <szakasz> szakaszban az …
44:   verstartomány belsejében” sorral megnevezi a szakaszt: a hely a tartományon át jelentésponthoz köthető.
45:   Minta: a mondat (két találat-sor: maga a mondat, és a mondatot a lapon megcáfoló „Megjegyzés” sor, a mondatot követő
46:   legközelebbi, ugyanarra a helyre; ha nincs, a lap első ilyen sora). A mondat versei vesszővel, pontosvesszővel vagy
47:   „és”-sel választódnak el, és a könyvnév nélküli rövid alak az előző elem könyvnevét örökli („1Móz 4:26, 12:8” -> 12:8
48:   = 1Móz 12:8; „Sof 1:3; Ez 2:1”); a Megjegyzés-sor listajeles („- *ⓘ …”) is lehet. A Megjegyzés-sor önmagában nem találat: csak a
49:   cáfolt mondat mellett az (a mondat javítása után nem marad hiba).
50:   Kizárt álpozitív: a „Megjegyzés” sor mondat nélkül; a tartományt a lábjegyzetben/megjegyzésben említő szöveg
51:   („csak az 1Kir 18:24–25 tartományban idézi”); a KU6-ba sorolt „—” cella.
52:   Álnegatív kockázat: ha a javított mondat más szavakkal ugyanezt mondja, a számláló nem látja (a javított alak a
53:   „jelentésponthoz nem köthető” szó nélkül áll).
54: 
55: OSHL-BDB (`lapgen/bemenet/szo_eredet.py:216-224`)
56:   Hiba alakja: „A BDB szerint a gyöke: <gyök>” — de a gyök az OSHL adata (`Forras.BDB_GYOK` az OSHL-sorból), és a lap
57:   4.7 pontja a BDB-szócikkből mást ad: HAMART 2061 „gyök (√): דם”, 2107 „A BDB szerint a gyöke: אדם”.
58:   Minta: „A BDB szerint a gyöke: <R>” sor és ugyanazon szó (félkövér „szó (átírás)”) „gyök (√): <Y>” sora a lapon; találat,
59:   ha R mássalhangzó-váza (nikud, kantilláció nélkül, véglegesek egységesítve) nincs a Y héber szavainak vázai között
60:   (ha Y-ban nincs héber szó, akkor ha a két szöveg eltér). Ha a BDB-szócikk héber gyököt ad, az állított gyök pedig
61:   nem héber („A BDB szerint a gyöke: ismeretlen”), az is eltérés, tehát találat.
62:   Kizárt álpozitív: ahol a BDB-gyök és az állított gyök megegyezik (שֵׁם: „ismeretlen” mindkét helyen); ahol a lapon a szóhoz
63:   nincs „gyök (√)” sor, a mondat nem cáfolható (a forrásnév-tévesztés ott is fennállhat; ez az álnegatív kockázat).
64: 
65: LXX-TOCSALAD (`lapgen/bemenet/hatastortenet.py:396`, `lapgen/szamitas/hatastortenet.py:393`)
66:   Hiba alakja: „Septuaginta: a vizsgált verseken kívüli N versből M versben (P%) is ez a szó áll” — az M a szócsaládé
67:   (a ἁμαρτ-/ἀδικ- tőcsalád minden lemmájával), a mondat egy szót állít („ez a szó”); a „szócsalád” változat csak több
68:   lemmánál jelenik meg.
69:   Minta: a Septuaginta-oszlop egyetlen görög lemmát mutató, „is ez a szó áll” mondatú sora; ugyanazon héber szó 4.6
70:   „A legerősebben társuló szavak” sora a lapon ugyanennek a görög lemmának a Septuaginta-beli versszámát (X; az az egész
71:   Septuagintára, a vizsgált versekkel együtt, szó szerint a lemmára) adja; találat, ha M > X (a szó szerinti előfordulás
72:   nem érhet el M verset).
73:   Kizárt álpozitív: M <= X (γῆ: 188 a 200-ból); több lemmás sor (az más változat); ha a lemma nincs a 4.6 felsorolásban, a
74:   szám nem cáfolható. Álnegatív kockázat: a tőcsalád-szám olyan, hogy M <= X, mégis több szóé: ezt a lapból nem lehet
75:   bizonyítani.
76: 
77: LXX-TOKEN (`lapgen/szamitas/lxx.py:203`)
78:   Hiba alakja: az 5. szakasz (Ókori fordítások, LXX-híd) „Igehely (Károli) | Septuaginta-igehely | Héber kulcsszó | …”
79:   táblájának héber tokenje nem a formula tokenje: a vers két azonos lemmájú tokenjéből az utolsót adja (`utolso=True`):
80:   Jóel 2:32 `קֹרֵֽא (kóré)` a formula `יִקְרָ֛א (jikrá)` helyett.
81:   Minta: a tábla sorának héber tokenjét összeveti ugyanannak az igehelynek a 3. szakasz igehely-táblájában
82:   („| [<vers>](#ige-…) | <szöveg> — <HÉBER (átírás)>; … |”) szereplő héber tokenjeivel (mássalhangzó-váz); találat, ha
83:   egyikkel sem egyezik ÉS valamelyikkel ugyanaz a gyök. „Ugyanaz a gyök” (betű-alapú, a lap nem ad a tokenhez lemmát,
84:   a számláló tiszta függvény): a nyers vázak (a végleges ם ך ן megtartva) törzsei egyeznek: legfeljebb 3 névelő/elöljáró-
85:   előtag (ו ה ב כ ל מ) lehántva, utána legfeljebb egy végződés (ה ת תי תם נו ך ו ים ות ין ם) lehántva, a törzs legalább 3
86:   betű; a törzsben a ו/י magánhangzó-betű nélküli alak is törzs (ארור ~ ארורה ~ ארר; קרא ~ קראתי). A tökéletlen ige
87:   előtagját (י ת א נ) csak akkor hántja le, ha a hosszabb token így (a névelő/elöljáró lehántása után) 4+ betű és a
88:   lehántott törzs egyezik a másik, rövidebb és előtag nélküli token törzsével (קרא ~ יקרא ~ ויקרא).
89:   Más gyökű szó ugyanabban a versben nem találat (HAMART: אֲרוּרָה az igehely-táblában álló הָֽאֲדָמָה mellett; אדם ~ האדמה,
90:   mert a ם végleges, az אדמ-é nem; השמים ~ מים, mert a ש nem előtag). Kivétel: véletlen egybeesés lehetséges, ha két
91:   különböző szó törzse a lehántás után betűre azonos (pl. az ה végződés lehántása); a valódi lapokon ez nem fordult elő.
92:   Álnegatív kockázat (gyenge gyökök): III-ה: עָשָׂה ~ וַיַּעַשׂ; I-נ: נָתַן ~ וַיִּתֵּן; üreges: שׂוּם ~ וַיָּשֶׂם (a törzsek
93:   nem egyeznek: a lehántás nem állítja vissza a hiányzó gyökbetűt); a ש előtagú (שֶׁ-) alak és a két végződés együtt
94:   (pl. ים + személyrag) sem; a végleges betű miatt a ragozott és a ragtalan alak sem egyezik (שלום ~ שלומו).
95:   Kizárt álpozitív: az az igehely, amely az igehely-táblában nincs meg (nincs mivel összevetni); a nikud, a hangsúly és a
96:   véglegesek különbsége.
97: 
98: NEV-DOMAIN (`lexikon_general.py:680-681`, `nyilt_mag_export.py:47,54`, `nevelo.py`, `nyilt_mag_szovegek.py`)
99:   Hiba alakja: a lap a lexikon nevét vagy domainjét nem a „Biblia-Lexikon” (angolul „Bible Lexicon”) és a biblialex.org
100:   alakban írja (a „Hogyan idézd” sor; korábban „Logosz-lexikon”, logoszlexikon.hu).
101:   Szabály (KI22.17): (a) a „**Hogyan idézd.**” bekezdésben a dőlt kiadványcím csak a fenti két név, a webcímek hosztja csak
102:   biblialex.org vagy doi.org lehet; (b) bárhol: „lex”-et tartalmazó hoszt vagy domain, amely nem biblialex.org; (c) a régi
103:   „Logosz-lexikon” névalak bárhol. Egy sor egy lelet.
104:   Kizárt álpozitív: a „logosz” szó önmagában, a fájlnevek (a domain-vizsgálat ismert végződésekre szűkül), a HTML-megjegyzés.
105:   Álnegatív kockázat: séma nélküli domain a felsoroltaktól eltérő végződéssel; nem dőlt, nem a régi alakú téves cím.
106: """
107: import argparse
108: import os
109: import re
110: import sys
111: import unicodedata
112: 
113: if hasattr(sys.stdout, 'reconfigure'):
114:     sys.stdout.reconfigure(encoding='utf-8')
115: if hasattr(sys.stderr, 'reconfigure'):
116:     sys.stderr.reconfigure(encoding='utf-8')
117: 
118: OK_IDK = ('KI-ATLAG', 'EREDET-SZURO', 'F-TART', 'OSHL-BDB', 'LXX-TOCSALAD', 'LXX-TOKEN', 'NEV-DOMAIN')
119: LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
120: 
121: _HEBER = '\u0590-\u05ff\ufb1d-\ufb4f'
122: _GOROG = '\u0370-\u03ff\u1f00-\u1fff'
123: _SZAMKAR = r'\d \u00a0\u202f'          # a számjegy és a ezres tagoló (szóköz, nbsp, keskeny nbsp)
124: _HEBER_RX = re.compile('[%s]+' % _HEBER)
125: _GOROG_RX = re.compile('[%s]{2,}' % _GOROG)
126: _VEGLEGES = str.maketrans('ךםןףץ', 'כמנפצ')
127: _KOTOSZO = r'(?:és|vagy|and|or)'
128: 
129: 
130: # --- közös segédek -------------------------------------------------------------------------------------------------
131: 
132: def _komment_nelkul(szoveg):
133:     """A HTML-megjegyzések üresek, a sorok száma marad."""
134:     return re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), szoveg, flags=re.S)
135: 
136: 
137: def _egysor(s, hossz=220):
138:     return re.sub(r'\s+', ' ', s).strip()[:hossz]
139: 
140: 
141: def _szam(s):
142:     szamjegyek = re.sub(r'\D', '', s)
143:     return int(szamjegyek) if szamjegyek else None
144: 
145: 
146: def _heber_vaz(s):
147:     """A héber szöveg mássalhangzó-váza: nikud, kantilláció és egyéb jel nélkül, véglegesek egységesítve."""
148:     d = unicodedata.normalize('NFD', s)
149:     return ''.join(c for c in d if '\u05d0' <= c <= '\u05ea').translate(_VEGLEGES)
150: 

### eszkozok/ki16_szamlalo/proza.py:1-150
1: """KI16.3 — a próza-ok (PROZA-TENY) lapszöveg-számlálója.
2: 
3: Mit számol: a KÉSZ LAP SZÖVEGÉT (`lexikon/<ID>_TUDOMANYOS.md`) nézi soronként, és
4: a kézzel írt próza két ismert ténytévesztését keresi. A számláló tiszta függvény
5: (`talalatok`): nincs benne fájl-, hálózat- vagy DB-művelet; az adat-igazolást a
6: külön `adat_helyes_szamok` függvény és a `--adat-ellenorzes` kapcsoló végzi.
7: 
8: Interfész (a KI16.4 kapu importálja): `OK_IDK`, `talalatok(lap_id, szoveg)`.
9: 
10: ------------------------------------------------------------------------------
11: OK: PROZA-TENY (KI15 besorolás: `naplok/F241_KI15_besorolas_2026-12-21.md`,
12: H37 és I22; terv: `naplok/F241_KI16_TERV_2026-12-21.md` 3. pont). A forrás
13: kézi próza (`motivumok/*.md`), az értelmező próza egy kézben készül; a hibát
14: nem generátor vagy adat okozza, ezért a minta nem általános: az ismert téves
15: megfogalmazás rögzített alakját keresi. Egy találat = a lapon egy valódi,
16: javítandó ténytévesztés (a javítás a próza gazdájáé: KI16.8).
17: 
18: HIBA 1 — HAMART-001, `motivumok/HAMART-001.md:149`, lap-sor 3145 (H37):
19:   „az az 573, illetve 71 vers, amelyben csak ezek állnak, csoportosan kizárva
20:   szerepel” — a gonoszság (ra‘, H7451) csoportosan kizárt blokkja NEM 573, hanem
21:   571 vers; a qalal (H7043) blokkja 71 vers (az utóbbi helyes).
22:   Igazolás (repó-adat): `adat/jeloltek.tsv:735` — HAMART-001, 1Kir 1:52,
23:   „Összesítő sor 571 versre … a רַע (ra‘ …) szava áll bennük”; és
24:   `adat/jeloltek.tsv:736` — 1Kir 2:8, „Összesítő sor 71 versre … a קָלַל
25:   (qalal …)”. Ugyanezt a lap 3. szakaszának táblája is mondja (571). Az 573 az
26:   F123 U1 korai mérésének (2026-11-03) elavult értéke
27:   (`naplok/F123_U1_HAMART-001_jelolt_sorok.tsv`, `teszt_f212_cs3.py` mintája),
28:   amelyet a jeloltek.tsv a DT683/F212-körben 571-re javított.
29:   Nem igazolható / korlát: a TAHOT-ból újraszámolt érték (F224_proba: 582) a
30:   repó adatából nem igazolja sem az 571-et, sem az 573-at, és a két szám közötti
31:   eltérés okát (blokk-leválasztás az egyenként beépített versek után, 5 vers)
32:   itt nem döntöm el; a mérce a `adat/jeloltek.tsv` kimondott száma (az adat
33:   kanonikus, CLAUDE.md „Rétegek”). A számláló ezért NEM számol újra TAHOT-ból.
34:   Minta: (a) a „<N>, illetve <M> vers” szám-pár a „csak ezek állnak” mondatban:
35:   találat, ha a pár nem (571, 71) — így a helyes szám nem találat, és a számláló
36:   nem a „573” betűalakhoz, hanem az adat-értékhez mér; (b) a HAMART-lapon a
37:   „573 vers” alak bárhol (ugyanaz az elavult érték másik helyen).
38:   A számok (HELYES_BLOKKSZAM) kézzel rögzítettek, mert a `talalatok` tiszta; a
39:   teszt és a `--adat-ellenorzes` a jeloltek.tsv-ből veti össze őket.
40: 
41: HIBA 2 — ISTENTISZT-001, `motivumok/ISTENTISZT-001.md:55`, lap-sor 1086 (I22):
42:   „… az Úr nevét hívó 1Kir 18:24-et is a hamis istenekhez sorolja” — HAMIS
43:   állítás (a kapitány döntése, 2026-12-21): a BDB 4. jelentése („hamis
44:   istenekről”) az 1Kir 18:24-25, 26-ot egy isten nevén hívásként idézi, abból
45:   a mondatból („hívjátok segítségül a ti isteneteknek nevét”), nem az Úr nevét
46:   hívó mondatból; a lap tehát tévesen állítja, hogy a BDB az „Úr nevét hívó”
47:   1Kir 18:24-et sorolja a hamis istenekhez.
48:   Igazolás (repó-adat): `adat/bdb_szakasz_hu.tsv:33923` (H8034, BDB8776, 4.
49:   jelentés: „hamis istenekről … בְשׁ ׳קָרָא ׳א 1Kir 18:24-25, 26”) és
50:   `adat/bdb_vers_jelentes.tsv:150058` (H8034, 1Kir 18:24, I … -/4). A
51:   számláló a lapon álló téves megfogalmazást keresi; a javítás szövegét
52:   (KI16.8) a próza gazdája írja.
53:   Minta: a „Úr nevét hívó 1Kir 18:24” szerkezet, amelyet ugyanabban a mondatban
54:   (a következő ponttal vagy pontosvesszővel záródó szakaszban, legfeljebb
55:   120 karakterre) „hamis isten…” követ. Whitespace-robusztus (szóköz, NBSP,
56:   vékony szóköz, soft hyphen, zero-width), NFC-re normalizált szövegre; a
57:   ragozott alak (Úr nevét/nevén; 1Kir 18:24-et/-ben/-t) tűrt.
58: 
59: KIZÁRT ÁLPOZITÍV-OSZTÁLYOK (nem találat):
60:   - a helyes „az az 571, illetve 71 vers” mondat; bármely más (nem a „csak ezek
61:     állnak” mondatbeli) számpár; a táblázat „csoportosan kizárt 571 vers” sora;
62:   - az 1Kir 18:24 puszta említése (a Kármel-hegyi jelenet verselőszámlálása,
63:     „1Kir 18:24-26” tartomány, az 1Kir 18:24 sor a helytáblában, Illés-helyek);
64:   - a „hamis istenekről” BDB-jelentés említése az 1Kir 18:24-re vonatkozó
65:     „Úr nevét hívó” jellemzés nélkül; az 1Kir 18:25-26-ra (a Baál nevére)
66:     vonatkozó állítás.
67: KORLÁT: a szerkezetek soronként keresettek; a lap bekezdései egy sorban állnak
68: (generált lap), a sortöréssel két sorra tört mondat nem találat. A mintát más
69: téves megfogalmazás nem fogja meg: új PROZA-TENY eset új sor a `_MINTAK`-ban.
70: 
71: CLI: python eszkozok/ki16_szamlalo/proza.py --elonezet <mappa>
72:          [--lap HAMART-001 ...] [--tsv <ki>] [--proba-ki15 <ki15_leletek.tsv>]
73:          [--adat-ellenorzes]
74: Kilépési kód: 0 ha minden vizsgalista-sor MEGTALÁLT (és az adat-ellenőrzés
75: egyezik); egyébként 1.
76: """
77: 
78: import argparse
79: import os
80: import re
81: import sys
82: import unicodedata
83: 
84: if hasattr(sys.stdout, 'reconfigure'):
85:     sys.stdout.reconfigure(encoding='utf-8')
86: if hasattr(sys.stderr, 'reconfigure'):
87:     sys.stderr.reconfigure(encoding='utf-8')
88: 
89: OK_IDK = ('PROZA-TENY',)
90: OK = 'PROZA-TENY'
91: 
92: # A ra' (H7451) és a qalal (H7043) csoportosan kizárt blokkjának versszáma:
93: # adat/jeloltek.tsv:735 (571) és :736 (71); l. a modulfejet.
94: HELYES_BLOKKSZAM = (571, 71)
95: ELAVULT_BLOKKSZAM = 573
96: 
97: ALAPLAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
98: 
99: _KOZ = r'[ \u00a0\u2007\u2009\u202f\t]'  # szóköz-félék; a tisztítás után csak ' '
100: 
101: 
102: def _tisztit(sor: str) -> str:
103:     """NFC, láthatatlan jelek ki, szóköz-félék egységesítve (a találat-idézethez)."""
104:     sor = unicodedata.normalize('NFC', sor)
105:     sor = re.sub('[\u00ad\u200b\u200c\u200d\u2060\ufeff]', '', sor)
106:     sor = re.sub('[\u00a0\u2007\u2009\u202f\t]+', ' ', sor)
107:     return sor
108: 
109: 
110: # (a) a „<N>, illetve <M> vers, amelyben csak ezek állnak” számpár
111: _RE_PAR = re.compile(
112:     r'(\d+)\s*,\s*illetve\s+(\d+)\s+vers\b(?=[^.]{0,40}\bcsak\s+ezek\s+állnak)')
113: # (b) az elavult 573 a HAMART-lapon bárhol
114: _RE_ELAVULT = re.compile(r'(?<![\d.,])%d\s+vers\b' % ELAVULT_BLOKKSZAM)
115: # ISTENTISZT: az Úr nevét hívó 1Kir 18:24 + hamis istenek ugyanabban a mondatban
116: _RE_KIR = re.compile(
117:     r'\bÚr\s+nev(?:ét|én|e)\s+hívó\s+1\s*Kir\s*18:24\S*[^.;]{0,120}?hamis\s+isten\w*')
118: 
119: 
120: def _sor_talalatok(lap_id: str, sor: str) -> list:
121:     """Egy (már tisztított) sor találatai: az idézetek listája."""
122:     talalt = []  # (kezdet, veg, idezet); minden előfordulás számít
123:     if lap_id == 'HAMART-001':
124:         for m in _RE_PAR.finditer(sor):
125:             par = (int(m.group(1)), int(m.group(2)))
126:             if par != HELYES_BLOKKSZAM:
127:                 talalt.append((m.start(), m.end(), m.group(0)))
128:         for m in _RE_ELAVULT.finditer(sor):
129:             # csak az egyazon pozíción átfedő (a) mintával közös találat duplikátum
130:             if not any(m.start() < v and k < m.end() for k, v, _ in talalt):
131:                 talalt.append((m.start(), m.end(), m.group(0)))
132:     for m in _RE_KIR.finditer(sor):
133:         talalt.append((m.start(), m.end(), m.group(0)))
134:     talalt.sort()
135:     return [t[2] for t in talalt]
136: 
137: 
138: def talalatok(lap_id: str, szoveg: str) -> list:
139:     """(ok_id, sor_szam (1-tól), idézet) — a lap teljes szövegére; tiszta függvény."""
140:     ki = []
141:     szoveg = unicodedata.normalize('NFC', szoveg)
142:     for n, sor in enumerate(szoveg.split('\n'), 1):
143:         sor = sor.rstrip('\r')
144:         for idezet in _sor_talalatok(lap_id, _tisztit(sor)):
145:             ki.append((OK, n, idezet))
146:     return ki
147: 
148: 
149: def adat_helyes_szamok(jeloltek_tsv: str) -> tuple:
150:     """A (ra‘-blokk, qalal-blokk) versszám az adat/jeloltek.tsv-ből (HAMART-001
