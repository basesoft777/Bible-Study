import sys, re, os
sys.stdout.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sorok = [s.rstrip('\n').split('\t') for s in open(os.path.join(ITT,'sablon_ellenorzes.tsv'), encoding='utf-8')][1:]
LINK = re.compile(r'\]\(([^)]*)\)|href="([^"]*)"')
P = re.compile(r'\{[^}]*\}')
def linkek(s): return sorted(a or b for a, b in LINK.findall(s))
ki = []
for k, regi, uj, valt, ok, ph, tilt in sorok:
    if valt != 'igen':
        ki.append((k, regi, regi, 'marad', '')); continue
    okok = []
    if ph == 'igen': okok.append('paraméter sérült')
    if linkek(regi) != linkek(uj): okok.append('hivatkozás célja megváltozott')
    if re.search(r'[Ff]orrás', regi) and not re.search(r'[Ff]orrás|forrás', uj): okok.append('forrásmegjelölés kiesett')
    if 'szerkesztői' in regi and 'szerkesztői' not in uj: okok.append('a szerkesztői jelölés kiesett')
    if okok:
        ki.append((k, regi, regi, 'elvetve', '; '.join(okok)))
    else:
        uj2 = uj.replace('teljes szócikk](/szo/', 'szó-lap](/szo/')   # D25: a szónézet neve „szó-lap”
        ki.append((k, regi, uj2, 'elfogadva', 'D25: szó-lap' if uj2 != uj else ''))
from collections import Counter
print(Counter(x[3] for x in ki))
print(Counter(x[4] for x in ki if x[3]=='elvetve').most_common())
with open(os.path.join(ITT,'sablon_dontes.tsv'),'w',encoding='utf-8') as f:
    f.write('kulcs\tregi\tdontott\tdontes\tindok\n')
    for x in ki: f.write('\t'.join(x)+'\n')
