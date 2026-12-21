#!/usr/bin/env python3
"""Writes AVERAGE_QUESTIONS (averages that mislead) into games/probability-paradox/index.html.

    python scripts/gen-paradox-averages.py

The stories and data are the tables below; every average is computed here. verify-probability-paradox.py
recomputes each one from the data."""
import json, os
from fractions import Fraction
from statistics import median

PAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'games', 'probability-paradox', 'index.html')


def fmt(v, unit):
    v = Fraction(v)
    n = format(float(v), ',.2f')
    if v.denominator == 1 or unit[0] != '£':
        n = n.rstrip('0').rstrip('.')   # money keeps two decimals unless it is a whole number of pounds
    assert Fraction(n.replace(',', '')) == v, v
    pre, post = unit
    return pre + n + post


def listed(data, unit):
    return ', '.join(fmt(x, unit) for x in data)


# one value far from the rest: the mean misleads, the median is fairer. (story with {data}, unit, data)
OUT = [
 ("A small firm has ten staff. Their yearly salaries are {data}. The job advert says the average salary is the mean.", ('£', ''), [21000, 19000, 20000, 22000, 180000, 21000, 20000, 23000, 19000, 20000]),
 ("Seven houses sold on one street for {data}. An agent quotes the mean as the typical price.", ('£', ''), [152000, 148000, 160000, 990000, 155000, 150000, 158000]),
 ("Nine people in a queue waited {data}. The shop reports the mean time in the queue.", ('', ' min'), [3, 4, 2, 5, 3, 48, 4, 2, 1]),
 ("A class of nine got these amounts of pocket money a week: {data}. One pupil says the mean shows what most get.", ('£', ''), [5, 6, 4, 8, 5, 100, 7, 4, 5]),
 ("A café counted its daily takings for a week: {data}. The owner calls the mean a normal day.", ('£', ''), [410, 395, 430, 405, 1900, 420, 390]),
 ("Followers of five friends online: {data}. An advert says the group averages the mean number of followers.", ('', ''), [180, 210, 195, 205, 25210]),
 ("Downloads of an app on seven days: {data}. The maker reports the mean as a usual day.", ('', ''), [52, 48, 50, 55, 47, 610, 49]),
 ("Test marks out of 100 for nine pupils were {data}. The teacher reports the mean as the typical mark.", ('', ''), [72, 68, 75, 70, 3, 74, 69, 71, 75]),
 ("A runner's lap times were {data}; on one lap a shoe came off. The coach uses the mean.", ('', ' s'), [62, 64, 61, 63, 188, 62, 63]),
 ("Seven days of temperatures at noon were {data}; one day the sensor sat in a fridge. A report gives the mean.", ('', ' °C'), [18, 19, 17, 20, -22, 18, 19]),
 ("The ages of people at a children's party table are {data}. A leaflet says the average age at the table is the mean.", ('', ''), [6, 7, 6, 8, 7, 6, 79]),
]

# a total is wanted: the mean is the average to use, although one value is large. (story, unit, data, days ahead)
TOTAL = [
 ("An ice cream van took {data} on five days, one of them a hot one. To estimate 100 days' takings, the seller multiplies the median by 100.", ('£', ''), [80, 90, 85, 95, 400], 100),
 ("A breakdown firm paid these amounts on eight claims: {data}. To budget for 200 claims it uses the median claim.", ('£', ''), [120, 90, 150, 110, 100, 130, 140, 3160], 200),
 ("A shop sold {data} umbrellas on six days, one of them very wet. To order stock for 60 days it uses the median day.", ('', ''), [4, 6, 5, 3, 7, 41], 60),
 ("Water used by a school on five days was {data}; the pool was filled on one. The bill for 40 days is estimated from the median day.", ('', ' litres'), [900, 950, 1000, 1050, 6100], 40),
]

# two groups of different sizes: the average of the two averages is wrong. (story, unit, n1, mean1, n2, mean2)
GROUPS = [
 ("Class A has {n1} pupils with a mean mark of {m1}. Class B has {n2} pupils with a mean mark of {m2}. The head averages the two means.", ('', ''), 30, 70, 10, 50),
 ("A shop's {n1} part-time staff earn a mean of {m1} an hour; its {n2} managers earn a mean of {m2}. A report averages the two figures.", ('£', ''), 18, 12, 2, 22),
 ("On {n1} weekdays a museum had a mean of {m1} visitors. On {n2} weekend days it had a mean of {m2}. A poster averages the two means.", ('', ''), 5, 120, 2, 400),
 ("Bus route 1 ran {n1} times with a mean delay of {m1}. Route 2 ran {n2} times with a mean delay of {m2}. The company averages the two delays.", ('', ' min'), 45, 2, 5, 12),
 ("A farm picked {n1} small apples with a mean mass of {m1} and {n2} large apples with a mean mass of {m2}. The label averages the two means.", ('', ' g'), 60, 90, 20, 150),
 ("In a year group, {n1} girls have a mean height of {m1} and {n2} boys have a mean height of {m2}. A pupil averages the two means.", ('', ' cm'), 40, 160, 10, 170),
 ("A team scored a mean of {m1} points over {n1} home games and {m2} points over {n2} away games. A fan averages the two means.", ('', ''), 12, 30, 4, 18),
]


