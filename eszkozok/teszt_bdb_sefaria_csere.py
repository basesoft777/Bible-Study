#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_bdb_sefaria_csere.py — a bdb_sefaria_csere.py szigorú illesztése és a magyar pár (F0.81 B)."""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_rokon_kieses as R  # noqa: E402
import bdb_sefaria_csere as S  # noqa: E402

AR = 'مَهَرَ'
ET = 'መሀረ'
T = 'Hebrew Pi`el; Arabic […] be practised, skilled (with Assyrian x); Ethiopic […] train teach; Syriac […]'
SOR = [('arab', AR, 'vb. hasten ( NH Pi.; Arabic %s be practised, skilled (with Assyrian mâru , send' % AR),
       ('etióp', ET, ', send ); Ethiopic %s train, teach; Syriac ܡܗܪ Pa. id.' % ET)]
uj, cs, st = S.csere('H0', T, SOR)
# az egyértelmű, ≥12 betű horgonyú helyek cserélődnek; a szövegvégi (horgony nélküli) jelölő marad
assert uj == 'Hebrew Pi`el; Arabic %s be practised, skilled (with Assyrian x); Ethiopic %s train teach; Syriac […]' % (AR, ET), uj
assert st['cserelve'] == 2 and st['nincs_illeszkedes'] == 1
# a Sefaria-listában a token után másik rokon írású szó áll (a jelölő több szót helyettesít): nem cserélődik
SOR2 = [('arab', AR, 'x; Arabic %s , مَهْرٌ , be practised, skilled (with Assyrian mâru' % AR)]
assert S.csere('H0', 'Arabic […] be practised, skilled (with Assyrian x)', SOR2)[0].count('[…]') == 1
# más nyelvű token nem megy a jelölő helyére
SOR3 = [('etióp', ET, 'x; Arabic %s be practised, skilled (with Assyrian mâru' % ET)]
assert S.csere('H0', 'Arabic […] be practised, skilled (with Assyrian x)', SOR3)[0].count('[…]') == 1
# két különböző token ugyanarra a helyre: nem cserélődik
SOR4 = SOR[:1] + [('arab', 'مَهْرٌ', 'y; Arabic مَهْرٌ be practised, skilled (with Assyrian mâru')]
assert S.csere('H0', 'Arabic […] be practised, skilled (with Assyrian x)', SOR4)[0].count('[…]') == 1
# a csere után az angol szabály fixpont (nem jelöl újra), a magyar pár ugyanazt a szót kapja
assert R.en_jelol(uj)[0] == uj
hu, hst = R.hu_jelol('arab […] gyakorlott (asszír); etióp […] tanít; szíriai […]', R.en_seq(uj), R.en_tok(uj))
assert hu == 'arab %s gyakorlott (asszír); etióp %s tanít; szíriai […]' % (AR, ET), hu
assert hst['sefaria_csere'] == 2
# a magyar, már cserélt sor újrafuttatva változatlan
assert R.hu_jelol(hu, R.en_seq(uj), R.en_tok(uj))[0] == hu
print('OK')
# az „újarab […]” és az „észak-arab […]” jelölője nem hamis (a sziglumba tapadt „Doughty^Arab […]” az)
assert R.hu_jelol('(újarab […]: fát) észak-arab […] Mas', [('arab', True), ('arab', True)], [None, None], torol=False)[0] == '(újarab […]: fát) észak-arab […] Mas'
