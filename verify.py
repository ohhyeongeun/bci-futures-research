"""Reproduce arithmetic only. No forecast, causal fit, clinical claim, or network access."""
import csv
import math
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONE = D(1)
RATES = tuple(map(D, ('.20', '.075', '.18', '.145')))
HOUR_WEIGHTS = tuple(map(D, ('.70', '1', '.80', '.65')))
MULTIPLIERS = {
    'low': tuple(map(D, ('.80', '.65', '.15', '.10'))),
    'base': tuple(map(D, ('1', '1', '.20', '.15'))),
    'high': tuple(map(D, ('1.25', '1.60', '.30', '.25'))),
}


def scenario(row):
    t = D(row['years'])
    fte = tuple(D(row[f'{r}_fte']) for r in ('pi', 'grad', 'eng', 'ops'))
    labor = sum(a*b for a,b in zip(fte, RATES))
    shared = sum(D(row[f'{r}_m_per_year']) for r in ('equipment','data','qa'))
    external = D(row['participants'])*D(row['external_m_per_participant'])
    budgets = {
        k: (t*(l*labor+p*shared) + p*external)*(ONE+i)*(ONE+c)
        for k,(l,p,i,c) in MULTIPLIERS.items()
    }
    pi,g,e,_=fte
    return budgets, (math.ceil(pi/D('.4')),math.ceil(g/D('.75')),math.ceil(D('.6')*e/12)), sum(a*b for a,b in zip(fte,HOUR_WEIGHTS))*1760*t


def bounds_observed_zero(n, alpha=D('.05')):
    return ONE-alpha**(ONE/D(n))


def storage(neurons=D('8.6e10')):
    byte = D('16')
    pb = D('1e15')
    return [neurons*k*byte/pb for k in (1000,10000)]


def main():
    with (ROOT/'scenarios.csv').open(encoding='utf-8') as f:
        cases = list(csv.DictReader(f))
    expected = ['33.6168','174.7425','477.6870','2393.4720']
    expected_counts = [(10,14,1),(20,32,3),(30,54,5),(113,240,13)]
    expected_hours = [145728,720280,1717584,6821760]
    assert len(cases) == 4
    print('scenario,low/base/high_2026_USD_M,faculty/grad/firm_units,weighted_hours')
    for row,total,count,hours in zip(cases,expected,expected_counts,expected_hours):
        b,c,h=scenario(row)
        assert b['base']==D(total) and b['low']<b['base']<b['high']
        assert c==count and h==hours
        print(row['scenario'], '/'.join(f'{x:.2f}' for x in b.values()), c, int(h), sep=',')
    assert storage()==[D('1.376'),D('13.76')]
    assert D('1.4e15')*D('1e6')/D('1e21')==D('1.4')
    assert [D('8.6e10')*a*b*c for a,b,c in [(1000,1,10),(10000,10,100)]]==[D('8.6e14'),D('8.6e17')]
    assert D('.139')<bounds_observed_zero(20)<D('.140')
    assert bounds_observed_zero(298)>D('.01')>bounds_observed_zero(299)
    assert [2028+d for d in (1,3,6)]==[2029,2031,2034]
    print('graph PB', storage(), 'zero events / n=20 95% upper bound', f'{bounds_observed_zero(20)*100:.2f}%')
    print('All arithmetic consistency checks passed.')


if __name__ == '__main__':
    main()
