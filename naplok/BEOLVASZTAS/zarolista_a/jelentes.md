Zárólista (tobbi): BUKOTT. A 77 tételből 58 átment, 3 alap_bukas, 16 bukott (ebből 3-nál az eszköz az alapon is ugyanazt a bukást jelzi, de ez levágott üzenet miatt nem bizonyított).

# F241 KI23.23: az A lista (LSJ, LXX, kereszthivatkozás) zárólistája

- Modell: Claude Sonnet 5.6 (a brief kért modellje: sonnet).
- Eszköz: `eszkozok/zarolista.py tobbi --ref origin/claude/f241-ki23-3-szal`, `--csak` és `--kapu-nelkul` nélkül.
- Eszköz (munkafa) feje: gyűjtőág `894f6db086efeb724228347e651b9bb5a2aaf833`. Lista feje (mért ref): `cb1f5a418b0a0e147f6faea7808a60aa9962764a`. Alap (közös ős): `e303e18a7`.
- A mért fa a lista feje a beírással és a foltokkal; nem a gyűjtőfejre beolvasztott fa.
- Futás: VPS, 2026-12-26 14:01:58 – 15:29:00, gépsoron át, kizárólagosként; rc=1; a futás végén 33 GB szabad hely.
- Proveniencia: scope=teljes zárólista, lánc=tobbi | forras=`zarolista.log` | ts=2026-12-26.

## Foltok a teljes futás előtt

Eldobható klónon: gyűjtőfej + lista feje összeolvasztva (ütközés nincs), majd a 10 folt sorban; mind illik. A foltok nem módosultak.

## Bukott tételek okonként

| ok | tételek |
|---|---|
| nincs mérő a naplósor mezőjéhez (négy szám) | `6.` lxx, lxx_hid, karoli_kh |
| minőségőr: M2 bájtazonosság 4, M4 vak minta 8, M5 szórend 3736 (mind az öt láncon ugyanez a három szám) | `7.` lsj, lsj_uritett, lxx, lxx_hid, karoli_kh |
| a lista jelentése kérdésjelölést tartalmaz, és nem mondja ki, hogy nincs nyitott kérdés (`A_SZAL_JAVITAS.md` 53. és 117. sor) | `9.` |
| gyors kapu: F244 helyőrző-átírás és E2-E39 bukik | `12.` |
| teszt, az alappal való azonosság nem bizonyított | `teszt_azonossag.py`, `teszt_elszamolas.py` |
| teszt, az alapon más bukik | `teszt_futtat.py` |
| teszt, az eszköz szerint az alapon ugyanaz, de a hibaüzenet levágott | `teszt_olvaso_pilot.py`, `teszt_f212_cs3.py`, `teszt_kesz_lap_hamart.py` |

alap_bukas (3): `teszt_olvaso_szerver.py`, `teszt_sebesseg.py`, `teszt_tervor.py`.

A tételenkénti állapot és ok: `eredmeny.tsv`.

## Ami nem futott: a teljes bukásnévsorok

A kapitány kérte, hogy minden bukásnál a bukó esetek teljes névsora is meglegyen, géppel összevethető alakban. **Ez nem teljesült.**

- `bukasok.tsv` (44 sor) csak azt tartalmazza, amit a zárólista kiírt, és csak a próbamásolatra; a `teljes` oszlop jelöli (`nem`), ahol a lista levágott, csak darabszámot ad, vagy az alappal nem vethető össze.
- A teljes névsorhoz a két fát (próbamásolat és alap) újra fel kellene építeni, és a 19 bukott tételt külön futtatni. Az ehhez írt indítást a Claude Code automatikus módja kétszer elutasította („Destructive or Unwanted Actions”); a második változat már semmit nem törölt. Nem kerültem meg.
- Az alap fáján ezért a `6.`, `7.`, `9.`, `12.` tétel nincs mérve.

## Észrevételek (nem javítottam)

- A `tobbi` lánc leírásában a foltok nincsenek a lépések közt, ezért a „0. a foltok a gyűjtőág mai fején” tétel 0 folttal ÁTMENT: a gyűjtőfejre illeszkedést az eszköz ennél a láncnál nem méri. A fenti kézi próba pótolja.
- A próba-kimenet és a lista nem módosult; a bukásokat nem javítottam.
- `teszt_futtat.py --diff origin/main` nem futott: a commit csak naplófájlokat ad hozzá.

## Folytatási pont

Ha a teljes névsor kell: engedély után a beírt próbamásolaton és az alap fáján a bukott tételek egyenkénti futtatása (minőségőr: `mind_meres`; kapu: `push_elott.py --gyors --lepes F244` és `--lepes E2-E39`), új zárólista-futás nélkül.