def pack(story, opts, whys, steps, kind, data):
    assert len(set(opts)) == 4, opts
    return {'scenario': story, 'q': 'Which answer is right about this average?', 'opts': opts, 'correct': opts[0],
            'slips': dict(zip(opts[1:], whys)), 'steps': steps, 'kind': kind, 'data': data}


rows = []
for story, unit, data in OUT:
    n, total = len(data), sum(data)
    mean, med = Fraction(total, n), Fraction(median(data))
    mean = Fraction(round(mean * 100), 100)
    exact = Fraction(total, n) == mean
    srt = sorted(data)
    far = max(data, key=lambda x: abs(x - med))
    way = 'up' if far > med else 'down'
    unsorted_mid = Fraction(data[n // 2])
    wrong_mid = unsorted_mid if unsorted_mid not in (med, far) else Fraction(min(x for x in srt if x > med and x != far))
    m, md = ('' if exact else 'about ') + fmt(mean, unit), fmt(med, unit)
    opts = ['An extreme value pulls the mean %s. The median, %s, is fairer.' % (way, md),
            'An extreme value pulls the median. The mean, %s, is fairer.' % m,
            'An extreme value pulls the mean %s. The median, %s, is fairer.' % (way, fmt(wrong_mid, unit)),
            'Nothing is wrong: the mean, %s, uses every value, so it is typical.' % m]
    whys = ['The median is the middle value: one extreme value hardly moves it. It is the mean that moves.',
            'Put the values in order before taking the middle one.',
            'Using every value is why one extreme value drags the mean away from the rest.']
    steps = ['In order: ' + listed(srt, unit) + '.', 'Median (middle) = ' + md + '.',
             'Mean = total ÷ %d = %s.' % (n, m), 'The value %s pulls the mean %s; the median stays with the others.' % (fmt(far, unit), way)]
    rows.append(pack(story.format(data=listed(data, unit)), opts, whys, steps, 'outlier', data))
for story, unit, data, k in TOTAL:
    n, total = len(data), sum(data)
    mean, med = Fraction(total, n), Fraction(median(data))
    opts = ['A total needs the mean: %d × %s = %s.' % (k, fmt(mean, unit), fmt(mean * k, unit)),
            'The median is right, because there is a large value: %d × %s = %s.' % (k, fmt(med, unit), fmt(med * k, unit)),
            'Use the largest value to be safe: %d × %s = %s.' % (k, fmt(max(data), unit), fmt(max(data) * k, unit)),
            'Leave the large value out: %d × %s = %s.' % (k, fmt(Fraction(total - max(data), n - 1), unit), fmt(Fraction(total - max(data), n - 1) * k, unit))]
    whys = ['The median ignores how big the large values are, so it misses most of that part of the total.',
            'The largest value happens rarely: using it every time overstates the total.',
            'The large value really happened and counts towards the total.']
    steps = ['Mean = %s ÷ %d = %s.' % (fmt(total, unit), n, fmt(mean, unit)), 'Total for %d = %d × mean = %s.' % (k, k, fmt(mean * k, unit)),
             'The median, %s, is a typical single value, not a share of the total.' % fmt(med, unit)]
    rows.append(pack(story.format(data=listed(data, unit)), opts, whys, steps, 'total', data + [k]))
for story, unit, n1, m1, n2, m2 in GROUPS:
    fair = Fraction(n1 * m1 + n2 * m2, n1 + n2)
    simple, swapped = Fraction(m1 + m2, 2), Fraction(n2 * m1 + n1 * m2, n1 + n2)
    big = m1 if n1 > n2 else m2
    opts = ['The groups differ in size. The overall mean is %s.' % fmt(fair, unit),
            'Nothing is wrong: the overall mean is %s.' % fmt(simple, unit),
            'The groups differ in size. The overall mean is %s.' % fmt(swapped, unit),
            'The groups differ in size, so the overall mean is the bigger group\'s, %s.' % fmt(big, unit)]
    whys = ['An average of averages counts both groups equally, although one is bigger.',
            'That gives each mean the other group\'s size. Multiply each mean by its own group size.',
            'The smaller group still counts: it pulls the mean towards its own value.']
    steps = ['Totals: %d × %s = %s and %d × %s = %s.' % (n1, fmt(m1, unit), fmt(n1 * m1, unit), n2, fmt(m2, unit), fmt(n2 * m2, unit)),
             'Overall mean = (%s + %s) ÷ (%d + %d) = %s.' % (fmt(n1 * m1, unit), fmt(n2 * m2, unit), n1, n2, fmt(fair, unit))]
    rows.append(pack(story.format(n1=n1, n2=n2, m1=fmt(m1, unit), m2=fmt(m2, unit)), opts, whys, steps, 'groups', [n1, m1, n2, m2]))

body = '// AVERAGES:begin (written by scripts/gen-paradox-averages.py)\nconst AVERAGE_QUESTIONS = [\n' + ''.join(
    json.dumps(r, ensure_ascii=False) + ',\n' for r in rows) + '];\n// AVERAGES:end'
s = open(PAGE, encoding='utf-8', newline='').read()
if '// AVERAGES:begin' in s:
    s = s[:s.index('// AVERAGES:begin')] + body + s[s.index('// AVERAGES:end') + len('// AVERAGES:end'):]
else:
    i = s.index('function runSim(')
    s = s[:i] + body + '\n\n' + s[i:]
open(PAGE, 'w', encoding='utf-8', newline='').write(s)
print(len(rows), 'questions')
