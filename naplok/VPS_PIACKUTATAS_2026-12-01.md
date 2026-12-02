# VPS-piackutatás (az integrátor kereső alügynöke, Sonnet, 2026-12-01)

*Az integrátor (local_bd6a2240) kivonata az alügynök jelentéséből; a VPS-felmérés (vps-felmeres) 5. pontjához. 1 EUR ≈ 390 Ft; a bruttó 27% magyar ÁFÁ-val számolt [köv.], nem az oldalak adata. Semmit nem rendeltünk.*

## Jelöltek (nettó/hó → bruttó [köv.])
| Szolgáltató, csomag | vCPU | RAM / lemez | Hely | Nettó/hó | Bruttó/hó | Feltétel |
|---|---|---|---|---|---|---|
| Hetzner CX33 | 4 megosztott | 8 / 80 NVMe | NBG1, HEL1 | 8,99 € | ≈ 4 450 Ft | óradíj, havi plafon; az oldal szerint most nem rendelhető |
| Hetzner CX43 | 8 megosztott | 16 / 160 | NBG1, HEL1 | 16,49 € | ≈ 8 170 Ft | ua. |
| Hetzner CPX32 (HEL1) | 4 megosztott | 8 / 160 | HEL1 | 30,49 € | ≈ 15 100 Ft | ua. |
| Hetzner CPX42 (HEL1) | 8 megosztott | 16 / 320 | HEL1 | 59,49 € | ≈ 29 470 Ft | ua. |
| Hetzner CCX23 (HEL1) | 4 dedikált | 16 / 160 | HEL1 | 73,49 € | ≈ 36 400 Ft | óradíj |
| netcup RS 1000 G12.5 | 4 dedikált | 8 / 128 NVMe | Bécs, Nürnberg | 21,73 € (12 hós) | ≈ 10 760 Ft | 1/12/24 hó; az 1 hós ár magasabb, összeg nincs kiírva |
| netcup RS 2000 G12.5 | 8 dedikált | 16 / 256 NVMe | ua. | 40,70 € (12 hós) | ≈ 20 160 Ft | ua. |
| netcup VPS 1000 / 2000 | 4 / 8 vCore | 8/128 · 16/256 | ua. | 14,50 / 26,92 € (12 hós) | ≈ 7 180 / 13 330 Ft | ua. |
| ATW.hu Intel E5-2690v4 | 4 / 8 megosztott | 8/80 · 16/160 NVMe | Budapest (Dataland) | 4 400 / 8 390 Ft | ≈ 5 590 / 10 660 Ft | 1 hó / 3 hó / 1 év |
| ATW.hu AMD EPYC Rome | 4 / 8 megosztott | 8/160 · 16/320 | Budapest | 7 570 / 14 730 Ft | ≈ 9 610 / 18 710 Ft | ua. |
| ATW.hu Ryzen 7950X | 4 / 8 dedikált | 16/120 · 32/240 | Budapest | 22 500 / 45 000 Ft | ≈ 28 580 / 57 150 Ft | ua. |
| Forpsi 4-8 / 8-16 Linux | 4 / 8 megosztott | 8/80 · 16/160 SSD | nincs megadva | 4 200 / 7 600 Ft | ≈ 5 334 / 9 652 Ft | havi, negyedéves, éves |
| Hostinger KVM 4 / KVM 8 | 4 / 8 | 16/200 · 32/400 NVMe | DE, FR, LT | 4 439 / 8 879 Ft (24 hó előre) | ÁFA nincs kiírva | megújítás 11 299 / 20 169 Ft |
| Contabo Cloud VPS 4 / 8 | 4 / 8 megosztott | 8/100 · 24/300 | EU | 4,40 / 11,20 € (24 hós) | ≈ 2 180 / 5 550 Ft | havi szerződéshez setup díj |
| Webkomfort (konfigurátor) | állítható | alap 1/2/15 | BIX, Budapest | alap 2 340 Ft | 2 972 Ft | nagyobb méret ára, kötöttség nincs kiírva |
| Syslock Performance VPS | 4 / 8 dedikált | 16/160 · 32/240 | Hetzner-helyek [köv.] | ár nem derült ki | – | havi |
| OVH VPS-2 / VPS-4 | 4 / 8 | 8/75 · 24/200 | ? | 8,50 / 23,37 USD-tól | – | ÁFA, kötöttség nem derült ki |
| IONOS VPS L+ / XL+ | 4 / 8 | 8/240 · 16/480 | US/UK/DE/ES | 25 / 47 USD (US oldal) | – | havonta felmondható, 30 nap visszafizetés |
| DigitalOcean CPU-Optimized | 4 / 8 dedikált | 8 · 16 | FRA, AMS | 84 / 168 USD | – | túl drága |

Nem elérhető vagy nem nézett: UpCloud (403), Scaleway, Vultr (403), Rackhost (csak bejelentkezés), DotRoll, Tárhely.Eu, Webonic, Mhosting.

## Az alügynök sorrendje
- **(a) 4 vCPU / 8 GB:** 1. netcup RS 1000 (dedikált, ≈ 10 760 Ft, 12 hós ár); 2. Hetzner CX33 (óradíj, kötöttség nélkül, most nem rendelhető); 3. ATW.hu 4/8 (magyar számla, Budapest, megosztott).
- **(b) 8 vCPU / 16 GB:** 1. netcup RS 2000 (dedikált, ≈ 20 160 Ft); 2. Hetzner CX43 / CPX42; 3. ATW.hu AMD EPYC 8/16/320 (≈ 18 710 Ft).

## Rendelés előtt ellenőrizendő
A netcup 1 hós ára és setup díja; az ÁFA országa és a számla; a CPU steal mérése a próbaidőben (`vmstat 1`, `top` st); a Hetzner elérhetősége; a felmondási feltételek (ATW, Syslock, Forpsi); a Syslock ára.
