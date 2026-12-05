"""Független második szem a karcsúsítás diffjére: Gemini 4 Hydrogen (más gyártó, mint a tervező Sol), batch.
  python futtat_batch4.py [--proba]"""
import glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat_batch as fb
MODELL = 'google/gemini-4-hydrogen'
AR = (0.75, 3.75)
ITT = fb.ITT
diff = open(glob.glob(os.path.join(ITT, 'karcs_diff_batch_*', 'karcs_diff_1.txt'))[0], encoding='utf-8').read()
ind = open(os.path.join(fb.JEGYZET, 'INDITAS_2026-11-28.md'), encoding='utf-8').read()
javitasok = '\n'.join(l for l in ind.splitlines() if 'javítás' in l.lower() or 'Harmadik javítás' in l)
fajlok = ['CLAUDE.md', 'MUNKAMENET.md', 'BRIEF_SABLON.md', 'CSAPDAK.md', '.claude/commands/kovetkezo.md',
          '.claude/agents/vegrehajto-opus.md', '.claude/agents/vegrehajto-sonnet.md', 'IRANY.md']
mell = ''.join(f'\n\n# FÁJL (jelenlegi): {f}\n' + fb.git_show(f) for f in fajlok)
mell = mell.replace(mell[mell.find('## Rád vár'):mell.find('*Frissítés', mell.find('## Rád vár'))] if '## Rád vár' in mell else '', '## Rád vár\n(kihagyva)\n')
prompt = ('Magyarul válaszolj. Független átnéző vagy (nem te írtad a tervet). Egy kutatási projekt mindig betöltött szabályfájlját '
          '(CLAUDE.md, ~190 sor) ~80 sorra rövidítjük: a szabályok nagy része áthelyeződik a MUNKAMENET.md-be, CSAPDAK.md-be, BRIEF_SABLON.md-be; '
          'törlés csak teljes gépi kapu mellett. Mellékelve: a terv (új CLAUDE.md + áthelyezések + törlések), a rá adott kötelező javítások, '
          'és a jelenlegi fájlok.\n\nFeladat: keresd meg, mi romlik el a változás UTÁN a gyakorlatban. Különösen: (1) olyan menet (brief nélküli, '
          'gyors sávos, közvetlen kérés, subagent, integrátor), amely az új CLAUDE.md alapján nem tudja meg, hogy egy áthelyezett szabályt meg '
          'kell nyitnia; (2) elveszett szabály (sehová nem került); (3) törött hivatkozás a CLAUDE.md régi szakaszaira; (4) ellentmondás az új '
          'CLAUDE.md és a többi fájl között; (5) jogosultsági rés (ki dönthet, ki merge-elhet, mi a szerkesztőé). '
          'Ne ismételd meg a már beírt javításokat.\n\nKimenet: táblázat `súlyosság (blokkoló/fontos/apró) | lelet | bizonyíték (fájl és idézet) | javaslat`, '
          'majd legfeljebb 5 sor összegzés. Ha nem találsz hibát egy pontban, írd ki. Ne találj ki fájlt.')
szoveg = prompt + '\n\n# A TERV\n' + diff + '\n\n# A MÁR BEÍRT JAVÍTÁSOK\n' + javitasok + mell
be = len(szoveg) / 3.0
print(f'kb. {be/1000:.0f} ezer token; legfeljebb {be/1e6*AR[0] + 40000/1e6*AR[1]:.2f} USD (batch, {MODELL})')
if '--proba' in sys.argv: sys.exit(0)
req = [fb.keres('masodik_szem_2', szoveg, 40000)]
req[0]['body']['reasoning'] = {'max_tokens': 16000}
v = fb.http('POST', '/batches', {'endpoint': '/v1/chat/completions', 'model': MODELL, 'requests': req})
with open(fb.BATCHEK, 'a', encoding='utf-8') as f:
    f.write('\t'.join([v['id'], 'masodik_szem', fb.time.strftime('%Y-%m-%dT%H:%M:%S'), v.get('status', '')]) + '\n')
print('beküldve:', v['id'], v.get('status'))
