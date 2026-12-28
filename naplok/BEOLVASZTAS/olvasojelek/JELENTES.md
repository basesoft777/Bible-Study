# Az olvasói összevetés hibatételeinek lezárása a főpróba előtt (F241-KI23.26)

**Mért lelet: a `jeloles` lépés 354 jelzéséből 353 ismert, 1 új: a H8104 csonka magyarja (29 hivatkozás). A H9004 tagolása visszajött; a 8090 szócikkből más kártya nem változott (0).**

Végrehajtó: `claude-opus-5-6`. Ág: `claude/f241-foproba-olvasojelek`, alapja a67097356. A lelet, amelyből a munka indult: 604 jelzés (597 VÁRT, 5 HIBA, 2 ESZKÖZHIBA).

## 1. H9004: „infinitivus előtt”
- **Ok:** a `szokartya_szoveg.paradigma` minden „infinitivus” kezdetű pontot ragozási sornak vett. A H9004 3. pontja viszont „infinitivus előtt:”, vagyis használat.
- **Javítás:** csak az „infinitivus előtt” (egy szóközzel, héber szó nélkül) nem ragozási sor. Az „infinitivus constructus …”, az „infinitivus לֵאמֹר előtt” és a puszta „infinitivus” továbbra is az.
- **Angolul nincs ilyen hiba:** a szöveg „before an infinitive:”, ez a minta elejére nem illik. Teszt van rá.
- **Mérés a teljes BDB-n** (8090 szócikk), javítás nélkül és javítással:

| Állapot | változott kártya |
|---|---|
| a `c` lépés előtt | 0 |
| a `jeloles` lépés előtt | 0 |
| a `jeloles` lépés után | 1: H9004 |

- A H9004 kártyája: 1. a–d, 2. a–d, 3. a–b és a jel nélküli a–b pont, végig magyarul; az angol eredeti pontonként nyitható (84 betű helyett 10 021).

## 2. Jelzésenkénti kapu
- **Kulcs:** `lepes`, `strong`, `nyelv`, `jelzes`, `ujjlenyomat`. Egy listasor egy jelzést fed. `HIBA` ítéletű vagy hibás alakú sornál a kapu megáll („NEM MÉRHETŐ”).
- **`zarolista.py`:** új `romlas_parok()` és `--jelzesek FÁJL`. A `romlas()` és a kiírt sorok alakja a régi, a mai hívók változatlanok.
- **A lista 709 sor:**

| Lépés | sor | honnan |
|---|---|---|
| `c` | 105 | a régi 56 szavas sor helyett; ma 50 szó jelez |
| `jel` | 248 | a javaslat |
| `adatok` | 3 | a javaslat |
| `jeloles` | 353 | a javaslat 351 sora és a H9004 két új jelzése |

- **A javaslat 602 sorából 602 ujjlenyomat egyezik** a saját mérésemmel.
- **Két bővítés a javaslathoz képest, a kapitánynak átnézésre:**
  1. *A `c` lépés 105 sora.* A régi sorok szavanként engedtek át, ujjlenyomat nélkül az új kapun nem mennének át. Mind a 105 jelzést a meglévő ítéletsorokhoz kötöttem (`bdb_igehely/zaro/osszevet_itelet.tsv`): 65-nél minden új héber futam, 40-nél az elveszett hivatkozás szerepel ott. A 22 „elhagyott kihagyásjel” helyén a jelek száma előtte és utána azonos, a hiba tehát javítva van.
  2. *A H9004 két jelzése* (30 és 84 hivatkozás) a javítás után: VÁRT. Az angol ismétlés tűnt el. A kártya minden korábbi igehelye megvan magyarul; az egyetlen eltérés („Sir 1:26”) a mérő könyvnév-tévesztése, a hely Ézs 1:26, és ott áll.
- **Az öt HIBA-jelzés nincs a listán.** A H9004 négy jelzése a javítással megszűnt; a H8104 egy jelzése ma is megállítja a kaput.
- **Teljes menetes próba** (a kapu maga, a két állapot saját másolatán):

