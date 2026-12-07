<!-- Forrás: a 74b74525 integrátor Sonnet-alügynökének kutatása (2026-12-07), változatlanul; a szerkesztő kérdése: „Kell-e forrásolt kutatás a döntés mellé, mielőtt a kötet épül?”, a szava: „Igen, kutassuk”. Szúrópróba (az 5ab5a3dd integrátor, 2026-12-07, élő lekéréssel, 4 állítás): pypdf BSD-3-Clause — igazolt; Payhip e-mail + dátum bal felül, 5 letöltés — igazolt; Stripe Managed Payments 3,5% a teljes, adót is tartalmazó összegre a fizetési díjon felül — igazolt; Lemon Squeezy új regisztráció nincs, 2027-03-31-én leáll — igazolt, a „Stripe-hoz irányít” csak a menüben lévő linkből következik. -->

# PDF-védelem: forrásolt összevetés a DT1086-hoz

Lekérés dátuma minden forrásnál: 2026-12-07. Ahol nem találtam forrást, azt írom: **nem igazolt**.

## Fő lelet

A mérvadó, független forrásból **0 db** mér olyan vízjelezést, amely megmondja, mennyit csökkent a megosztás. Amit találtam, az gyártói állítás vagy gyakorlói vélemény. A DT1086 (látható név + rendelésszám, rejtett azonosító, 72 óra / 3 letöltés, nincs jelszó, nincs DRM) így **megerősíthető**, kis módosítással (l. a végén).

## 1. Látható és rejtett vízjel

- **Elriasztás.** Az Pragmatic Programmers a vevő nevét minden oldalra bélyegzi, és szerint „tisztességesen tartja az embereket"; számot nem közöl. Forrás: https://toolshed.com/2007/08/on-social-drm-p.html
- Microsoft Press: a név a lábléc része, „finom emlékeztető"; a döntés indoka a DRM-súrlódás elkerülése. Hatásmérés nincs. Forrás: https://learn.microsoft.com/en-us/archive/blogs/microsoft_press/watermarks-finding-a-balance-above-the-waterline
- **Eltávolíthatóság.** A LockLizard (DRM-et árul, tehát érdekelt) szerint a legtöbb vízjel könnyen eltávolítható; az ebook-vízjelet a fájl szerkesztésével (Calibre, Sigil) törlik, a rejtettet fájlnevek, CSS, képmetaadat átírásával. A hivatkozott kutatást nem adja meg. Forrás: https://locklizard.com/document-security-blog/ebook-social-watermarking
- Fórumválasz: ha a vízjel külön réteg (objektum), tisztán törölhető; ha az oldaltartalomba van égetve, torzítás nélkül nehéz. Gyenge forrás (fórum): https://techcommunity.microsoft.com/discussions/windowsinsiderprogram/how-do-i-remove-watermark-from-pdf-on-a-windows-pc/4389867/replies/4499853
- EUIPO: a látható vízjel általában kevésbé robusztus; a felhasználó-azonosító vízjel a nem engedélyezett példány forrásának követésére való. A PDF-ről külön nem szól. Forrás: https://euipo.europa.eu/anti-counterfeiting-and-anti-piracy-technology-guide/technologies-digital-media/digital-watermarks
- Az arXiv 2109.09712 (traitor-tracing, dokumentumvízjel) tartalmát nem tudtam kiolvasni (bináris válasz). **Nem igazolt.** Forrás (csak a keresési kivonat alapján): https://arxiv.org/pdf/2109.09712
- Független kísérlet arról, hányan veszik le a vízjelet: **nem igazolt**.

**Saját szerveren készítés:**
- pypdf: BSD-3-Clause; vízjel/bélyeg `merge_page()`-dzsel, `over=True` a bélyeg (felül). Források: https://pypi.org/project/pypdf/ , https://pypdf.readthedocs.io/en/stable/user/add-watermark.html
- qpdf: Apache 2.0 (titkosítás, struktúra, linearizálás; vízjelhez nem ez a fő eszköz). Forrás: https://qpdf.readthedocs.io/en/stable/license.html
- PyMuPDF: kettős licenc, nyílt AGPL vagy kereskedelmi (Artifex). Forrás: https://pymupdf.readthedocs.io/en/latest/about.html . Az AGPL következménye egy zárt VPS-szolgáltatásra: **nem ellenőriztem**, jogi olvasás kell; a pypdf-fel nem jár ilyen kérdés.

## 2. Kész szolgáltatások

