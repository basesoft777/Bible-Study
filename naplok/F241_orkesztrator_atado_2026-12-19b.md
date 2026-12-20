# F241 — kapitányi átadó, 2026-12-19 este (rövid: csak a táblában nem álló élő ügyek)

*A szerkesztő kérésére („KI0 után indítsd az új orkesztrátort”, 2026-12-19). Az előd: `claude-opus-5-5`, `local_9a80bda5-d7c7-43a4-b834-f40b742ad08a`; kontextusa a cserekor kb. 650 ezer (a D42 300 ezres küszöbe fölött). Pillanatkép kb. 20:15 CET; ami azóta változott, azt az élő állapot dönti el.*

## Hol kezdj

1. Modell-ellenőrzés (`CLAUDE.md`). Kért: `claude-opus-5-5`, effort medium (D42).
2. `CLAUDE.md`, `IRANY.md`, majd a `naplok/F241_IRANYITAS.md` D38–D43 szakaszai: a terv, a kapitányi szerep, a takarékosság és a szűkített csapat.
3. `python eszkozok/terv_futtat.py allapot` (a KI0a beolvadása után a main-en): mi kész, mi szabad, mi vár, mi a szerkesztőé.
4. Ez a fájl: az élő ügyek.

## Élő ügyek (a táblában nincsenek)

| ki | session | mi vár | teendő |
|---|---|---|---|
| Tervtábla-gazda (KI0a) | `local_6217f5b2-57a6-410b-b17b-05d837f782c9` | a PR a kapu után nyílik | ha az előd még nem olvasztotta be: CI + ellenőri RENDBEN után merge; a KI0b a szerkesztő szavára elmarad („akkor hagyjuk teljesen”) |
| Szakirodalom-gazda (KI9, B40) | `local_6d976c47-5566-4a22-8c91-e54d9040b048` | #1290: az ellenőr 1 enyhe eltérése (az `ellenorzes` mező a végleges összefoglalóról szóljon) javítás alatt | zöld CI után merge; újabb Opus-kör nem kell |
| Károli-gazda (KI8) | `local_7d9f3c35-df52-4e5c-a3c4-0b6b581e0622` | 2. PR: csak a héber szórend (49 → 8); a Károli-teljesség 0,24 a (b) út szerint DT- és N-tétel, a kapu nem változik (a K54 bukó módjánál, KI13, újra elő) | KÉSZ után merge; a H1980/17 két alakját a szerkesztő elé hozza (D40 7.); utána a gazda kilép (D43) |
| Kiadás-HAMART-ISTENTISZT gazda | `local_370b9a5a-ad82-4e67-8c85-2fdc76df9a29` | tétlen, 292 ezres kontextus; a bevitel előtti mérése a VPS-en (`~/.pardes/f241_kiadas_hamart_ist/bevitel_elotti_meres/`), az ellenőrzőlistája az ágán (`5b538f352`, PR nélkül) | a D43 szerinti kiadás-gazda **friss sessionként** indul; ennek az ágát (ellenőrzőlista, KI2b) napló-PR-ként kell bevinni, utána a session archiválható (a szerkesztő igenjére) |
| A bevitel kész gazdái | doku `local_341ac49a…`, adat `local_6214ee81…`, adat-utód `local_2e8f4f78…`, kapuk `local_ea40bc59…`, függés `local_75cec6ff…` | kész, PR-juk bent | archiválásuk a `/takaritas`-sal, a szerkesztő igenjére |

**A gazdák címe:** mind az előd azonosítójára jelent. Indítás után üzenj a még dolgozóknak (KI0a, B40, Károli): a jelentés és a kérdés mostantól a te azonosítódra megy.

## A szerkesztőnél

- **Remote Control** a kapitány sessionjén: a szerkesztő kérte („igen 1-2”). Az előd az indítás után bekapcsolja; ha nem sikerült, kapcsold be, és push-értesítés megy a szerkesztőnek, ha S-lépés vár vagy a munka elakad.
- **Készenléti indítás** (a KI0a `/terv-futtat` szövegében): amíg a szerkesztő jelen van, indítsd előre a következő 1–2 merge után szabaddá váló lépések gazdáját „várj a jelre” utasítással; üzenet- vagy esemény-indította fordulóban csak kártya tehető ki.
- **A kiadás-gazda és a próza-gazda indítása** (D43) a szerkesztő következő üzenetére, egy kérdéssel.
- **Nyitott S-lépések:** H1980/17 (KI8, a Károli-gazda hozza), összevont C5 (KI20), kiadás (KI21), ANTROP-001 áttervezése (KU5).

## Félbehagyott, nem döntött

- A `kontextus_figyelo.py` 300 ezres orkesztrátori jelzése (D42 1.): kis kódlépés, Sonnet-alágens vagy a kiadás-gazda alágense; ma a hook 600 ezernél jelez.
- A külső modellek fogyasztásmérése (Codex-ablak / USD per elfogadott javítás) és a feladatsablon korlátja: kiadás utáni javaslat, nem tétel.
- A szerepszerződés-tábla `csoport` mezője (D43 3.): később.

## A K56-mérés

Jelentsd az első érdemi lépésig elhasznált kontextus-tokent, a SendMessage-kérdések számát az elődhöz, és az átadóból hiányzó, utólag pótolt tényeket. Az előd mérése (2026-12-19 15:50): kb. 125 ezer token, 0 kérdés, 2 pótolt tény (az utód azonosítója, és hogy az átadó két helye ellentmondott).
