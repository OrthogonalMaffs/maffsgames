#!/usr/bin/env python3
"""Twenty-five more scenarios a level for Growth and Decay (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-growth-and-decay.py            # print them
    python scripts/gen-growth-and-decay.py --write    # add them to the game's bank

Each repeats one of the level's reviewed scenarios (its context, prompts and option wording) with new numbers; only
scenarios whose words hold for any numbers are repeated. Fixed seed. scripts/verify-growth-and-decay.py recomputes
every answer from the printed model and each prompt.
"""
import math
import os
import random
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'growth-and-decay', 'index.html')
SEED = 20261230


def n(x):
    """A number as a prompt or the page writes it: no trailing zeros."""
    s = format(Decimal(str(x)).normalize(), 'f')
    return s


def sf(x, figs=3):
    d = Decimal(repr(x))
    q = Decimal(1).scaleb(d.adjusted() - figs + 1)
    return float(d.quantize(q, rounding=ROUND_HALF_UP))


def stable(x, figs=3):
    return sf(x * (1 + 1e-4), figs) == sf(x * (1 - 1e-4), figs)


def clean(v):
    return int(v) if v == int(v) else v


def context_of(page, sid):
    block = page[page.index("{id:'%s'," % sid):]
    return re.search(r"context:'((?:[^'\\]|\\.)*)'", block).group(1).replace("\\'", "'")


