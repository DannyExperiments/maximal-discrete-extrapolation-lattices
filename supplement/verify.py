#!/usr/bin/env python3
"""Exact certificate, Python 3 standard library only. Run in this directory."""
import csv
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def lagrange_weights(m):
    # Interpolate at 0,1/m,...,1 from the integers y_i=m^m p(i/m).
    cols=[]
    for i in range(m+1):
        poly=[1]
        den=m**m
        for j in range(m+1):
            if j!=i:
                poly=mul(poly,[-j,m]); den*=i-j
        cols.append([F(c,den) for c in poly])
    D=lcm(*(c.denominator for col in cols for c in col))
    # Highest degree first, to reject on its integrality before other checks.
    return D, [tuple(int(c*D) for c in row[1:]) for row in list(zip(*cols))[::-1]]

def candidates(m):
    D,rows=lagrange_weights(m)
    # p(0)=0; complement produces all candidates with p(0)=1.
    steps=[gcd(i,m)**m for i in range(1,m)]
    ranges=[range(s,m**m,s) for s in steps]+[(0,m**m)]
    for y in product(*ranges):
        high=sum(x*z for x,z in zip(rows[0],y))
        if not high or high%D: continue
        rest=[]
        for row in rows[1:-1]:
            n=sum(x*z for x,z in zip(row,y))
            if n%D: break
            rest.append(n//D)
        else:
            p=(0,*reversed(rest),high//D)
            yield p
            yield complement(p)

def complement(p):
    return (1-p[0],*[-x for x in p[1:]])

def reflect(p):
    return tuple((-1)**i * sum(comb(j,i)*p[j] for j in range(i,len(p)))
                 for i in range(len(p)))

def trim(p):
    while p and p[-1]==0: p.pop()
    return p

def sturm(p):
    a=list(map(F,p))
    while a and a[0]==0: a=a[1:]
    while len(a)>1 and sum(a)==0:
        # Synthetic division by x-1.
        q=a[1:]
        for j in range(len(q)-2,-1,-1): q[j]+=q[j+1]
        a=q
    b=[i*a[i] for i in range(1,len(a))]
    seq=[a]
    while b:
        seq.append(b)
        r=a.copy()
        while r and len(r)>=len(b):
            shift=len(r)-len(b); z=r[-1]/b[-1]
            for i,g in enumerate(b): r[i+shift]-=z*g
            trim(r)
        a,b=b,[-c for c in r]
    def changes(vals):
        s=[x>0 for x in vals if x]
        return sum(a!=b for a,b in zip(s,s[1:]))
    return changes([h[0] for h in seq])-changes([sum(h) for h in seq])

def positive(p):
    d=len(p)-1
    return sum(c << (d-i) for i,c in enumerate(p))>0 and sturm(p)==0

def has_depth(p,n):
    d=len(p)-1
    # b_k=sum_i p_i binom(k,i)/binom(n,i).
    # Multiply by common positive denominator and test in integers.
    ds=[comb(n,i) for i in range(d+1)]
    D=lcm(*ds)
    w=[x*(D//z) for x,z in zip(p,ds)]
    for k in range(n+1):
        s=w[0]; c=1
        for i in range(1,d+1):
            c=c*(k-i+1)//i
            s+=c*w[i]
        if not 0<=s<=D: return False
    return True

def main():
    for d,n,wanted in [(3,46,1),(4,5284,256)]:
        cs=list(candidates(d)); assert len(set(cs))==len(cs)
        ps=sorted(p for p in cs if positive(p) and positive(complement(p)))
        endpoints=Counter((p[0],sum(p)) for p in ps)
        assert len(cs)=={3:212,4:13392}[d]
        assert tuple(endpoints[k] for k in [(0,0),(0,1),(1,0),(1,1)])==(
            (30,42,42,30) if d==3 else (1935,1422,1422,1935))
        # Degree elevation implies any depth <= gate needs no large scan.
        # For the finite maxima, test the remaining cases at N and N-1.
        gate=max(d,wanted)
        easy=[p for p in ps if has_depth(p,gate)]
        easy_set=set(easy)
        hard=[p for p in ps if p not in easy_set]
        assert all(has_depth(p,n) for p in hard)
        worst={p for p in hard if not has_depth(p,n-1)}
        rep=(1,-8,20,-13) if d==3 else (0,9,-47,81,-43)
        assert len(worst)==4 and worst=={rep,reflect(rep),complement(rep),complement(reflect(rep))}
        with Path(f'degree-{d}.csv').open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow([*(f'a{i}' for i in range(d+1)),'attains_maximum_depth'])
            for p in ps: w.writerow([*p,int(p in worst)])
        print(f'degree {d}: {len(cs)} candidates; {len(ps)} accepted; '
              f'endpoint counts {sorted(endpoints.items())}; '
              f'{len(easy)} pass at {gate}; maximum depth {n}; '
              f'extremizers {sorted(worst)}',flush=True)

if __name__=='__main__': main()