| Szolgáltatás | Mit bélyegez | Ár / díj | Stripe | Forrás |
|---|---|---|---|---|
| Payhip | a vevő e-mailje + vásárlás dátuma, minden oldal bal felső sarok; csak álló oldal, 250 MB alatt; alapértelmezett letöltéskorlát 5 | Ingyenes: 5% tranzakciós díj; Plus 29 USD/hó + 2%; Pro 99 USD/hó + 0% (a fizetési szolgáltató külön) | az ár-oldal szerint Stripe/PayPal elérhető; a bekötés módját nem néztem | https://help.payhip.com/article/79-protecting-your-products , https://payhip.com/pricing |
| SendOwl | vevő neve + e-mail a rendelésből; a rendelésazonosítót ajánlja; időkorlátos link, letöltési korlát (pontos érték nincs az oldalon) | 39 / 87 / 159 USD/hó; a bélyegzés minden csomagban; tranzakciós díj nincs feltüntetve | Stripe és PayPal | https://www.sendowl.com/blog/tips-and-advice/what-is-pdf-stamping , https://www.sendowl.com/pricing |
| Gumroad | a bélyegzés tartalma **nem igazolt** (a súgóoldal üres volt) | közvetlen eladás 10% + 0,50 USD; Discover 30%; MoR 2025.01.01-től | saját feldolgozó | https://gumroad.com/pricing |
| Lemon Squeezy | PDF-bélyegzés **nem igazolt** | **új regisztráció nincs, 2027-03-31-én leáll** | átirányít a Stripe Managed Paymentshez | https://docs.lemonsqueezy.com/help/getting-started/fees |
| BookFunnel | a vevő e-mailje a PDF minden oldalának bal alsó sarkában; rejtett vízjel PDF-re nincs | Mid-List csomagtól; az árat nem találtam | nem vizsgáltam | https://authors.bookfunnel.com/help/watermarking-epub-and-pdf-files |
| WooCommerce Smart PDF Watermarking | név, e-mail, rendelés adatai | 39 USD (a terméklap szerint) | WooCommerce, nem a mi stackünk | https://woocommerce.com/document/smart-pdf-watermarking/ |

Következtetés: a kész szolgáltatók **e-mailt** bélyegeznek (Payhip, BookFunnel), nem nevet; ráadásul a Stripe Checkout/Managed Payments helyett saját fizetésük van. A saját megoldással nem veszítünk funkciót.

**Stripe Managed Payments:** 3,5% a teljes összegre (ÁFÁ-val), a fizetési mód díján felül; subscription külön, vita 15 USD jellegű díj. Forrás: https://support.stripe.com/questions/managed-payments-pricing . Magyar vállalkozásra érvényes-e és az e-könyv elfogadott-e termékkategóriaként: **nem igazolt** (az oldal az országokat nem sorolja); a Stripe ügyfélszolgálattól kell kérdezni. Forrás: https://stripe.com/managed-payments

## 3. DRM PDF-re

- **LockLizard:** a saját oldalon 5 995 USD/év (Enterprise) és 9 995 USD örök licenc szerepel, de az URL `purchase-old`, tehát lehet elavult; harmadik felek más számot adnak (500 USD/hó-tól). Az olvasó ingyenes saját viewer; mobilt listák támogatnak. Forrás: https://www.locklizard.com/purchase-old , https://www.capterra.com/p/127348/Lizard-Safeguard-PDF-Security/
- **Adobe Content Server:** az ár nem nyilvános, viszonteladón át megy; a viszonteladói becslések ellentmondanak (10 000 USD egyszeri vagy 25 000 USD/év), és érdekeltek. Forrás: https://locklizard.com/adobe-content-server , https://www.editionguard.com/?p=15101 . Az „hardened" könyvet csak RMSDK 10.0+ olvasók nyitják.
- **Readium LCP:** tranzakciós díj nincs, de kötelező éves tanúsítási díj; a mennyiség nem szerepel a találatban. LCP-s PDF-et az Adobe szoftver (Acrobat Reader) nem nyit, csak LCP-s olvasó (Thorium, FBReader stb.). Forrás: https://www.edrlab.org/?p=8870 (kivonat). Nem a mi léptékünk.
- **Valódi hatás:** csak gyártói állítás; független mérés **nem igazolt**. Az ACS-védelem eltávolító eszközei „könnyen megtalálhatók" (LockLizard állítja, versenytárs).
- **Vevői súrlódás:** külön olvasó, fiók/aktiválás, eszközkorlát; Microsoft Press ezért választotta a vízjelet: „bejelentkezés, PIN nélkül, minden eszközön" (6. pont forrása).

## 4. Jelszó és PDF-jogosultságok

- A pikepdf dokumentációja: a jogosultságjelzők „csak együttműködő nézőkre" kötelezők, a könyvtárak megkerülhetik. Forrás: https://pikepdf.readthedocs.io/en/latest/topics/security.html
- Aki bármelyik jelszót ismeri, titkosítatlan másolatot menthet. Forrás: https://qpdf.readthedocs.io/en/12.2/encryption.html
- Akadálymentesség: a másolás/kinyerés tiltása akadályozhatja a képernyőolvasót; Acrobat külön „Accessibility permission flag"-et kezel és kikerüli a korlátot ismert segítő eszközöknél, más nézők másként viselkednek. Forrás: https://helpx.adobe.com/acrobat/current/create-verify-pdf-accessibility.html
- Egy gyártói állítás (WPS): csak a megnyitási jelszó titkosítja ténylegesen; ez viszont kulcsot ad a vevőnek, aki szétosztja a jelszót is. Forrás: https://www.wps.com/office-quick-solution/pdf-troubleshooting/why-pdf-password-restrictions-fail-to-prevent-copying-and-printing/

