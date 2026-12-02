Fő lelet (bruttó, 27% áfával, Ft/hó): A módban (egész munkanap, 330 óra) a legolcsóbb a Hetzner CX43 (8 vCPU Intel/AMD, 16 GB) ~7 718 Ft (kikapcsolva is számláz, tehát ez a havi plafon; a Webkomfort 8 560 Ft-nál olcsóbb), a hiperskálázók közül a GCP e2-standard-4 ~27 740 Ft; B módban (60/120/200 óra) a Hetzner CX43 törlés+snapshot módszerrel ~1 076 / 1 817 / 2 806 Ft, a hiperskálázók közül ~7 100–7 200 / 11 700–12 400 / 17 800–19 300 Ft (AWS t3.xlarge, GCP e2, AWS m7g); egyik felhő sem lesz olcsóbb a Webkomfortnál, csak a Hetzner CX43 és a B mód.

Lekérés dátuma: 2026-12-02. Jelölés: [M] élőben olvasott, [K] számított, [nem igazolt].

## Alapok
- Árfolyam [M] (ECB-referencia, Frankfurter API, 2026-12-01): 1 EUR = 368,55 HUF = 1,0907 USD, ebből 1 USD = 337,90 HUF [K].
- Áfa: a kért 27% [K] (szorzó 1,27). Valóságban a Hetzner német ÁFÁ-t (19%) vagy fordított adózást is alkalmazhat, az AWS/Google elszámolása is cégfüggő: [nem igazolt], a számok a kért 27%-kal készültek.
- Összevetési alap: Webkomfort fix VPS, 8 vCore Xeon E5 v4, 16 GB, 50 GB SSD: 8 560 Ft/hó bruttó (a megrendelésből adott, nem újraellenőrizve), nettó 6 740 Ft [K].
- A mód = 330 óra/hó, ha az idő többi részében leállítjuk (AWS/GCP: leállítva csak a lemez számláz). 24/7 = 730 óra. B = 60/120/200 óra/hó, leállítva a többi.
- Régió: AWS eu-central-1 (Frankfurt); GCP europe-west3 (Frankfurt); Hetzner Németország (NBG1/FSN1).

## Összevető táblázat (bruttó Ft/hó, 27% áfával, 1 USD = 337,9 Ft, 1 EUR = 368,55 Ft)
A = 330 óra (a nem futó időben leállítva), A24 = 730 óra. Hetznernél az „A” oszlop = havi plafon (a leállított szerver is számláz); a törlős változat külön sorban.

| Szolgáltató / típus | CPU | Óradíj (net) | A 330 ó | A24 730 ó | B 60 ó | B 120 ó | B 200 ó | Megjegyzés |
|---|---|---|---|---|---|---|---|---|
| Hetzner CX43 (8 vCPU/16 GB/160 GB NVMe) | Intel vagy AMD, a generáció nem megadott (ezt a lap „régebbi, megbízható generáció”-nak írja) | 0,0264 EUR [M] | 7 718 (plafon) / 4 412 (törlős) | 7 718 | 1 076 | 1 817 | 2 806 | az oldalon „currently unavailable” jelzés; osztott vCPU-k; 8 vCPU, mert 16 GB-hoz ez a legkisebb CX |
| Hetzner CAX31 (ARM, Ampere; 8 vCPU/16 GB/160 GB) | Ampere Altra (ARM) | 0,0344 EUR [M] | 10 059 (plafon) / 5 648 (törlős) | 10 059 | 1 301 | 2 267 | 3 555 | ARM; „currently unavailable” az oldalon |
| Hetzner CPX42 (8 vCPU/16 GB/320 GB) | AMD (generáció nem megadott) | 0,0953 EUR [M] | 32 759 (plafon) / 15 055 (törlős) | 32 759 | 3 011 | 5 687 | 9 256 | Finnországban a havi plafon olcsóbb: lásd a táblázat alatti megjegyzést |
| Hetzner CCX23 (4 vCPU dedikált/16 GB/160 GB) | AMD, dedikált (generáció nem megadott) | 0,1178 EUR [M] | 40 482 (plafon) / 18 530 (törlős) | 40 482 | 3 643 | 6 951 | 11 362 | a legjobb magonkénti sebesség a Hetzneren, de a legdrágább |
| AWS m7g.xlarge (ARM) | Graviton3 2,5 GHz | 0,1955 USD [M] | 30 436 | 64 853 | 7 205 | 12 368 | 19 251 | ARM; leállítva csak a lemez |
| AWS t3.xlarge (burstable) | Intel Skylake/Cascade Lake (a Vantage „Skylake E5 2686 v5”-öt ír) | 0,192 USD [M] | 29 941 | 63 757 | 7 115 | 12 187 | 18 951 | CPU-kredit-csapda: lásd lent |
| AWS m7i.xlarge | Intel Sapphire Rapids, 3,2 GHz (Vantage) | 0,2415 USD [M] | 36 951 | 79 264 | 8 390 | 14 737 | 23 199 | a legjobb egyszálú x86 az AWS-en |
| AWS m7a.xlarge | AMD EPYC 9R14 (Genoa) (Vantage) | 0,27772 USD [M] | 42 080 | 90 610 | 9 322 | 16 602 | 26 308 | a vCPU egy valódi mag, nincs SMT |
| GCP e2-standard-4 | változó: Broadwell/Haswell/Skylake/AMD Rome (nem választható) | 0,1727 USD [M] | 27 740 | 58 243 | 7 150 | 11 726 | 17 826 | nincs tartós használati kedvezmény; CPU-generáció esetleges (egyszálú futásnál ingadozó) |
| GCP n2-standard-4 (tartós használati kedvezménnyel) | Intel Ice Lake / Cascade Lake | 0,2502 USD [M] | 36 609 | 66 845 | 9 146 | 15 717 | 24 228 | kedvezmény max. 20%-ig [M]; a lépcsők: [nem igazolt]; kedvezmény nélkül 730 ó: 82 521 Ft |
| GCP n4-standard-4 | Intel Emerald Rapids | 0,2141 USD [M] | 33 603 | 71 212 | 8 216 | 13 858 | 21 380 | nincs tartós kedvezmény; a lemez Hyperdisk Balanced, annak ára [nem igazolt] (pd-balanced árával becsülve) |
| Webkomfort (alap) | Xeon E5 v4 (Broadwell) | | 8 560 | 8 560 | 8 560 | 8 560 | 8 560 | fix, havonta felmondható |

