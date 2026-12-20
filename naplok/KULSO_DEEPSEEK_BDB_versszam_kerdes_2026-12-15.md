# Feladat a DeepSeek Prónak — érvénytelen igehely-hivatkozások a BDB nyers forrásában (jelöltlista javaslattal), 2026-12-15

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („nézzünk más. forrásjavitás pl más előkészitő munka”, 2026-12-15). Alap: `naplok/F241_IRANYITAS.md` D35 („Zsolt 13:8 … a nyers forrás hibája … a VERSSZAM-ELIRAS-IDEZET számláló csak a könyvnév nélküli hivatkozást méri → hatókör-bővítés”). A kimeneted **jelöltlista, nem javítás**: adattáblába az orkesztrátor visz be sort, ellenőrzés és döntés után.*

## A probléma egy példán

A BDB angol forrásában (`konkordancia/lexikonok_nyers/DictBDB.json`, kb. a 19900. sor, H5315 nefes) „Psalm 13:8” áll. A 13. zsoltárnak nincs 8. verse, a hely tehát elírás, és a magyar lexikonlapra is átment. Ilyen elírásból a BDB-ben több is lehet. A cél: **mind megtalálni**, és ahol lehet, a helyes verset javasolni.

## Munkamód — kötelező

- A kimeneti fájlok szövege **magyarul** (a BDB-idézet maradhat angolul).
- **Csak olvasol**, és pontosan **két új fájlt** írsz (a 2. részhez további kettőt, l. ott):
  - `naplok/KULSO_DEEPSEEK_BDB_versszam_jeloltek_2026-12-15.tsv`
  - `naplok/KULSO_DEEPSEEK_BDB_versszam_2026-12-15.md` (összesítés)
- A repóban más fájlt nem hozol létre, nem módosítasz, nem törölsz; **adattáblába (`adat/`, `konkordancia/`) nem írsz**. Segédszkriptet a repón kívül, ideiglenes mappában futtathatsz.
- **Nem commitolsz, nem pusholsz, ágat nem váltasz.**
- **TSV-olvasás:** a táblák tabulátorral tagoltak, idézőjel-kezelés nélkül. Soronként `split('\t')`, írásnál `'\t'.join()`. A Python `csv` modulja alapbeállítással elrontja őket.
- Amit az adat nem igazol, azt nem állítod: a bizonytalan jelölt „nem eldönthető”. Üres eredmény is elfogadható.

## Bemenet

| mi | fájl |
|---|---|
| a BDB nyers forrása | `konkordancia/lexikonok_nyers/DictBDB.json` |
| angol versszámozás; a KJV Strong→vers adat a TAHOT melletti másodlagos tanú (kiegészítés 2026-12-16) | `konkordancia/KJV_teljes_szoveg.tsv`, `konkordancia/KJV_Strongs_teljes.tsv`. **Helyesbítés (2026-12-16):** az, hogy „a BDB az angol számozást követi”, nem igazolt, ezért **egyik számozás sem kap elsőbbséget**. Az egyetlen igazolt eset (H5315) héber számozású: a BDB-ben „ψ 13:3” áll, ez az MT 13:3, a KJV-ben 13:2. A javaslatba az kerül, amit egy tanú igazol, és a `tanu` oszlop megnevezi, melyik számozás szerint áll. |
| a nyers Sefaria-válaszok, csak olvasásra (a repón kívül; kiegészítés 2026-12-16) | `D:\pardes_tanu\bdb\api\*.json`; a szó→fájl naplója: `D:\pardes_tanu\bdb\lekeresek.tsv`; a licenc: `D:\pardes_tanu\bdb\LICENC.txt` (közkincs). **Ide nem írsz.** A helyes verset a szomszédos hivatkozások horgonyozzák, nem a `sorszam`, mert a két forrás sorrendje eltérhet: az előző és a következő érvényes hivatkozást a Sefaria-szócikkben megkeresed, és a kettő közti `data-ref` a tanú. Ha valamelyik horgony hiányzik, vagy a kettő közt nem pontosan egy hivatkozás áll: `valoszinu` vagy `nem eldönthető`. |
| héber versszámozás és Strong-szám versenként | `konkordancia/TAHOT_kivonat.tsv` (kulcs szerint olvasd; az `Igehely` oszlop magyar alakú, pl. `1Móz 1:1`, a Strong-szám a második oszlop) |
| a KJV↔MT számozási eltérések listája (a `szamozasi_elteres` ellenőrzéséhez; kiegészítés 2026-12-16) | `konkordancia/LXX_versificacios_terkep.tsv` (TVTMS-eredetű; `KJV_igehely` magyar alakú, `Heber_vers` STEPBible-alakú, pl. `Psa.129:1`; 2330 sorban tér el a kettő), `konkordancia/Karoli_versmegfeleltetes.tsv` (`igehely_kjv` és `igehely_mt` oszlop, fejezet:vers; 1309 eltérő sor) |
| a nyomtatott BDB független tanúja (Sefaria, közkincs, DT631; kiegészítés 2026-12-16) | `adat/bdb_jp_sefaria.tsv` (`strong`, `sorszam`, `mt_vers`, `sefaria_rid`, `illesztes`): ha egy hivatkozás `illesztes = nincs`, a Sefaria-szócikkben az a vers nem áll; a helyes vers a szócikk ugyanazon pontján keresendő. Példa: `H5315 497 Zsolt 13:8 … nincs`; a Sefaria nyers válasza ugyanott „ψ 13:3”-at ad (a repón kívül archiválva, az orkesztrátor ellenőrizte). Külső forrás (pl. BibleAquifer) csak megerősítés, a proveniencia ezt a táblát nevezze meg |
| könyvnevek | `konkordancia/Angol_konyvnev_STEPBible_tabla.tsv`, `konkordancia/Konyv_normalizalo_tabla.tsv` |
| a már ismert és kezelt hibák (ezeket ne javasold újra, csak jelöld) | `adat/bdb_igehely_javitas.tsv` (fejezetszám-hibák), `adat/szotar_hu_javitas.tsv` (a `szotar` = BDB sorok), `adat/bdb_forras_javitas.tsv` |

