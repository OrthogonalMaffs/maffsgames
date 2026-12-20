#!/usr/bin/env python3
"""Writes HT_BANK (hypothesis tests for a normal mean) into games/normal-navigator/index.html.

    python scripts/gen-normal-hypothesis.py

The scenarios are the table below; every number in the page is computed here. verify-normal-navigator.py
recomputes each one independently."""
import json, math, os, re
from statistics import NormalDist

PAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'games', 'normal-navigator', 'index.html')
# context, quantity in words, unit, claimed mean, sigma, n, sample mean, level (%), tail ('gt', 'lt', 'ne')
S = [
 ("A machine fills bags of flour with mass normally distributed, mean 1000 g and standard deviation 12 g. After a service, a sample of 25 bags has mean 1005 g. The manager believes the mean has increased.", "mean mass of a bag", "g", 1000, 12, 25, 1005, 5, 'gt'),
 ("A bulb's lifetime is normally distributed with mean 1200 hours and standard deviation 150 hours. A sample of 36 bulbs from a cheaper supplier has mean 1150 hours. The buyer suspects the mean is now lower.", "mean lifetime of a bulb", "hours", 1200, 150, 36, 1150, 5, 'lt'),
 ("Bolts are made with length normally distributed, mean 50 mm and standard deviation 0.6 mm. A sample of 16 bolts has mean 50.33 mm. The inspector asks whether the mean length has changed.", "mean length of a bolt", "mm", 50, 0.6, 16, 50.33, 5, 'ne'),
 ("Scores on a national test are normally distributed with mean 62 and standard deviation 10. A school's 40 students have mean score 65. The head claims the school's mean is higher.", "mean score of students at the school", "marks", 62, 10, 40, 65, 5, 'gt'),
 ("Journey times are normally distributed with mean 34 minutes and standard deviation 6 minutes. After new traffic lights, 20 journeys have mean 31 minutes. The council believes times have fallen.", "mean journey time", "minutes", 34, 6, 20, 31, 1, 'lt'),
 ("A drink can holds a volume that is normally distributed, mean 330 ml and standard deviation 4 ml. A sample of 50 cans has mean 328.7 ml. A customer claims the mean is less than 330 ml.", "mean volume in a can", "ml", 330, 4, 50, 328.7, 1, 'lt'),
 ("Resting pulse rates of adults are normally distributed with mean 72 and standard deviation 9 beats per minute. A sample of 30 cyclists has mean 68. A doctor asks whether cyclists have a different mean.", "mean resting pulse of cyclists", "beats per minute", 72, 9, 30, 68, 5, 'ne'),
 ("Plants of one variety grow to heights that are normally distributed, mean 45 cm and standard deviation 5 cm. A sample of 18 plants given a new feed has mean 47.6 cm. The grower believes the feed raises the mean.", "mean height of a fed plant", "cm", 45, 5, 18, 47.6, 5, 'gt'),
 ("Battery life is normally distributed with mean 20 hours and standard deviation 2.5 hours. A sample of 24 batteries has mean 19.2 hours. A consumer group says the mean is less than advertised.", "mean battery life", "hours", 20, 2.5, 24, 19.2, 10, 'lt'),
 ("Steel rods have a breaking load that is normally distributed, mean 480 N and standard deviation 20 N. Using a new alloy, 12 rods have mean 492 N. The engineer believes the mean has increased.", "mean breaking load of a rod", "N", 480, 20, 12, 492, 1, 'gt'),
 ("Waiting times at a surgery are normally distributed with mean 14 minutes and standard deviation 4 minutes. In a sample of 45 visits under a new system, the mean is 15.1 minutes. The manager asks whether the mean has changed.", "mean waiting time", "minutes", 14, 4, 45, 15.1, 5, 'ne'),
 ("Eggs from a farm have mass normally distributed, mean 58 g and standard deviation 5 g. After a change of feed, 60 eggs have mean 59.4 g. The farmer believes the mean mass has gone up.", "mean mass of an egg", "g", 58, 5, 60, 59.4, 1, 'gt'),
 ("Reaction times are normally distributed with mean 250 ms and standard deviation 30 ms. After no sleep, 22 volunteers have mean 263 ms. A researcher believes the mean is now longer.", "mean reaction time", "ms", 250, 30, 22, 263, 5, 'gt'),
 ("Tyres last for a distance that is normally distributed, mean 40 thousand km and standard deviation 3 thousand km. A sample of 28 tyres of a new design has mean 39.1 thousand km. The maker asks whether the mean has changed.", "mean distance a tyre lasts", "thousand km", 40, 3, 28, 39.1, 5, 'ne'),
 ("The time to assemble a chair is normally distributed with mean 18 minutes and standard deviation 3 minutes. After training, 15 workers have mean 16.4 minutes. The trainer claims the mean has fallen.", "mean assembly time", "minutes", 18, 3, 15, 16.4, 5, 'lt'),
 ("A sensor reads a voltage that is normally distributed, mean 5.00 V and standard deviation 0.08 V. A sample of 32 readings has mean 4.96 V. A technician asks whether the mean has changed.", "mean voltage reading", "V", 5, 0.08, 32, 4.96, 1, 'ne'),
 ("Daily sales at a kiosk are normally distributed with mean 240 cups and standard deviation 35 cups. In 26 days after a price change the mean is 228 cups. The owner believes mean sales have dropped.", "mean daily sales", "cups", 240, 35, 26, 228, 5, 'lt'),
 ("Apples from an orchard have diameter normally distributed, mean 7.2 cm and standard deviation 0.5 cm. After pruning, 35 apples have mean 7.38 cm. The grower believes the mean diameter has increased.", "mean diameter of an apple", "cm", 7.2, 0.5, 35, 7.38, 5, 'gt'),
 ("Download speeds are normally distributed with mean 80 Mbit/s and standard deviation 8 Mbit/s. A sample of 20 tests has mean 76 Mbit/s. A customer claims the mean is below the advertised figure.", "mean download speed", "Mbit/s", 80, 8, 20, 76, 1, 'lt'),
 ("Masses of a cereal packet are normally distributed, mean 500 g and standard deviation 6 g. A sample of 40 packets has mean 501.7 g. An officer asks whether the mean mass is different from 500 g.", "mean mass of a packet", "g", 500, 6, 40, 501.7, 10, 'ne'),
 ("A drug's time to take effect is normally distributed with mean 45 minutes and standard deviation 8 minutes. For 25 patients on a new form, the mean is 41 minutes. A researcher believes the mean is shorter.", "mean time to take effect", "minutes", 45, 8, 25, 41, 1, 'lt'),
 ("Marks on an exam are normally distributed with mean 55 and standard deviation 12. A revision course's 33 students have mean 59. The organiser claims the course raises the mean.", "mean mark of students on the course", "marks", 55, 12, 33, 59, 5, 'gt'),
]
Z = NormalDist()