Megjegyzés a CPX42 sorhoz: a Finnországi (HEL1) havi plafon 59,49 EUR nettó = 27 845 Ft bruttó [K]; az óradíjat Finnországra az oldal nem külön adja, a táblázat a német óradíjjal és plafonnal számol. A Finnországi CCX23 plafon: 73,49 EUR = 34 398 Ft bruttó [K].
A hiperskálázók B soraiban a legnagyobb tétel a mindig számláló lemez (AWS 50 GB gp3: 4,76 USD; GCP 50 GB pd-balanced: 6,00 USD), ezért a 60 órás futás is ~7 100–9 300 Ft.
Hollandia (europe-west4) a GCP-n olcsóbb [M, harmadik fél]: n2-standard-4 0,2138, n4-standard-4 0,1905 USD/ó; n4 NL: 30 261 / 63 819 Ft (330 / 730 ó), 7 609 / 12 642 / 19 354 Ft (B).

## Tételek, amelyekből a számok állnak
- AWS Frankfurt [M] (hivatalos EC2 árfájl, publikálva 2026-12-01): óradíjak fent; gp3 0,0952 USD/GB-hó (50 GB = 4,76 USD); EBS snapshot 0,054 USD/GB-hó; nyilvános IPv4 0,005 USD/ó (használatban és tétlenül is; [M] az AWS VPC árlapon, Frankfurt-specifikus: [nem igazolt]). Az automatikusan kapott IPv4 leállításkor felszabadul, így B módban csak a futó órákra jön (számolva); Elastic IP-nél 730 ó mindig, 3,65 USD/hó.
- GCP Frankfurt [M, harmadik fél: gcloud-compute.com, a Google árlapjából]: óradíjak fent, pénznem a lapon nem jelölt, USD-nek vettem; pd-balanced 0,12 USD/GB-hó (50 GB = 6,00 USD); külső IPv4 0,005 USD/ó standard VM-en [M, keresési találat a Google VPC árközleményre]; az ideiglenes IP leállításkor felszabadul (számolva csak futó órákra).
- Hetzner [M] (hetzner.com/cloud/cost-optimized, general-purpose, regular-performance): az ár „incl. IPv4”, a szerver lemeze beépített NVMe (160 GB ≥ 50 GB); nettó árak. Külön IPv4 és snapshot ár hivatalos forrásból nem igazolt: a törlős B sor 0,0143 EUR/GB-hó snapshot árral (harmadik fél, [nem igazolt]), 50 GB-ra 0,72 EUR nettó/hó számolva (valójában tömörített méret számít, ennél kevesebb lehet), és a megőrzött elsődleges IPv4 kb. 0,50 EUR/hó [nem igazolt, nincs a számban].