## Lépések

1. **Gyűjtsd ki** a DictBDB.json összes igehely-hivatkozását: szócikk (Strong-szám és BDB-kulcs), könyv, fejezet, vers, a nyers szövegrészlet. Számolj azzal is, hogy a hivatkozás könyvnév nélküli lehet (pl. „24:11”, amely az előző könyvre vonatkozik), és hogy a link nélküli hivatkozás gyanúsabb.
2. **Érvénytelen** az a hivatkozás, amelynek fejezete vagy verse **sem az angol (KJV), sem a héber (TAHOT) számozásban nem létezik**. Ha a hely csak az egyik számozásban létezik, az nem hiba, hanem számozási eltérés: külön osztály, nem jelölt.
3. **Javaslat** minden érvénytelen helyre: keresd meg, melyik közeli vers igazolja a hivatkozást. Erős tanú, ha az adott Strong-szám a TAHOT szerint abban a versben előfordul. Tipikus elírások: két számjegy felcserélése, egy számjegy eltérése, a fejezet és a vers felcserélése, másik könyv. Egy jelöltre több javaslat is lehet, valószínűség szerint rendezve.
4. **Bizonyosság** jelöltenként:
   - *biztos:* pontosan egy közeli vers van, amelyben a Strong előfordul, és az elírás típusa egyszerű;
   - *valószínű:* több lehetséges vers van, de az egyik kiemelkedik;
   - *nem eldönthető:* nincs tanú, vagy több egyenrangú jelölt van.
5. **Vesd össze** a „már ismert” táblákkal: ami ott már szerepel, az `allapot = mar_kezelt`, és utána ne javasolj rá újat.

## A TSV oszlopai

```
strong	bdb_kulcs	json_sor	nyers_reszlet	forras_hivatkozas	hiba_tipus	max_fejezet_vagy_vers	javaslat	tanu	bizonyossag	allapot	proveniencia
```

- `hiba_tipus`: `fejezet_nem_letezik` · `vers_nem_letezik` · `konyvnev_hianyzik_es_ervenytelen` · `szamozasi_elteres` (nem jelölt, csak tájékoztató)
- `tanu`: pl. `TAHOT: H5315 a Zsolt 13:3-ban` vagy `nincs`
- `allapot`: `uj_jelolt` · `mar_kezelt`
- `proveniencia`: `scope=DictBDB.json teljes | forras=DictBDB.json; KJV_teljes_szoveg.tsv; TAHOT_kivonat.tsv | modell=<a tényleges modellazonosítód> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>`

Az első sor a fejléc; a fájlban `#`-kal kezdődő megjegyzéssor ne legyen.

## Az összesítő (`.md`) tartalma

