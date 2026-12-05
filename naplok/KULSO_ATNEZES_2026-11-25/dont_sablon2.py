import sys, os, re, html
sys.stdout.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sorok = [s.rstrip('\n').split('\t') for s in open(os.path.join(ITT,'sablon_dontes.tsv'), encoding='utf-8')][1:]
ELO = {'jm.t': 'a jelmagyarázat soronként tördelt bekezdés, és a PaRDeS-meghatározások a szerkesztőéi; az átírás széttörte és megváltoztatta (pl. a Sod)',
       'kolofon.szerzoseg': 'a szerzőségi átláthatóság („generált”, „mesterséges intelligencia”) nem gyengülhet',
       'kolofon.hogyan': 'a „Hogyan idézd” sor most dőlt el (F0.49), az URL-szerkezet nem változhat',
       'kolofon.modszer': 'jóváhagyott módszertani állítás', 'kolofon.hatokor': 'a hatókör korlátjának kimondása marad',
       'kolofon.megjeloles': 'licencmegjelölés: jogi szöveg', 'irod.licenc': 'licencmegjelölés: jogi szöveg',
       's9.tanu.forras': 'a forrás saját neve és licence nem cserélhető leírásra', 'res.szakirodalom': 'a keresés forrása (OpenAlex, Crossref) kiesett'}
KULCS = {'fej.tagabb': 'kiesett a kizárási szabály („ha egy hely csak ezen át tartozna ide, kimarad”)',
         'tartalom.olvasoi': 'kiesett a szerzőségre utalás', 'k3.indok.szerkesztoi_zaro': 'kiesett, hogy a szerkesztő zárta ki',
         's7.alat.modszer': 'kiesett, hogy az indoklás a szerkesztőé', 's4.p9.bevezeto.ures': 'jelentése megváltozott (új állítás)',
         's6.olvasoi.nincs': 'a teljes gyűjteményen mért negatív lelet „nem közöl”-re gyengült', 's6.ures': 'ugyanaz: mért negatív lelet gyengült',
         's6.min.olvasoi.nincs': 'mért negatív lelet és következtetés gyengült', 's6.min.parok.nincs': 'mért negatív lelet gyengült',
         's9.tanu.glossa': 'kiesett a licenc (közkincs)', 's9.tanu.lab': 'a tanúk forrásneveinek felsorolása marad',
         's9.lxx.szokasos': 'kiesett a fenntartás: „ez önmagában nem lelet”', 's9.lxx.szokasos.szocsalad': 'kiesett a fenntartás: „ez önmagában nem lelet”'}
ki = []
for k, regi, dont, d, ind in sorok:
    if d == 'elfogadva':
        ok = next((v for p, v in ELO.items() if k.startswith(p)), None) or KULCS.get(k)
        if ok:
            d, dont, ind = 'elvetve', regi, ok
        else:
            dont = re.sub(r'\[(szóismertetés|a szó előfordulásai|teljes szócikk|szónézet)\]\(/szo/', '[szó-lap](/szo/', dont)
            if dont != regi and 'szó-lap' in dont and 'szó-lap' not in ind and '/szo/' in dont: ind = (ind + '; ' if ind else '') + 'hivatkozás neve: szó-lap (D25)'
    ki.append((k, regi, dont, d, ind))
from collections import Counter
c = Counter(x[3] for x in ki); print(c)
with open(os.path.join(ITT,'sablon_dontes_v2.tsv'),'w',encoding='utf-8') as f:
    f.write('kulcs\tregi\tdontott\tdontes\tindok\n')
    for x in ki: f.write('\t'.join(x)+'\n')
E = lambda s: html.escape(s)
el = [x for x in ki if x[3]=='elfogadva']; ev = [x for x in ki if x[3]=='elvetve']
def tabla(rows, cim):
    t = [f'<h2>{cim} ({len(rows)})</h2><table><tr><th>kulcs</th><th>régi</th><th>új (döntött)</th><th>megjegyzés</th></tr>']
    for k, r, dd, d, i in rows:
        t.append(f'<tr><td class=k>{E(k)}</td><td>{E(r)}</td><td>{E(dd if d=="elfogadva" else "— marad a régi —")}</td><td>{E(i)}</td></tr>')
    return ''.join(t) + '</table>'
doc = f'''<!doctype html><html lang=hu><meta charset=utf-8><title>Sablontábla: döntött tervezet</title>
<style>body{{font:14px/1.45 system-ui,sans-serif;margin:24px;max-width:1400px}}table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #ccc;padding:4px 6px;vertical-align:top}}th{{background:#f3f3f3;position:sticky;top:0}}td.k{{font-family:monospace;font-size:12px;white-space:nowrap}}h2{{margin-top:28px}}</style>
<h1>Sablontábla — a GPT-6 Sol tervezete, integrátori döntéssel (2026-11-25)</h1>
<p>1024 sor; a Sol 437-et javasolt átírni. <b>Elfogadva: {c["elfogadva"]}</b> · <b>elvetve: {c["elvetve"]}</b> (a régi marad) · változatlan: {c["marad"]}.
Elvetési szabályok: sérült paraméter; megváltozott hivatkozási cél; kieső forrás-, licenc- vagy szerkesztői megjelölés; megváltozott jelentés; a mért negatív lelet gyengítése; a jelmagyarázat és a kolofon jogi/szerzőségi sorai. A szónézet-hivatkozás neve mindenütt „szó-lap” (D25).
Ez tervezet: a repóba csak a jóváhagyásod után, a generátor gazdáján át kerül; a beépítés után a TEREMT-001-en mérjük, a 112 hibából mennyi marad.</p>
{tabla(el, "Elfogadott átírások")}{tabla(ev, "Elvetett átírások (a régi szöveg marad)")}</html>'''
open(os.path.join(ITT,'sablon_dontes.html'),'w',encoding='utf-8').write(doc)
