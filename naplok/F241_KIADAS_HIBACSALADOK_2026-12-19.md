# F241 kiadási út — hibacsaládok a HAMART-001 és az ISTENTISZT-001 friss lapján, 2026-12-19

<!-- ELSO_SOR -->

Alap: a szerkesztő, 2026-12-19, a kérdésre „Induljon most a kiadási út a bevitellel párhuzamosan?”: „Igen, induljon”. Végrehajtott pontok: `naplok/F241_IRANYITAS.md` D34 (a reset utáni kör átolvasással kezdődik) és D35 (kettős átolvasás; „Kivétel: generátoroldali ellenőrzőlista”; „A HAMART-001 és az ISTENTISZT-001 nem nulláról”). Gazda: claude-opus-5-5. A javítás nem ennek a naplónak a része: a családlistából az orkesztrátor indítja okonként (D20).

**Pillanatkép.** A Károli- és az adat-bevitel párhuzamosan fut, és változtatja a lapot; a darabszám a mért friss lapra szól, nem végleges helyszám. A család oka az irányadó.


## B0. A KI16-ba előre felvett leletek (a szerkesztő, 2026-12-20: „Igen, vedd fel a KI16-ba”)

A KI10 teljes kapujának olvasói mérce-eltéréséből (`naplok/F241_pontcim_olvasoi_merce_elteres.md`); a KI15 családlistája mellé, a KI16 rétegcsomagjaiba.

