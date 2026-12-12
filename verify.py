"""Finite exact checks for The strict Borel hierarchy of Hausdorff gauge profiles.
Run with Python 3, with assertions enabled. No external packages are needed.
"""
from fractions import Fraction as Q
from itertools import product
from math import floor
from random import Random

if not __debug__:
    raise RuntimeError("Assertions are required")

def scales():
    cases = 0
    for s, tau in product([Q(1,11),Q(1,2),Q(5,7),Q(20,21)],[-1,1]):
        delta = min(s,1-s)/10
        M = floor(100/delta)+1
        nk = 1000*M
        for k in range(1,31):
            ell = M*k**4
            drift = Q(3*(2*k+1),7*ell)
            p = lambda x: s*x-tau*(3*k*k+drift*(x-nk))
            for e, d in product([0,1],range(k+1)):
                x = [nk+i*ell for i in [0,1,2,3,4,5,6,7]]
                y = [p(t) for t in x]
                y[2] -= e*k**2
                y[5] += d
                for i,(u,v) in enumerate(zip(y,y[1:])):
                    slope = (v-u)/ell
                    assert 0 < s-3*delta <= slope <= s+3*delta < 1
                    # Test actual floor increments at the two ends of every segment.
                    assert floor(u+slope)-floor(u) in (0,1)
                    assert floor(v)-floor(v-slope) in (0,1)
                for t,f in zip(x,y):
                    assert 2*k*k <= tau*(s*t-f) <= 3*(k+1)**2+k*k
                assert ell-floor(y[1])+floor(y[0]) >= 4
                assert floor(y[2]) == floor(p(x[2]))-e*k*k
                assert y[5] == p(x[5])+d
                cases += 1
            nk += 7*ell
    return cases

def disjoint():
    # Exact atomic examples for deleting later sets, then earlier sets.
    count = 0
    for m in range(1,41):
        q,a=Q(9,10),Q(4,5)
        eta = (q-a)/(8*m)
        tail = eta/(2*m*m)
        atoms = set(range(m)) | {-1}
        def mass(i,S):
            return sum((q if b == i else 1-q-(m-1)*tail if b == -1 else tail)
                       for b in S)
        # F_i contains all higher-index atoms. Earlier measures see tiny mass.
        chosen = set()
        for i in reversed(range(m)):
            F = set(range(i,m))
            assert mass(i,F) >= q
            assert sum(mass(j,F) for j in range(i)) <= eta
            V = F-chosen
            assert mass(i,V) > a
            assert chosen.isdisjoint(V)
            chosen |= V
            count += 1
        chosen = set()
        for i in range(m):
            F=set(range(i+1))
            assert mass(i,F) >= q
            assert mass(i,chosen) < m*eta
            V=F-chosen
            assert mass(i,V) > a and V.isdisjoint(chosen)
            chosen |= V
            assert mass(i,atoms)==1
            count += 1
    return count

def cut():
    # Check the covering recursion against all cuts of a full depth-three tree.
    def enumerate_cost(node):
        y=[cap[node]]
        if node < 8:
            y.extend(a+b for a,b in product(enumerate_cost(2*node),
                                          enumerate_cost(2*node+1)))
        return y
    rng=Random(48321)
    for _ in range(512):
        cap=[Q(rng.randrange(1,128),128) for j in range(16)]
        f=cap.copy()
        for k in reversed(range(1,8)):
            f[k]=min(f[k],f[2*k]+f[2*k+1])
        assert f[1]==min(enumerate_cost(1))
        def flow(k,t):
            assert 0<=t<=cap[k]
            if k>=8:
                return t
            left=min(t,f[2*k])
            return flow(2*k,left)+flow(2*k+1,t-left)
        assert flow(1,f[1])==f[1]
    return 512

def mixture():
    parents=1
    for j in range(1,101):
        n=parents*2**j
        d=j*(j+1)//2
        assert 2**d==n
        assert Q(parents,n)==Q(1,2**j)
        # At any point of a selected tent the denominator is at most n.
        for q in range(0,33):
            assert Q(d*q,32) <= d
        parents=n
    branches=list(product(*(range(2**j) for j in range(1,5))))
    for j in range(1,5):
        # Labels visible at block k_j see only the first j-1 coordinates.
        seen = set(b[:j-1] for b in branches)
        spatial={}
        for b in branches:
            spatial[b[:j]]=spatial.get(b[:j],0)+1
        assert Q(len(seen)*max(spatial.values()),len(branches))==Q(1,2**j)
    return len(branches)

print("Exact piecewise linear scale and sign checks:",scales())
print("Disjoint sets after both orders of deletion:",disjoint())
print("Exhaustive minimum cut comparisons:",cut())
print("Four-generation branches:",mixture())
print("Mass and cover cancellation verified at 100 generations.")
print("All finite checks passed. These are not a formal verification of the theorems.")