def tail(mu, sd, x, up):
    c = NormalDist(mu, sd).cdf(x)
    return 1 - c if up else c


rows = []
for ctx, what, unit, mu, sigma, n, xbar, level, t in S:
    se = sigma / math.sqrt(n)
    up = xbar > mu
    assert (t != 'gt' or up) and (t != 'lt' or not up), ctx
    p = tail(mu, se, xbar, up)
    cut = level / 100 / (2 if t == 'ne' else 1)
    assert abs(p - cut) > 0.0005 and p > 0.0004, (ctx, p, cut)
    wrong = [tail(mu, sigma, xbar, up), 1 - p, tail(mu, sigma / n, xbar, up)]
    shown = ['%.4f' % v for v in [p] + wrong]
    assert len(set(shown)) == 4, (ctx, shown)
    rows.append({'ctx': ctx + ' Test at the %d%% significance level.' % level, 'what': what, 'unit': unit, 'mu': mu,
                 'sigma': sigma, 'n': n, 'xbar': xbar, 'level': level, 'tail': t, 'se': '%.4g' % se, 'p': shown[0],
                 'noRoot': shown[1], 'otherTail': shown[2], 'overN': shown[3], 'reject': p < cut})
body = '// HT_BANK:begin (written by scripts/gen-normal-hypothesis.py)\nconst HT_BANK=[\n' + ''.join(
    json.dumps(r, ensure_ascii=False) + ',\n' for r in rows) + '];\n// HT_BANK:end'
s = open(PAGE, encoding='utf-8', newline='').read()
if '// HT_BANK:begin' in s:
    s = s[:s.index('// HT_BANK:begin')] + body + s[s.index('// HT_BANK:end') + len('// HT_BANK:end'):]
else:
    mark = '// ============================================================\n//  GAME ENGINE'
    assert s.count(mark) == 1
    s = s.replace(mark, body + '\n\n' + mark)
open(PAGE, 'w', encoding='utf-8', newline='').write(s)
print(len(rows), 'scenarios;', sum(r['reject'] for r in rows), 'reject;', {k: sum(r['tail'] == k for r in rows) for k in ('gt', 'lt', 'ne')})