Következtetés: a jelszó nélküli, tiltás nélküli döntés (DT1086) nem hagy ki valódi védelmet.

## 5. GDPR

- A vevő neve + rendelésszám személyes adat. A szabály csak jogalappal kezelhető.
- Egy BooXtream-megbízású fehér könyvre hivatkozó cikk (TeleRead, 2018) szerint: tájékoztatni kell a célról, és előzetes hozzájárulást ajánl; a szerző jogász bevonását javasolja. Forrás: https://teleread.org/2018/05/22/the-joys-of-watermarking-in-place-of-trad-drm-even-better-with-new-eu-privacy-safeguards/
- Alternatíva (nem a fenti cikk, hanem saját következtetés a 6(1)(f) szabályból): jogos érdek. Az EDPB 1/2024 iránymutatás 3 lépéses próbát kér (jogos érdek; szükségesség; mérlegelés), előzetes dokumentálással, és az érintett tájékoztatását a célról, a jogos érdekről és a tiltakozás jogáról. Forrás (a 2.0 változat dátuma a keresési kivonat szerint 2026-11): https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf . Hogy a név fájlba írása a próbán átmegy-e, **nem igazolt** forrásból; jogi vélemény kell.
- Az adatmegőrzés (mennyi ideig őrzöd a rendelés–példány összerendelést), a hozzáférési jog (a név a fájlban), harmadik fél címzett (a vevő maga adja tovább) a tájékoztatóba kerüljön. Előírt minta: **nem igazolt**.
- Adatminimalizálás: a név helyett rendelésszám vagy hash kisebb kitettség (a vizsgált cikkek is említik, hogy a kiadók néha egyedi kódot használnak név nélkül, EditionGuard: https://www.editionguard.com/?p=14252 ). Hivatalos hatósági ajánlás erre: **nem igazolt**.
- NAIH magyar iránymutatás erre a konkrét esetre: **nem igazolt** (nem találtam).

## 6. Mit csinálnak a kis kiadók

- Pragmatic Programmers: név minden oldalon, nincs DRM („nem tekintjük lopónak az olvasót"). Forrás: https://toolshed.com/2007/08/on-social-drm-p.html
- Microsoft Press: név a láblécben, 6 eszközig másolható. Forrás: Microsoft Learn (fent).
- Informit/Cisco Press: látható név + láthatatlan azonosító. Forrás: https://informit.com/store/faq_nondrm.aspx (kivonat)
- O'Reilly leállította a DRM-mentes közvetlen eladást (régi, másodlagos forrás): https://dayagainstdrm.org/node/2435
- Önálló szerzők eszközei: Payhip, SendOwl, BookFunnel e-mail-bélyeget használnak (2. pont).

## Ajánlás

**A DT1086 marad:** látható név + rendelésszám minden oldalon (egy diszkrét láblécben, `pypdf`-fel, a tartalom után), a rejtett azonosító a rendelésszám legyen (ne a név), és az olvashatóságot ne rontsd; tartsd a 72 óra / 3 letöltés korlátot.

**Módosítás (javaslat):** a rejtett azonosítót a metaadat mellett az oldaltartalom egy szövegsorába is tedd (a metaadat-törlés ne vigye el), és az adatkezelési tájékoztatóba a jogalap (6(1)(f) jogos érdek, dokumentált mérlegeléssel), a cél, a megőrzési idő, a tiltakozás joga kerüljön.

**Ár és haszon (saját becslés, nem forrás):** a módosítás kb. 1–2 session-óra (egy szkript + egy tájékoztató-bekezdés); a haszon: a névtelen rendelésazonosító a nyomozhatóságot adja kisebb adatkitettséggel, a rejtett jel pedig a metaadat-törlésen is átmegy. Kész szolgáltatásra váltás évi 0–1 800 USD körüli (Payhip/SendOwl listaár alapján) költséget jelentene, és e-mail-bélyeget ad név helyett; a Stripe-ről is le kellene mondani.

**A döntés kockázatai:**
1. A vízjel eltávolítható: a látható réteg törölhető, a metaadat letörölhető (a LockLizard szerint; független mérés nincs).
2. A hatás nem mért; a deterrencia a gyakorlók tapasztalata, nem adat.
3. GDPR: a név fájlba írása személyes adat; a jogalap és a tájékoztató jogi ellenőrzést kér.
4. Stripe Managed Payments: 3,5% + díjak; magyar vállalkozásra és e-könyvre való érvényessége nem igazolt.
5. PyMuPDF AGPL: ha használod, licencelés tisztázandó; pypdf BSD-3 ezt kikerüli.
6. Hamis vád veszélye: a fájlban lévő név nem bizonyít terjesztést (egy ellopott letöltési link ugyanazt a nevet hordozza); a „nem igazolt" jogi értékelés kell.