# One row per reviewed scenario repeated:
#   form     'pow' y = a * b^t          'e' y = a * e^(rt)
#            'cool' y = 20 + a e^(-rt)
#   var      the model's (quantity, time) letters;  k: the model prints k for a (the prompt gives it) or N0
#   a, rate  the values drawn from: the start amount, and the percentage change (negative = decay)
#   at       the times asked;  target: the fraction (decay) or multiple (growth) of the start the last part finds
ROWS = {
    'CM1': dict(form='pow', var=('C', 't'), a=[200, 300, 400, 600, 750, 800, 900, 1200], rate=[4, 5, 6, 7, 9, 11, 12], at=range(3, 11),
                asks='Use the model to calculate the number of customers when t = {t}.', unit='customers', yl='C', xmax=30,
                first='Given that C = {a} when t = 0, confirm the value of the initial constant.',
                about='Interpret the value {b} in this model.',
                right='The number of customers increases by {p}% each year',
                wrong=['The number of customers increases by {b} each year', 'The number of customers decreases by {p}% each year',
                       'The number of customers multiplies by {m} each year']),
    'CM4': dict(form='pow', var=('V', 't'), a=[9000, 12000, 15000, 16500, 21000, 24000, 30000], rate=[-12, -14, -15, -16, -20, -22], at=range(2, 9),
                asks='Use the model to calculate the car\'s value when t = {t}.', unit='£', yl='V (£)', xmax=15,
                first='Confirm the initial value of the car when t = 0.', about='Interpret the value {b} in this model.',
                right='The car loses {p}% of its value each year',
                wrong=['The car loses {bp}% of its value each year', 'The car gains {p}% in value each year', 'The car loses £{b} per year']),
    'CM5': dict(form='e', var=('P', 't'), a=[1800, 2400, 4500, 5600, 7200, 8500], rate=[1.5, 2, 3, 3.5, 4], at=range(5, 21),
                asks='Use the model to calculate the population when t = {t}.', unit='', yl='P', xmax=50,
                first='Confirm the initial population when t = 0.', about='Interpret the value {r} in this model.',
                right='The population grows at approximately {p}% per year continuously',
                wrong=['The population grows by approximately {p1000} people per year continuously',
                       'The population grows at approximately {p10}% per year continuously',
                       'The population doubles approximately every {r} years continuously']),
    'CM6': dict(form='pow', var=('B', 'n'), k=True, a=[150, 250, 300, 400, 500, 650], rate=[8, 12, 18, 20, 25, 30], at=range(3, 11),
                asks='Use the model to calculate B when n = {t}.', unit='bacteria', yl='B', xmax=20, order=[3, 1, 2],
                first='Given that B = {a} when n = 0, find the value of k.', about='Interpret the value {b} in this model.',
                right='The number of bacteria increases by {p}% every hour',
                wrong=['The number of bacteria increases by {b} every hour', 'The number of bacteria decreases by {p}% every hour',
                       'The number of bacteria multiplies by {m} every hour']),
    'CM7': dict(form='cool', var=('T', 't'), a=[45, 50, 55, 65, 70, 75], rate=[-3, -4, -6, -7, -8], at=range(4, 21),
                asks='Use the model to calculate the temperature when t = {t}.', unit='°C', yl='T (°C)', xmax=80,
                first='Confirm the initial temperature when t = 0.', about='Interpret the term e^(−{r}t) in this model.',
                right='The temperature excess above room temperature decays at a continuous rate of {p}% per minute',
                wrong=['The temperature excess above room temperature falls by a steady {p}°C every minute',
                       'The drink warms up at a continuous rate of {p}% per minute',
                       'The temperature of the drink stays constant at {r}°C']),
    'CM10': dict(form='e', var=('R', 'n'), a=[40, 60, 75, 80, 120, 150], rate=[5, 6, 8, 12, 15], at=range(4, 15),
                 asks='Use the model to calculate the revenue when n = {t}.', unit='£', yl='R (£)', xmax=30,
                 first='Confirm the launch revenue when n = 0.', about='Interpret the value {r} in this model.',
                 right='Revenue grows at approximately {p}% per week continuously',
                 wrong=['Revenue grows by approximately £{r} per week continuously',
                        'Revenue grows at approximately {p10}% per week continuously',
                        'Revenue doubles approximately every {r} weeks continuously']),
    'CM11': dict(form='pow', var=('M', 't'), a=[200, 250, 320, 400, 600, 800], rate=[-15, -18, -20, -30, -35, -40], at=range(2, 8),
                 asks='Use the model to calculate the concentration when t = {t}.', unit='mg', yl='M (mg)', xmax=12,
                 first='Confirm the initial dose when t = 0.', about='Interpret the value {b} in this model.',
                 right='The concentration decreases by {p}% each hour',
                 wrong=['The concentration decreases by {bp}% each hour', 'The concentration increases by {p}% each hour',
                        'The concentration decreases by {b}mg each hour']),
    'CM12': dict(form='pow', var=('W', 'y'), k=True, a=[350, 450, 600, 950, 1500, 2000], rate=[6, 9, 14, 16, 22], at=range(3, 9),
                 asks='Use the model to calculate W when y = {t} and k = {a}.', unit='visits', yl='W', xmax=15, order=[3, 1, 2],
                 first='Given that W = {a} when y = 0, find the value of k.', about='Interpret the value {b} in this model.',
                 right='Website visits increase by {p}% each year',
                 wrong=['Website visits increase by {b} each year', 'Website visits decrease by {p}% each year',
                        'Website visits multiply by {m} each year']),
    'AL1': dict(form='e', var=('P', 't'), a=[1200, 2500, 3600, 7500, 8000, 12000], rate=[2, 4, 5, 6], at=range(6, 26), target=[2, 3],
                asks='Use the model to calculate P when t = {t}.', unit='', yl='P', xmax=50,
                first='Find P₀ when t = 0.', about='Interpret the value {r} in this model.',
                right='Population grows continuously at approximately {p}% per year',
                wrong=['Population grows continuously by approximately {p1000} per year',
                       'Population grows continuously at approximately {p10}% per year',
                       'Population doubles continuously, approximately every {r} years']),
    'AL2': dict(form='pow', var=('N', 't'), a=[450, 600, 950, 1200, 1500, 2400], rate=[-6, -8, -9, -15, -18], at=range(5, 19), target=[0.5, 0.25],
                asks='Use the model to calculate N when t = {t}.', unit='', yl='N', xmax=30,
                first='Find N₀ when t = 0.', about='Interpret the value {b} in this model.',
                right='Subscribers decrease by {p}% each month',
                wrong=['Subscribers decrease by {bp}% each month', 'Subscribers increase by {p}% each month',
                       'Subscribers decrease by {b} each month']),
    'AL4': dict(form='e', var=('Q', 't'), a=[120, 180, 300, 400, 500], rate=[2.5, 3.5, 6, 7.5], at=range(8, 26), target=[3, 4, 5],
                asks='Use the model to calculate Q when t = {t}.', unit='g', yl='Q (g)', xmax=40,
                first='Find Q₀ when t = 0.', about='Interpret the value {r} in this model.',
                right='Quantity grows continuously at {p}% per minute',
                wrong=['Quantity grows continuously by {p1000}g every minute', 'Quantity grows continuously at {p10}% per minute',
                       'Quantity doubles continuously every {r} minutes']),
    'AL5': dict(form='pow', var=('V', 'n'), a=[2500, 4000, 6000, 8000, 15000], rate=[2.5, 3, 3.5, 5, 5.5, 6], at=range(4, 16), target=[1.5, 2],
                asks='Use the model to calculate V when n = {t}.', unit='£', yl='V (£)', xmax=30,
                first='Find initial investment when n = 0.', about='Interpret the value {b} in this model.',
                right='Investment grows by {p}% per year',
                wrong=['Investment grows by £{b} per year', 'Investment decreases by {p}% per year', 'Investment grows by {p10}% per year']),
    'AL7': dict(form='e', var=('I', 't'), a=[150, 220, 450, 600, 900], rate=[4, 5, 6, 7, 9], at=range(3, 13), target=[2, 3],
                asks='Use the model to calculate I when t = {t}.', unit='£', yl='I (£)', xmax=30,
                first='Find I₀ when t = 0.', about='Interpret the value {r} in this model.',
                right='Income grows continuously at {p}% per year',
                wrong=['Income grows continuously by £{r} per year', 'Income grows continuously at {p10}% per year',
                       'Income doubles continuously every {r} years']),
    'AL8': dict(form='pow', var=('A', 't'), a=[2400, 3000, 4200, 6500, 9000], rate=[-3, -5, -6, -11, -12], at=range(4, 19), target=[0.5, 0.4],
                asks='Use the model to calculate A when t = {t}.', unit='hectares', yl='A (ha)', xmax=30,
                first='Find A₀ when t = 0.', about='Interpret the value {b} in this model.',
                right='Forest area decreases by {p}% per year',
                wrong=['Forest area decreases by {bp}% per year', 'Forest area increases by {p}% per year',
                       'Forest area decreases by {b} hectares per year']),
    'AL9': dict(form='e', var=('T', 'n'), k=True, a=[800, 1500, 2000, 2500, 3200], rate=[3.5, 4, 6.5, 7, 8], at=range(5, 21), target=[3, 4],
                asks='Use the model to calculate T when n = {t}.', unit='followers', yl='T', xmax=40, order=[3, 1, 2, 4],
                first='Given that T = {a} when n = 0, find the value of k.', about='Interpret the value {r} in this model.',
                right='Followers grow continuously at {p}% per week',
                wrong=['Followers grow continuously by {p10} per week', 'Followers grow continuously at {p10}% per week',
                       'Followers double continuously every {r} weeks']),
    'AL13': dict(form='e', var=('W', 't'), a=[1.2, 1.5, 3, 4], rate=[20, 25, 30, 40], at=range(2, 7), target=[3, 5],
                 asks='Use the model to calculate W when t = {t}.', unit='mm', yl='W (mm)', xmax=10,
                 first='Find W₀ when t = 0.', about='Interpret the value {r} in this model.',
                 right='Width grows continuously at {p}% per day',
                 wrong=['Width grows continuously by {r}mm per day', 'Width grows continuously at {pd}% per day',
                        'Width doubles continuously every {r} days']),
    'AL15': dict(form='e', var=('N', 'h'), k=True, a=[200, 300, 800, 1000, 1500], rate=[8, 12, 18, 20, 25], at=range(3, 11), target=[3, 5],
                 asks='Use the model to calculate N when h = {t}.', unit='', yl='N', xmax=20, order=[3, 1, 2, 4],
                 first='Given N = {a} when h = 0, find k.', about='Interpret the value {r} in this model.',
                 right='Bacteria grow continuously at {p}% per hour',
                 wrong=['Bacteria grow continuously by {p} per hour', 'Bacteria grow continuously at {p10}% per hour',
                        'Bacteria double continuously every {r} hours']),
    'L4_2': dict(form='cool', var=('T', 't'), a=[90, 120, 140, 180, 200], rate=[-4, -5, -6, -10, -12], at=range(5, 21), target=[50, 40],
                 asks='Use the model to calculate T when t = {t}.', unit='°C', yl='T (°C)', xmax=60, order=[3, 1, 2, 4],
                 first='Given T = {a20} when t = 0, find k (where model is T = 20 + ke^(−{r}t)).',
                 about='Interpret the value −{r} in this model.',
                 right='The temperature difference from ambient decreases at {p}% per minute continuously',
                 wrong=['The temperature difference from ambient decreases by {r}°C per minute continuously',
                        'The temperature difference from ambient increases at {p}% per minute continuously',
                        'The ambient temperature is {r}°C, the level the temperature settles to']),
    'L4_3': dict(form='pow', var=('R', 'n'), a=[470, 680, 1500, 2200, 3300], rate=[-8, -10, -12, -18, -20], at=range(3, 11), target=[0.5, 0.25],
                 asks='Use the model to calculate R when n = {t}.', unit='Ω', yl='R (Ω)', xmax=15,
                 first='Find R₀ when n = 0.', about='Interpret the value {b} in this model.',
                 right='Resistance decreases by {p}% for every thousand load cycles',
                 wrong=['Resistance decreases by {bp}% for every thousand load cycles',
                        'Resistance increases by {p}% for every thousand load cycles',
                        'Resistance is always {b}Ω, however many load cycles there are']),
    'L4_4': dict(form='e', var=('P', 't'), a=[20, 30, 75, 120, 150], rate=[3, 4, 5, 8, 9], at=range(6, 21), target=[3, 4],
                 asks='Use the model to calculate P when t = {t}.', unit='W', yl='P (W)', xmax=30,
                 first='Find P₀ when t = 0.', about='Interpret the value {r} in this model.',
                 right='Power output grows continuously at {p}% per operating hour',
                 wrong=['Power output grows continuously by {p}W per operating hour',
                        'Power output grows continuously at {p10}% per operating hour',
                        'Power output doubles continuously every {r} operating hours']),
    'L4_6': dict(form='pow', var=('S', 'n'), a=[0.2, 0.4, 0.8, 1.2], rate=[15, 20, 30, 40], at=range(3, 9), target=[4, 8, 10], least=True,
                 asks='Use the model to calculate S when n = {t}.', unit='mW', yl='S (mW)', xmax=14,
                 first='Find S₀ when n = 0.', about='Interpret the value {b} in this model.',
                 right='Signal strength increases by {p}% for each amplifier added',
                 wrong=['Signal strength increases by {b} mW for each amplifier added',
                        'Signal strength decreases by {p}% for each amplifier added',
                        'There are {b} amplifiers, whatever the signal strength']),
    'L4_8': dict(form='e', var=('F', 'd'), k=True, a=[30, 40, 60, 80], rate=[8, 9, 10, 15], at=range(3, 11), target=[3, 5],
                 asks='Use the model to calculate F when d = {t}.', unit='MPa', yl='F (MPa)', xmax=20, order=[3, 1, 2, 4],
                 first='Given F = {a} when d = 0, find k.', about='Interpret the value {r} in this model.',
                 right='Fatigue stress grows continuously at {p}% per mm of crack depth',
                 wrong=['Fatigue stress grows continuously by {r} MPa per mm of crack depth',
                        'Fatigue stress decreases continuously at {p}% per mm of crack depth',
                        'Fatigue stress doubles every {r} mm of crack depth']),
    'L4_9': dict(form='pow', var=('E', 'c'), a=[120, 180, 320, 400, 500], rate=[-8, -12, -15, -18, -25], at=range(2, 8), target=[0.5, 0.25],
                 asks='Use the model to calculate E when c = {t}.', unit='Wh', yl='E (Wh)', xmax=12,
                 first='Find E when c = 0.', about='Interpret the value {b} in this model.',
                 right='Capacity decreases by {p}% per hundred charge cycles',
                 wrong=['Capacity decreases by {bp}% per hundred charge cycles', 'Capacity increases by {p}% per hundred charge cycles',
                        'Capacity is always {b} Wh, however many charge cycles']),
    'L4_12': dict(form='pow', var=('C', 'n'), a=[0.8, 2, 3, 4], rate=[60, 80, 110, 150], at=range(2, 6), target=[20, 40, 60],
                  asks='Use the model to calculate C when n = {t}.', unit='ms', yl='C (ms)', xmax=9,
                  first='Find C₀ when n = 0.', about='Interpret the value {b} in this model.',
                  right='Computation time multiplies by {b} for each thousand additional nodes',
                  wrong=['Computation time increases by {b}ms for each thousand additional nodes',
                         'Computation time divides by {b} for each thousand additional nodes',
                         'There are always {b} nodes, whatever the computation time']),
    'L4_13': dict(form='e', var=('P', 'd'), a=[800, 1200, 2000, 2500, 4000], rate=[-0.8, -1, -1.2, -2], at=range(40, 141, 10), target=[0.5, 0.25],
                  asks='Use the model to calculate P when d = {t}.', unit='mW', yl='P (mW)', xmax=200,
                  first='Find P₀ when d = 0.', about='Interpret the value −{r} in this model.',
                  right='Signal power decreases continuously at {p}% per metre of cable',
                  wrong=['Signal power decreases continuously by {r} mW per metre of cable',
                         'Signal power increases continuously at {p}% per metre of cable',
                         'Signal power halves every {r} metres of cable']),
    'L4_15': dict(form='pow', var=('Q', 'f'), a=[80, 120, 150, 250, 400], rate=[-6, -8, -12, -15], at=range(2, 11), target=[0.5, 0.4],
                  asks='Use the model to calculate Q when f = {t}.', unit='', yl='Q', xmax=20,
                  first='Find Q when f = 0.', about='Interpret the value {b} in this model.',
                  right='Quality factor decreases by {p}% for each million fatigue cycles',
                  wrong=['Quality factor decreases by {bp}% for each million fatigue cycles',
                         'Quality factor increases by {p}% for each million fatigue cycles',
                         'Quality factor is always {b}, however many fatigue cycles']),
}
PLAN = {
    'core': ('CM', [('CM1', 4), ('CM4', 3), ('CM5', 3), ('CM6', 3), ('CM7', 3), ('CM10', 3), ('CM11', 3), ('CM12', 3)]),
    'alevel': ('AL', [('AL1', 3), ('AL2', 3), ('AL4', 3), ('AL5', 3), ('AL7', 3), ('AL8', 3), ('AL9', 3), ('AL15', 3), ('AL13', 1)]),
    'level4': ('L4_', [('L4_2', 3), ('L4_3', 3), ('L4_4', 3), ('L4_8', 3), ('L4_9', 3), ('L4_13', 3), ('L4_15', 3), ('L4_6', 2), ('L4_12', 2)]),
}