| jel | réteg | lap | hiba | ok | mérce |
|---|---|---|---|---|---|
| B0-1 | generátor | /1Moz/1/5 | a H0259 két szemantikus domén-sora (Quantity, Frequency) futásonként helyet cserélhet | `eszkozok/olvaso_szerver/lekerdezesek.py:605-606` `ORDER BY r.strong, r.lexid`; a két sor lexid-je azonos, harmadik rendezési kulcs nincs | determinisztikus sorrend (harmadik kulcs), az olvasói mérce utána frissül |
| B0-2 | adat | /szo/G0264 | a Thayer gépi magyar fordítása a „future ἁμαρτήσω” alakjegyzék-címkét „tulajdonképpen”-nek adja: hamis olvasói tartalom | a Thayer-fordítás sora (`adat/forditasok.tsv`, a G0264 szakasza) | a címke az alakot nevezi meg; a mérce utána frissül |
| B0-3 | generátor | Thayer-fejglossza | nem-meghatározás címkék a glosszában: „határozószó” 24, „deponens közép alak” 16, „közép alak” 13, „az Újszövetségben” 7, „a klasszikus görögben”, „Rec” (a #1313 mérése) | `eszkozok/szotari_glossza.py` `_thayer_fej_glossza` | a címke jelentést ad, vagy a „csak alak” út |
| B0-4 | generátor | Thayer-fejglossza | előtag-alak: a jelölőszóval kezdődő fejglossza („tulajdonképpen gyűjtés, …”, G3056, G1577) | ugyanott; a #1313 csak az önálló jelölőt szűri | a jelölő-előtag lekerül |
| B0-5 | kapu | `eszkozok/lapgen/tesztek/teszt_thayer_normalizalo.py` `test_fej_glossza_nem_jelolo_szo` | körkörös: a `jelolok` halmaz a regex listájának másolata, listán kívüli jelölőt nem fog | – | a kapu független listából vagy mintából dolgozik |
| B0-6 | generátor | `eszkozok/lapgen/bemenet/kartya_lap.py:500` | a #1269 őre csak a `_ROL_TAG`-et nézi, a felismerő (`:596`) a `_ROL_TAG_PELDA`-t is; a 31 nyitott egység egy része alulvágás lehet (romlás nincs) | őr és felismerő eltérése | azonos tagkészlet, újramérés |
| B0-7 | olvasó | `eszkozok/olvaso_szerver/blokkok.py:1924` | a H0503 1.b és a H3201 Qal/1.a kiürült címe helyett az olvasó a régi vonzat-jegyzetet mutatja (a #1267 követő tétele; KI19) | – | az olvasó a lapéval egyező címet ad |
| B0-8 | olvasó | pótcím | csonk („2 +?”), ISTENTISZT-001 H7121 6/g (a kiadás-gazda, KI19) | `blokkok.py:1929` szerver pótcím | teljes pótcím |

`scope=F241 KI16 felvétel | forras=manual | ts=2026-12-20`

`scope=F241 KI16 felvétel (kapitány) | forras=független ellenőrök és okkereső, 2026-12-20 | ts=2026-12-20`

## A. Generátoroldali ellenőrzőlista (D35 kivétel; az ANTROP-001 két olvasói naplójából, okkeresés nélkül)

Forrás: `naplok/KIADAS_ANTROP-001_atolvasas.md` (Opus, „O”) és `naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md` (Codex, „C”); az ANTROP-lap sorszámai a 7ba1665e0-s friss lapra szólnak. Családonként egy példahely. Az ANTROP-001 mostani lapján okkeresés nem fut (D35, a szerkesztő: „ezen felesleges visszakeresni a hibát mert egy keverék lap”); a lista a HAMART-001 és az ISTENTISZT-001 átolvasása mellé kerül, és a nulláról írt ANTROP-001 kiadása előtt is végig kell menni rajta. A DeepSeek-féle előszűrt lista a doku-gazda PR-jával érkezik; ha bent van, ide kerül a kiegészítése.

| # | család | ANTROP-példa | mit nézünk a lapon |
|---|---|---|---|
| L1 | könyvnév-feloldás a szótári idézetben | „Fil 1:25” a Filem 25 helyett (O43, C17; Thayer πνεῦμα, :434) | Fil/Filem, Préd/Péld, Jak/Júd stb.: a feloldott könyvben az idézett szó áll-e |
| L2 | versszámozás-átváltás (héber/LXX → Károli) | „Ézs 64:7” a Károli 64:8 helyett (O74, 6. szakasz); téves átváltás: „Péld 12:9 (héber számozás: 12:10)” (O69); jelöletlen LXX-zsoltár: „Zsolt 50:13” (O47, C81) | a „(héber számozás: …)” jelölés iránya és a jelöletlen eltérés |
| L3 | a 2. tábla hamis „—” cellái | „πνεύματος: —”, holott a Thayer az 1Kor 2:14-et a 4.a pontban idézi (O25, C4–C10) | „—” cella, ahol a lap szótári blokkja az igehelyet idézi |
| L4 | hamis „A szótár nem idézi” | „A szótár nem idézi: Luk 1:47”, holott „Lukei. 47” alakban idézi (O41, C16); „a 44. vers” alak (O49) | könyvnév nélküli, elírt vagy „a N. vers” alakú idézés felismerése |
| L5 | üres szakasz bevezetője | 9. Hatástörténet: cím és bevezető, tartalom nélkül (O77, C43) | címsor + bevezető tartalom nélkül; az ígérő mondat más szakaszban |
| L6 | belső szakaszutalás üres vagy nem létező szakaszra | „l. a 7. szakaszt” (O78, C44); „l. az Alkalmazás utolsó pontját” (O81, C46) | minden „l. a N. szakaszt” célja létezik-e és nem üres-e (szint: próza vagy generátor) |
| L7 | kereszthivatkozási tartomány végpontjai külön utalásként | „1Sám 2:1 (26 …)” / „1Sám 2:10 (26 …)” (O75) | azonos szavazatszámú, egy tartományt adó párok a 6. szakaszban |
| L8 | csonkított szótári szöveg és jelentéscímke | „4.a Ez”, „2.b az” (O40, O50, C76, C86); „közel áll Iste…” (C164) | szó közepén vagy névmásnál végződő címke, „…”-ra végződő kivonat |
| L9 | kettőzött vagy csonka glossza a szófejben | „πνεῦμα (pneuma), szellem/lehelet: szellem” (O12) | „X: X”-szerű ismétlés a glosszában |
| L10 | a kulcsszó-oszlopban a magyar és az eredeti szó sorrendje elcsúszik | „szívnek; léleknek — πνεύματος; ψυχῆς” (O21, C59–C63) | a „;”-vel felsorolt magyar és eredeti szavak párosítása |
| L11 | megfordult héber szórend és kiejtés | „בָּשָׂר וְעַד מִנֶּפֶשׁ (bászár vead minnefes)” (O67, C39) | több szavas héber idézet sorrendje (RTL) |
| L12 | elrontott görög vagy héber alak a szótári szövegben (OCR) | „ζοωποιουν”, „πενυμα” (O45, C19, C28) | betűcserés, ékezet nélküli eredeti szó (szint jellemzően adat: nyers forrás) |
| L13 | feloldatlan rövidítések és forrásjelek | BDB: „RS, We, Dr”; Thayer: „R. V., Rec., L T Tr WH” (O44, O62, C83, C103) | a jelmagyarázatban fel nem oldott tudós-, kiadás- és forrásjel |
| L14 | fordítatlan angol szöveg | Louw–Nida-domének „*(magyar fordítása itt még nem szerepel)*” (O57, C95) | angol cím/szöveg, holott ugyanaz máshol magyarul áll |
| L15 | belső tábla- és szerkesztői nyelv, behelyettesítetlen sablon | „A hely egy másik sorban áll” (O17); „lexémánként egy blokk-sor” (O31); „F123_teljesseg_<ID>.tsv” (C146) | belső fogalom vagy fájlnév az olvasói szövegben |
| L16 | címszint-ugrás, ütköző alpontszám | „#### 2.1.” a „###” után (O26); két „4.5.” eltérő tartalommal (O58) | címhierarchia és alpont-azonosítók |
| L17 | írásjel-maradvány a szóalakban | „πνευματικόν.¶ (pneumatikon)” (O24) | írásjel vagy vezérlőjel az eredeti szóban |
| L18 | hiányzó szóköz vagy elválasztó | „[1]A szó” (C150); „Bölcs 1:5 Bölcs 9:17” (C166) | jegyzetszám után, igehelyek között |
| L19 | könyvnév nélküli igehely a szótári szövegben | „חָ֑י‎ 3:20 és máshol” (O63) | puszta „F:V” hivatkozás könyvnév nélkül |
| L20 | kolofon | „Státusz \| 2. kiadás” és „Kiadás \| 2” (O85); „Meghatározás \| —” (O86); „Pshat” / „Peshat” (O84) | ismétlés, üres cella, eltérő szintnév, hiányzó változásjegyzék-sor |
| L21 | a lap saját számainak ellentmondása | „átlagosan 157 vizsgált vers”, holott 1740/11 ≈ 158 (O30, C12); 1 359 / 1357 (C1) | ugyanaz a mennyiség két helyen, eltérő számmal |
| L22 | következetlen „nincs a Károliban” jelölés | csak két Sirák-hely jelölve (O68) | deuterokanonikus helyek jelölése |
| L23 | sablonmondat nyelvtana | „súlypontja Korinthusiakhoz írt I. levél” (névelő, O18); kisbetűs cellakezdés (O13); pont nélküli Funkció-sor (O27) | névelő, kezdőbetű, mondatvégi írásjel a gépi mondatokban |
| L24 | szóismétlés egy cellában | „természetes; … természetes” (O22) | azonos szó kétszer egy felsorolásban |
| L25 | magyarázatlan jelölő | „· 2” jelentéspontszám (O19); azonos „[2]” lábjegyzet eltérő bizonyosságnál (O23) | számjel, lábjegyzet feloldása |
| L26 | hibás szócikkfej | „πνεύματος, τό (πνέω)” (O42, C30) | címszóalak és nemjelölés |
| L27 | vegyes idézőjelek | "…" és „…” egy szakaszban (O55) | egyenes idézőjel az olvasói szövegben |
