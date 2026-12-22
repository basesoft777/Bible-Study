# 241 KI23.10 — Thayer-diagnózis (2026-12-22)

**Mért lelet:** 241 külön javítósor (a terv felső korlátja 286) — 10 csere két szerkesztett tanúval, 231 nyitott, 0 elvetve; adat nem íródott.

`scope=F241-KI23.10 | forras=naplok/THAYER_DONTESEK/keszit.py, mer_modszer.py (adat/szotar_hu_javitas.tsv × adat/forditasok.tsv × adat/thayer_szakaszok.tsv) | ts=2026-12-22`

| Tábla | Sor | Csere | Nyitott | A terv száma |
|---|---|---|---|---|
| `elveszett_elem.tsv` | 151 | 0 | 151 | 151 |
| `kotott_sorrend.tsv` | 66 | 1 | 65 | 66, és benne a 33 nem illeszkedő |
| `glossza.tsv` | 24 (18 cella) | 9 | 15 | 36 |

- **A 286 és a 241:** a 33 nem illeszkedő sor mind a 66 része. A 36 glossza eredeti mérése nem található; itt az a 18 cella áll, ahol a fej-glosszát a B78 változtatja meg. További 5 glossza a névalak-szabálytól változik (G4151, G0907, G2839, G5076, G3349); az alaki, nem ide tartozik.
- **Kötött sorrend:** 24 további B78-sor a táblarendtől függ, mert a hibás alakja a nyersben többször áll. A táblarendben mind alkalmazható, ezért nincs a listán.
- **A cella hash-e:** a `proveniencia` mezőben, `cella_sha1=` után (a mai nyers `forditas_hu` cella SHA-1-e).

## 1. Az elveszett elem (151)
A B78 ma a vesszőt törli, vagyis eltünteti a hiány nyomát. A javasolt alak a hiányt megmutatja: `, […];`. **A látszó jelölés szövege a szerkesztőé** (a terv 3. döntése, D62 5.).

**A visszakövető módszerek mérése (D62), a teljes ép anyagon:**

| Módszer | Jó / hely | Arány |
|---|---|---|
| `felsorolasos_azonos_fejezet` | 664/677 | 98,1% |
| ebből puszta hivatkozás után | 651/662 | 98,3% |
| ebből megjegyzés után | 13/15 | 86,7% |
| megjegyzés után, bővebb anyagon | 21/23 | 91,3% |
| felsorolásos, fejezet-szűkítés nélkül | 665/690 | 96,4% |
| `idezetes` | 842/964 | 87,3% |
| ahol mindkettő egyetlen jelöltet ad | 0 hely | nem mérhető |

- **Vak minta (`felsorolasos_azonos_fejezet`):** 49/50; az eltérés a G0910 Luk 7:38, ahol a címszó egyik tanúnál sem áll a versben. Az `idezetes` a mérésen kiesett, vak minta nem készült hozzá.
- **A szűkítés utólagos:** a fejezet-feltételt az első mérés tévesztései után vettem fel. Az oka a Thayer írásmódja: vessző után ugyanaz a fejezet folytatódik.
- **A 15 kikövetkeztetett hely:** a módszer 15 valódi hiányra ad egyetlen jelöltet, és a vak ítélő mind a 15-nél ugyanazt a verset adta. Az ítélő jelezte, hogy a Luk 1:63-nál a nyomtatott Thayerre is emlékezett. Mind a 15 hiány megjegyzés után áll, vagyis abban a fajtában, ahol az arány 98% alatt van.
- **A szerkesztő döntése a 15 sorra, 2026-12-22:** „Maradjon nyitva”. A sorokban ott a javasolt alak, a módszer és a két arány.

## 2. Kötött sorrend (66)
- **62 `[ET]`-törlés:** alaki, a KI23.12 veszi fel a beolvasztó listájára (D62 7.). A mostani `regi`/`uj` környezettel hosszabb a szabály szerkesztésénél, ezért ezek a sorok a helyek listája; a cseréket a KI23.4 a szabályból állítja elő.
- **A nyers szövegben 406 `[ET]` áll,** a B78 után 3 marad. Ezeket a szabály a teljes szövegen megtalálja.
- **4 zárójelsor:** a G0240 `(ους` csere (TAGNT, Macula: ἀλλήλους); a G0240 `(ας` és a G0193 két sora nyitott.
- **Sorrendfüggetlen alak:** minden sor a nyers cellára illeszkedik, és bármely sorrendben ugyanazt adja, mint a B78 a tábla rendjében (a generátor ellenőrzi).

## 3. Glossza (24 sor)
- **9 csere:** a zárójel a ragozási végződés előtt áll (`(ῶνος, ὁ`), a végződést két független tanú igazolja. A tanúk a végződést igazolják; az, hogy a jelnek nincs párja, gépi megállapítás.
- **15 nyitott:** egy tanú vagy egy sem (G0016, G0021, G0027, G0081, G0144, G0208, G0335, G4750, és a G0012 hét sora).
- **A G0012 sz2 első sora:** a B78 a zárójellel együtt az `ος` végződést is törli. A várt alak megtartja.
- **Fordítási javításra nincs út:** ahol a magyar az angolt hibásan adja vissza (G0012), a TAGNT, a Macula és az LSJ nem tanú, a Thayer angol szövege pedig a szabály szerint nem számít annak.

## 4. Ami a KI23.4 előtt kell
1. **A hiány látszó jelölése,** a szerkesztő mintáján. Nélküle a 151 sorban a nyers `, ;` marad. A két kiadandó lapon előforduló szavak közül a HAMART-001-en 8 sor (8 szó), az ISTENTISZT-001-en 14 sor (6 szó) érintett; a 15 kikövetkeztetett hely egyiken sincs. A sorokat a lapon álló Strong-számok szerint számoltam, nem a megjelenő szöveg szerint.
2. **Hibás glossza jó csere után:** G0290 „Luk”, G0250 „Alluwe”, G0018 latin idézet, G0105 mondattöredék. A kiválasztó szabály hibája, a generátor-gazdáé; a lapgen ma is ezt adja.
3. **Glosszaváltozás:** a 9 csere után a nyers szövegből is lesz fej-glossza. A nyitott 15 sor nélkül 9 cella fej-glosszája a mai lapétól eltér. A „glosszaváltozás 0” mérce ezeket név szerint kivételként kéri.