1. Fejléc: `KÜLSŐ VÉLEMÉNY (DeepSeek Pro, csak olvasó) | modell=… | ts=…`
2. Számok: hány hivatkozást gyűjtöttél ki; hány érvénytelen; ebből `uj_jelolt` / `mar_kezelt`; bizonyosság szerint biztos / valószínű / nem eldönthető; hány `szamozasi_elteres`.
3. A Zsolt 13:8 (H5315) jelölt sora és javaslata: ez a próbaeset, ha nem találod meg, a módszer hibás.
4. Módszer röviden: hogyan ismerted fel a hivatkozást, honnan vetted a fejezet- és versszámot, mit nem tudtál kezelni.
5. „Amit nem tudtam eldönteni”: tételenként egy sor.

---

# 2. rész — létező, de rossz versre mutató BDB-hivatkozások (kiegészítés 2026-12-16)

*A szerkesztő kérésére („készíts elő új feladatot”, 2026-12-16), a BDB-feladat második része; a munkamód, a bemenet és a Sefaria-horgony szabálya a fentivel azonos. Az 1. rész után kezdd. Alap: a nyitott `BDB-KONYVFELOLDAS` és `VERSSZAM-ELIRAS-IDEZET` ok (`adat/hibaokok.tsv`; mindkettő az F241 K54 kapuján is áll).*

## A probléma

Az 1. rész csak a nem létező helyet találja meg. A BDB-ben vannak olyan elírások is, ahol a hely **létezik, csak rossz**. Ilyen az elírt könyvnév („1Sám 3:26” az „Ézs 3:26” helyett), vagy egy olyan elírt szám, amely véletlenül érvényes versre esik. Ezek a magyar lapra is átmennek, és az olvasó egy nem odaillő verset kap.

## A jelölt feltétele: két független jel együtt

Egy hivatkozás akkor jelölt, ha **mindkettő** teljesül:
1. **A szó nincs a versben:** a szócikk Strong-száma a TAHOT szerint a hivatkozott versben nem fordul elő. A KJV Strong-adata másodlagos tanú; a számozási eltérést a fenti két számozási lista szerint vedd figyelembe.
2. **A nyomtatott BDB mást mond:** a `adat/bdb_jp_sefaria.tsv`-ben a hivatkozás `illesztes` értéke `nincs` vagy `nincs+hom`, **és** a Sefaria-szócikkben a horgony (a szomszédos két érvényes hivatkozás) között pontosan egy, a mi forrásunkétól eltérő `data-ref` áll.

Az 1. feltétel egyedül nem elég: a BDB sokszor hivatkozik rokon szóra, szerkezetre vagy párhuzamra, ahol a szó maga nem áll a versben. Ezért kell a második, független jel.

## Bizonyosság

- **biztos:** mindkét feltétel teljesül, a Sefaria-hely létezik, és a Strong a TAHOT szerint ott előfordul;
- **valószínű:** mindkét feltétel teljesül, de a Sefaria-helyen a Strong nem igazolható, vagy a horgony csak egyoldalú;
- **nem jelölt:** csak az 1. feltétel teljesül. Ezt **ne** sorold fel, csak a számát add meg az összesítőben.

Az elírás típusát is jelöld: `konyvnev` · `fejezet` · `vers` · `tobb`. A könyvnév-elírásnál add meg a könyvpárt is (pl. `1Sám→Ézs`), mert a visszatérő pár a konverziós lánc hibájára utalhat.

## Kimenet (két további új fájl)

- `naplok/KULSO_DEEPSEEK_BDB_rosszhely_jeloltek_2026-12-16.tsv` — az 1. rész oszlopai, a `hiba_tipus` helyén: `konyvnev` · `fejezet` · `vers` · `tobb`; plusz egy `konyvpar` oszlop (üres, ha nem könyvnév-elírás).
- `naplok/KULSO_DEEPSEEK_BDB_rosszhely_2026-12-16.md`, az összesítő:
  1. fejléc;
  2. számok: hány hivatkozásnál teljesül az 1. feltétel; ebből hánynál a 2. is; biztos / valószínű; típusonként;
  3. a leggyakoribb könyvpárok (legalább 3 előfordulás), darabszámmal;
  4. tíz biztos jelölt mintának, mindegyiknél a mi forrásunk szövegrészlete és a Sefaria-részlet a horgonyokkal;
  5. hány jelölt van már az `adat/bdb_igehely_javitas.tsv`-ben, a `adat/szotar_hu_javitas.tsv`-ben vagy az 1. rész kimenetében (ezeket `mar_kezelt` állapottal jelöld, és ne számold újnak);
  6. „Amit nem tudtam eldönteni”: mintázatként.