| Eset | eredmény |
|---|---|
| mai adat | 1 új: H8104, 29; kód 1 |
| a H6440-ből az 1Krón 19:7 törölve | H6440 új jelzésként bukik; kód 1 |

## 3. H8104 Qal 1.b: javaslat, nincs beírva
Két sor a `h8104_javaslat.tsv`-ben, a nyolcadik beírás listájának tíz oszlopával (`ismert_szotar` lépés). Az előállítója a `h8104_keszit.py`.

| Hely | ma | javaslat |
|---|---|---|
| angol 6. sor, magyar b. pont | „שׁ׳ הַמֶּלֶף” | „שׁ׳ הַסַּף” (Jer 35:4) |
| ugyanott | „׳הַמּ הַמֶּלֶךְ פֶּית” | „הַשּׁ׳ פֶּתַח בֵּית הַמֶּלֶךְ” (1Kir 14:27 = 2Krón 12:10) |
| angol | HTML-törmelék, „Samuel 2 16:21” | „שׁ׳ הַבַּיִת keep the house (of David's concubines) 2Sam 15:16; 16:21; 20:3; שֹׁמֵר הַכֵּלִים 1Sam 17:22” |
| angol | „שׁ׳ חַפַּרְדֵּס” | „שׁ׳ הַפַּרְדֵּס” (Neh 2:8) |
| magyar | HTML-törmelékkel félbeszakad | l. lent |

A pótolt magyar: „שׁ׳ הַבַּיִת őrizni a házat (Dávid ágyasairól) 2Sám 15:16; 16:21; 20:3; שֹׁמֵר הַכֵּלִים 1Sám 17:22, שׁ׳ הַבְּגָדִים 2Kir 22:14, שׁ׳ הַפַּרְדֵּס Neh 2:8, שׁ׳ הַנָּשִׁים Eszt 2:3, 14, 15, שֹׁמְרִים abszolút használatban Bír 7:19; Jer 51:12.”

- **Ellenőrizve:** a nyolc héber alak betűre a Sefaria-BDB cikkében áll (BDB10398); a 14 igehely mindegyikén H8104 van a TAHOT-ban.
- **Próba saját másolaton:** a két sor hibátlanul beíródik, a magyar szakasztáblában csak a H8104 sorai változnak, a 8090 kártyából csak a H8104-é.
- **A pótlás után a jelzés megmarad, de VÁRT lesz:** 32 angol ismétlés tűnik el, és mind a 32 hely ugyanabban a bekezdésben magyarul áll. Ha a pótlás szó szerint így, a jelölés előtt íródik be, ez a sor kerül a listára (az oszlopok közt tabulátor):
  `jeloles | H8104 | hu | elveszett hivatkozás: 32 | VÁRT | angol ismétlés tűnt el (a H8104 pótlása után) | 66f7d382102cd89d`

- **A beírás módja nem lehet közvetlen sorcsere a `jeloles` lépés mérése előtt (mért).** A `visszajatszas` a teljes `adat/bdb_szakaszok.tsv`-t és `adat/forditasok.tsv`-t bájtra a naplókból várja:

| Állapot (138cde487) | `ki16_7` | `ki23_7k` |
|---|---|---|
| változatlan | EGYEZIK | EGYEZIK |
| a H8104 két sora után | HIBA, a H8104 6. sora | ugyanaz |
| a nyolcadik lista `ismert_szotar` sorai után (H8104 nélkül) | HIBA, `forditasok.tsv`, TBESG G1093 | ugyanaz |

  A nyolcadik lista **I25 sora** (G1093 „föld”) tehát ugyanígy megállítja a visszajátszást, ha a jelölés mérése előtt íródik be. Két megoldás: a beolvasztón át, saját lánccal és naplóval; vagy közvetlen sorcsere az utolsó visszajátszás után, akkor viszont a `jeloles` olvasói kapuja a H8104-en egy jóváhagyott eltéréssel mehet csak tovább, és a javaslat angol sora a `folytatas` oszloppal újra előállítandó.

## 4. Tesztek
| Teszt | eredmény |
|---|---|
| `teszt_olvaso_bdb.py` (új) | 8/8 zöld; a H6440 egy valódi bekezdéspárjából hét hivatkozás bármelyike törölve bukik |
| `teszt_zarolista.py` | 61/61 zöld |
| `teszt_szokartya_egyseges.py`, a két új teszt | zöld |
| olvasó-tesztek a diffre (27 fájl) | 20 zöld, 2 ismert helyi bukás, 5 bukó fájl |

Az 5 bukó fájl kilenc bukó tesztje a régi kóddal ugyanígy bukik, a változtatásaim nem okoznak újat: `teszt_angol_javitott` (2), `teszt_olvaso_szerver` (2), `teszt_szokartya_egyseges` (1), `teszt_tervor` (1), `teszt_tetelmerce` (3).

**A push előtti részleges kapu (VPS, `--reszleges --alap a67097356`) piros, ezért az ág nincs pusholva.** Az öt bukó lépés egyike sem ebből a menetből jön:

| Bukó lépés | ok | ellenőrizve |
|---|---|---|
| `test_szabalyok.py` | döntésfájlra mutató hivatkozás a futólap fájljaiban | az alapon ugyanaz a lista bukik; a futólap-ág eafeaa0a2 commitja a leírása szerint már javítja |
| `teszt_push_elott.py`, `teszt_tervor.py` | a VPS olvasó-adatbázisa elavult (hiányzó index) | az alapon ugyanígy bukik |
| olvasó-tesztek (`--gyors`) | ugyanazok a tesztek, mint fent | a régi kóddal ugyanígy buknak (helyi gép) |
| `adatvedelem_tesztek.py` | a futásomból kimaradt a tanúarchívum útja | az archívummal újra: 8 lépés, 0 bukott |

Az ág a futólap-ág eafeaa0a2 fejével ütközés nélkül összefésülhető.

## 5. Nyitott pontok
1. **H8104:** a kapitány dönt a szövegről és a beírás módjáról (3. pont). Amíg nincs beírva, a `jeloles` lépés olvasói kapuja megáll rajta.
2. **Az I25 sor** helye a nyolcadik beírásban ugyanezért átnézendő; az a lista nem az enyém, nem nyúltam hozzá.
3. **A két kódcommit felvétele a `kodcommitok.tsv`-be** a futólap gazdájáé. A kapu commitja az `elo` lépéshez kell (a `c` lépés már ezt használja), a H9004 javítása legkésőbb a `jeloles` lépés elé.
4. **Push:** a kapu a VPS olvasó-adatbázisának újraépítéséig ezen az ágon piros marad; addig a commitok helyben vannak, cherry-pickelhetők.

## 6. Nem ellenőrzött
- A H9004 kártyáját szövegként néztem, böngészőben nem.
- A `c` lépés 105 sorát gép kötötte a régi ítéletekhez; szemmel az eltéréseknek csak egy részét láttam.
- A `jeloles` 295 VÁRT jelzését a lelet szerint csak gép nézte; ezt nem ismételtem meg.
- A H8104 pótolt magyarja a saját fordításom, más nem olvasta.
- Két apró eltérés maradt a H8104 6. angol sorában a Sefariához képest, a javaslat nem érinti: hiányzik a „cf. 2 K 9:14” és a „v. p. 759 a d”.
- Független ellenőrzés nem volt.

*Proveniencia: scope=a teljes BDB, 8090 szócikk; a c, a jel, az adatok és a jeloles lépés | forras=a próbamenet 5839129d9, cfdcaf754, 49ba30dd3, aad3cc9d7 és 138cde487 állapota, zarolista.py romlas_parok(), Sefaria-BDB archívum, TAHOT_kivonat.tsv | ts=2026-12-27*