## Buktatók
- Hetzner: a kikapcsolt szerver is számláz [M] (docs.hetzner.com/cloud/billing/faq: a bill a szerver létezésétől a törléséig jár; a havi plafon felett nem megy). A B módhoz ezért törlés + snapshot kell: minden indításkor új szerver a snapshotból (az IPv4 változik, ha nem tartod meg a primary IP-t: +~0,50 EUR/hó [nem igazolt]), a törlős számolás csak a futó órákat és a snapshotot fizeti. Az óradíj óra-kerekítéses: néhány perc is egy teljes óra [M]; egy 20–35 perces futás tehát 1 órát számláz.
- Hetzner ársor: a 2026-os áremelések (április 1., és 2026-06-15 új rendeléseknél) után az árak magasak; a CX/CAX/CPX oldalakon a „Create” gomb „currently unavailable” (a kínálat nem igazolt, hogy mai rendeléssel elérhető-e).
- Kimenő forgalom: Hetzner 20 TB/hó benne van, felette 1 EUR/TB [M, cost-optimized oldal]; AWS 100 GB/hó ingyenes [M], utána a kimenő forgalom ára Frankfurtban [nem igazolt] (az AWS VPC árlap példában 0,09 USD/GB); GCP: az első 1 GiB/hó ingyenes az Európába menő forgalomnál [M, keresési találat], a további díj és minden ingyenes keret [nem igazolt]. Egy tesztfuttató gépnél ez elhanyagolható.
- AWS t3.xlarge: burstable; az alapteljesítmény 4 vCPU-nál ~40% (a Vantage lapja nem adta meg, [nem igazolt]), az „unlimited” üzemmódban a többlet CPU-percek külön díjasak (a tarifa [nem igazolt]); egy folyamatos, egyszálú 20–35 perces futás kimeríti a krediteket, ezért nem ajánlott nehéz futásra.
- GCP e2: a CPU-generáció nem választható (Broadwell–Rome), az egyszálú sebesség ezért ingadozhat; az e2 nem kap tartós használati kedvezményt, az N4/C4 sem [M].
- GCP N2: a tartós használati kedvezmény a használt időarányában nő; 60–200 óránál (≤27% használat) gyakorlatilag nincs [K].
- Minimális számlázási egység: AWS és GCP másodperces, 60 másodperc minimummal [M AWS; GCP: [nem igazolt]]; Hetzner óránkénti, felfelé kerekítve [M].
- Spot/preemptible (csak megjegyzés): AWS m7i spot 0,081 USD/ó, m7g 0,098, m7a 0,095 [Vantage, a régió nem jelölt, us-east árnak tűnik: [nem igazolt]]; GCP spot (Frankfurt, harmadik fél): e2 0,1036, n2 0,1179, n4 0,1275 USD/ó. Megszakítás kockázata: a gép bármikor leállítható, egy 20–35 perces futás ilyenkor elvész; a lemez marad, de a futást újra kell indítani. Hetznernek nincs spotja.
- ARM (m7g, CAX31, c4a): a Python-függőségek (natív kerekek) ARM-alkalmassága nem ellenőrzött.
- A hiperskálázók mind drágábbak az összevetési alapnál (8 560 Ft) még a 200 órás B módban is (kb. 17 800+ Ft); a Webkomfort 730 órában is olcsóbb, mint bármelyik hiperskálázó 330 órában. Csak a Hetzner CX43 és CAX31 fér alá, és csak ha a „currently unavailable” megszűnik.

## Források (lekérve 2026-12-02)
- Árfolyam: https://api.frankfurter.dev/v1/latest?from=EUR&to=HUF,USD (2026-12-01)
- AWS EC2 Frankfurt hivatalos árfájl: https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/eu-central-1/index.json (publikálva 2026-12-01); https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/EU%20(Frankfurt)/Linux/index.json
- AWS VPC/IPv4: https://aws.amazon.com/vpc/pricing/ ; AWS EC2 on-demand: https://aws.amazon.com/ec2/pricing/on-demand/ ; EBS: https://aws.amazon.com/ebs/pricing/
- AWS CPU-adatok és spot: https://instances.vantage.sh/aws/ec2/m7i.xlarge (és m7a, m7g, t3)
- GCP óradíjak: https://gcloud-compute.com/e2-standard-4.html (és n2-, n4-, c4-, c4a-standard-4); lemez: https://gcloud-compute.com/diskpricing.html
- GCP tartós használati kedvezmény: https://docs.cloud.google.com/compute/docs/sustained-use-discounts ; IPv4: https://cloud.google.com/vpc/pricing-announce-external-ips (keresési találat)
- Hetzner: https://www.hetzner.com/cloud/cost-optimized/ ; https://www.hetzner.com/cloud/general-purpose/ ; https://www.hetzner.com/cloud/regular-performance/ ; https://docs.hetzner.com/cloud/billing/faq/ ; https://www.hetzner.com/pressroom/standardization-and-price-adjustment-of-our-server-products/
- Nem igazolt: Hetzner snapshot és IPv4 ára (harmadik fél keresési találat); GCP Hyperdisk, kimenő forgalom; AWS Frankfurt kimenő forgalom; Webkomfort ára (a megbízó adata).