def scenario(rng, level, sid, page):
    """One new scenario from row `sid`, or None if the drawn numbers do not give a clean one."""
    row = ROWS[sid]
    a, rate, t = rng.choice(row['a']), rng.choice(row['rate']), rng.choice(list(row['at']))
    q, v = row['var']
    size = abs(rate)
    b = float(Decimal(100 + Decimal(str(rate))) / 100)
    r = float(Decimal(str(size)) / 100)
    growth = rate > 0
    head = 'k' if row.get('k') else n(a)
    if row['form'] == 'pow':
        model = '%s = %s \\times %s^%s' % (q, head, n(b), v)
        fn = '%s*Math.pow(%s,x)' % (n(a), n(b))
        f = lambda x: a * b ** x
    else:
        sign = '' if growth else '-'
        power = 'e^{%s%s%s}' % (sign, n(r), v)
        body = '%s \\times %s' % (n(a), power) if sid in ('CM5', 'CM10') else head + power
        model = '%s = %s%s' % (q, '20 + ' if row['form'] == 'cool' else '', body)
        base = 20 if row['form'] == 'cool' else 0
        fn = '%s%s*Math.exp(%s%s*x)' % ('20+' if base else '', n(a), sign, n(r))
        f = lambda x, base=base: base + a * math.exp((r if growth else -r) * x)
    words = dict(a=n(a), a20=n(a + 20), t=t, b=n(b), r=n(r), p=n(size), p10=n(size * 10), pd=n(size / 10),
                 p1000=n(size * 1000), bp=n(100 - size), m=n(float(Decimal(str(size)) / 100)))
    value = f(t)
    if not stable(value) or abs(value) < 0.01:
        return None
    ask = row['asks'].format(**words)
    sq1 = dict(prompt=ask + ' Give your answer to 3 significant figures.', answer=clean(sf(value)), sf=3, unit=row['unit'])
    sq2 = dict(prompt=row['about'].format(**words), correct=row['right'].format(**words), wrong=[w.format(**words) for w in row['wrong']])
    start = a + 20 if (row['form'] == 'cool' and level == 'core') else a
    sq3 = dict(prompt=row['first'].format(**words), answer=clean(start), unit=row['unit'] if sid not in ('AL9', 'CM1', 'CM6', 'CM12', 'L4_2') else '')
    sq4 = None
    xmax = row['xmax']
    if level != 'core':
        goal = rng.choice(row['target'])
        if row['form'] == 'cool':
            y = goal
            tt = math.log(a / (y - 20)) / r
            hint = '%s = %se^{-%st} \\Rightarrow t = \\frac{-\\ln(%s/%s)}{%s}' % (n(y - 20), n(a), n(r), n(y - 20), n(a), n(r))
        else:
            y = clean(float(Decimal(str(a)) * Decimal(str(goal))))
            if row['form'] == 'pow':
                tt = math.log(goal) / math.log(b)
                hint = '%s = %s^%s \\Rightarrow %s = \\frac{\\ln(%s)}{\\ln(%s)}' % (n(goal), n(b), v, v, n(goal), n(b))
            else:
                tt = abs(math.log(goal)) / r
                top = '\\ln(%s)' % n(goal) if goal > 1 else '-\\ln(%s)' % n(goal)
                hint = '%s = e^{%s%s%s} \\Rightarrow %s = \\frac{%s}{%s}' % (n(goal), '' if growth else '-', n(r), v, v, top, n(r))
        shown = n(y)
        if row.get('least'):
            if abs(tt - round(tt)) < 0.02:
                return None
            ans = math.ceil(tt)
            hint += ' = %.2f \\text{, so the least whole number is } %d' % (tt, ans)
            prompt = 'Find the least whole number %s for which %s is at least %s.' % (v, q, shown)
        else:
            if not stable(tt):
                return None
            ans = clean(sf(tt))
            prompt = 'Find %s when %s = %s. Give your answer to 3 significant figures.' % (v, q, shown)
        if tt > xmax * 0.97:
            xmax = int(math.ceil(tt * 1.15 / 5.0) * 5)
        sq4 = dict(prompt=prompt, answer=ans, hint=hint)
    out = dict(modelLatex=model, context=context_of(page, sid), growth=growth, fn=fn, xmax=xmax, row=row,
               sq_order=row.get('order', [1, 2, 3] if level == 'core' else [1, 2, 3, 4]), sq1=sq1, sq2=sq2, sq3=sq3, sq4=sq4)
    return out, (sid, a), (sid, rate)


