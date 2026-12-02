**Fő lelet: a megadott oldal (Nexi Central Europe) nem kereskedői termék, hanem a bankoknak szolgáltató feldolgozó üzletág ismertetője; ott magyar webshop-elfogadás nem rendelhető. A kereskedői termék a Nexi Checkout (régi Nets Easy), de magyar elérhetőségét, magyar díját és szerződő bankját élő oldal nem igazolja; a nyilvános díjlista német.**

Felmérés fiók nélkül (ts=2026-12-02): semmit nem regisztráltam, űrlapot nem küldtem, senkinek nem írtam. Jelölés: [M] olvasott, [K] következtetés, [nem igazolt]. Modell: `claude-sonnet-5-5`, a kért Sonnet.

## 1. Melyik termék illik ránk

- A megadott oldal a kártyaelfogadás „feldolgozását” (kibocsátás/elfogadás, POS/ATM-kezelés, átjáró fizikai és virtuális terminálokhoz) írja le; kereskedői ajánlat, ár, ajánlatkérő űrlap nincs rajta [M] https://www.nexicentraleurope.com/hu/digitalis-fizetesi-megoldasok/
- A „Rólunk” szerint a Nexi Central Europe a pénzügyi intézmények, központi bankok, vállalatok és az állami szektor számára épít infrastruktúrát; a magyar jogalany a Nexi Hungary Zrt. (1117 Budapest, Alíz u. 3.; +36 1 4212 200); a kereskedői fiókhoz külön linket nem ad [M] https://www.nexicentraleurope.com/hu/rolunk/, https://www.nexicentraleurope.com/hu/cegadatok/, https://www.nexicentraleurope.com/hu/kapcsolatok/
- A csoport kereskedői e-commerce oldala (https://www.nexigroup.com/en/business/retailers-and-merchants/e-commerce/) fizetőoldalt, beágyazást (iframe/lightbox), plugineket, SDK-t, ismétlődő fizetést említ, de a fizetési módok listája olasz piacra szabott (Bancomat Pay, MyBank, Blik stb.) [M]; a `/hu/` útvonal a nexigroup.com-on 404 [M]. Magyar kereskedői oldalt nem találtam.
- Az ügyfél-oldali termék a **Nexi Checkout** (Easy): kódolás nélküli Paylinktől a beágyazott vagy Nexi-tárolt fizetőoldalig, mobil SDK-val, pluginekkel [M] https://developer.nexigroup.com/nexi-checkout/en-EU/docs/
- **Bankszerződés, egyéni vállalkozó, mellékállás:** erre nincs nyilvános állítás [nem igazolt]. [K] A magyar kártyaelfogadás hagyományosan banki szerződés (OTP SimplePay, UniCredit vPOS stb.); a Nexi feldolgozóként a háttérben van. A UniCredit vPOS-fejlesztői segédlet „Nexi-sablonra” épül, de a letöltés blokkolt, a kapcsolat nem igazolt [nem igazolt]. Egy harmadik forrás szerint a Nexi elfogadást kötő területi képviselő azonosítja az ügyfelet [M, versenytárs forrása: https://www.mollie.com/growth/mollie-vs-nexi, egyoldalú].

## 2. Ismétlődő és egyszeri fizetés

- Az Easy Payment API „egyszeri és előfizetéses (ismétlődő) fizetést” kezel; a `Create payment` kérésben `subscription` (időtartam, intervallum) és `unscheduledSubscription` objektum van; `charge=true` az előfizetés automatikus terheléséhez [M] https://developer.nexigroup.com/nexi-checkout/en-EU/api/payment-v1/
- Az alapértelmezett a foglalás, nem a terhelés: az azonnali terhelést be kell állítani [M, ugyanott]. Az ügyfél nélküli terhelés (tokenes MIT) a Checkoutnál külön leírt folyamat [nem igazolt]: csak az XPay/Paygate oldalak írnak „tokenizálás, majd későbbi terhelés” menetet (https://developer.nexigroup.com/xpaycee/en-EU/docs/recurring-payments/), az más termék.
- Egyszeri vásárlás (modul, cikk, PDF) a Paylinkkel vagy a fizetőoldallal megoldható [M, a start oldal].

## 3. Díjak

- Magyarra nincs nyilvános ár; **ajánlatkérés kell**. A Hungary-oldal és a magyar ajánlatkérő űrlap nincs [nem igazolt].
- Az egyetlen nyilvános lista a német: Starter (évi 500 000 € forgalomig): belépés 29 €, havi 19 €, kártya (Visa/MC/Apple/Google Pay) 1,69% + 0,20 €; ha 6 hónapban 10-nél kevesebb tranzakció, a havidíj 39 €. Standard (500 000 € felett): 0 €, 0 €, 1,29% + 0,15 €. Az EGT-n kívüli kártya 2,99%, vállalati 2,79% / 3,79% [M] https://www.nexi.de/en/bezahlloesungen/checkout/prices — német kereskedőre szól, magyarra nem vihető át [K].
- Ránk a Starter lenne a mérték [K]: egy 6 USD-s havi tagnál a fix 0,20 € a bevétel kb. 3,5%-a, és a 19 €/hó alapdíj kis forgalomnál (kevés előfizető) jelentős fix teher.

## 4. Fizetési módok, pénznem, kifizetés

- Kártya (Visa, MC, Maestro, Amex), Apple Pay, Google Pay, PayPal mindenhol; a helyi módok országhoz kötöttek (Swish SE, Vipps NO, SEPA DE/AT stb.); magyar helyi mód (pl. utalás) a listán nincs [M] https://developer.nexigroup.com/nexi-checkout/en-EU/docs/payment-methods/
- Pénznemek (HUF, EUR, USD) és a HUF-kifizetés: [nem igazolt]; a csoport oldala „minden pénznemet” és DCC-t említ, de ez az olasz kereskedői oldal.

## 5. Számlázás, MoR

- Számlázó-integráció (Billingo vagy más): sehol nem találtam [nem igazolt]. A rendszer fizetési rendszer, nem viszonteladó; MoR-szerep nincs [K]: külföldi vevőnél az ÁFA és a számla a miénk (az EU-s OSS és az UK/US szabályok is), vagyis a DT979 Managed Payments-előnye elvész.

## 6. Fejlesztői oldal

- Dokumentáció, API-referencia, JS SDK, mobil SDK (Android/iOS), webshop-pluginek, webhookok (az API „notifications” és a „webhooks” állapotkövetés) [M] a start oldal és az API-oldal. Sandbox: `https://test.api.dibspayment.eu`, `https://test.checkout.dibspayment.eu/v1/checkout.js`, teszt kulcsok és mintakártyák [M] https://developer.nexigroup.com/nexi-checkout/en-EU/docs/test-environment/ — a teszt-fiók megnyitásához fiók kellhet [nem igazolt].

## Összevetés a Stripe-pal

| | Nexi Checkout | Stripe (a `BDB_KIADVANY_ALLAPOT.md` szerint) |
|---|---|---|
| Díj | ajánlatkérés; német minta 1,69% + 0,20 €, +19 €/hó, 29 € belépés | a kártyadíj a fájlban nincs; MP +3,5%; átváltás 2% |
| Előfizetés | API-n van (`subscription`); a Checkout-tokenes MIT részlete [nem igazolt] | beépített; csak Checkout/Payment Links mellett MP |
| MoR | nincs [K] | MP: igen (Sold through Link, LLC), DT979 |
| Fióknyitás ideje | [nem igazolt]; személyes azonosítás és banki szerződés [versenytárs szerint] | a fióknyitás a szerkesztő külön szava; idő a fájlban nincs |
| Integráció (session-óra) | [K] 6–10 óra (új API, webhook, számlázás, ÁFA, saját MoR-teendő) | a fájlban nincs szám; [K] 4–6 óra |
| Magyar elérhetőség | [nem igazolt] | igen (ssa/hu 1.1) |

## Ítélet

[K] Nexi nem előny: nincs MoR, nincs nyilvános magyar ár, bankszerződés kell, és a megadott oldal nem is kereskedői. A Stripe-döntést (DT978/DT979) nem ingatja meg.

**Kérdés a szerkesztőnek (döntés):** Marad a Stripe (DT978), és a Nexit most elengedjük; ha mégis látni akarod, az árat egyetlen ajánlatkéréssel (külső közlés: csak a te szavadra; a Nexi Hungary +36 1 4212 200) lehetne megkérdezni. Javaslat: elengedjük. Elengedjük?
**Döntés (a szerkesztő, 2026-12-02, szó szerint): „Igen, marad a Stripe”.** A Nexi elengedve; a DT978/DT979 változatlan.