def items(page):
    rng = random.Random(SEED)
    out = {}
    for level, (prefix, shapes) in PLAN.items():
        made, amounts, rates = [], set(), set()
        for turn in range(max(k for _, k in shapes)):
            for sid, count in shapes:
                if turn >= count:
                    continue
                for _ in range(4000):
                    got = scenario(rng, level, sid, page)
                    # a repeat of a scenario changes both its start amount and its rate
                    if got and got[1] not in amounts and got[2] not in rates:
                        amounts.add(got[1])
                        rates.add(got[2])
                        made.append(dict(got[0], id='%s%d' % (prefix, 16 + len(made))))
                        break
                else:
                    raise SystemExit('no scenario for %s' % sid)
        out[level] = made
    return out


def js(x):
    if x is None:
        return 'null'
    if isinstance(x, bool):
        return 'true' if x else 'false'
    if isinstance(x, str):
        return "'" + x.replace('\\', '\\\\').replace("'", "\\'") + "'"
    if isinstance(x, list):
        return '[' + ','.join(js(i) for i in x) + ']'
    if isinstance(x, dict):
        return '{' + ','.join('%s:%s' % (k, js(v)) for k, v in x.items()) + '}'
    return repr(x)


def block(s):
    row = s['row']
    return ("  {id:%s,modelLatex:%s,context:%s,\n   growth:%s,graphFn:(x)=>%s,graphXMax:%d,graphYLabel:%s,graphXLabel:%s,\n"
            "   sq_order:%s,\n   sq1:%s,\n   sq2:%s,\n   sq3:%s,\n   sq4:%s}") % (
        js(s['id']), js(s['modelLatex']), js(s['context']), js(s['growth']), s['fn'], s['xmax'], js(row['yl']),
        js(row['var'][1]), js(s['sq_order']), js(s['sq1']), js(s['sq2']), js(s['sq3']), js(s['sq4']))


def main():
    with open(GAME, encoding='utf-8', newline='') as f:
        page = f.read()
    if '--write' in sys.argv and "{id:'CM16'," in page:
        raise SystemExit('already written')
    made = items(page)
    if '--write' in sys.argv:
        start = page.index('const Q = {')
        for level, end in (('core', '\n],\nalevel:'), ('alevel', '\n],\nlevel4:'), ('level4', '\n]\n};')):
            at = page.index(end, start)
            page = page[:at] + ',\n' + ',\n'.join(map(block, made[level])) + page[at:]
        page = page.replace('//  QUESTION BANK — 45 scenarios', '//  QUESTION BANK — 120 scenarios')
        with open(GAME, 'w', encoding='utf-8', newline='') as f:
            f.write(page)
        print('wrote', {k: len(v) for k, v in made.items()})
    else:
        for level, scs in made.items():
            print('#', level)
            print(',\n'.join(map(block, scs)))


if __name__ == '__main__':
    main()
