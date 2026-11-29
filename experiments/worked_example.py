"""Verify the constructed example in Section 6, not a learning experiment."""
from itertools import combinations
from math import prod, isclose
D={'A':(300,.95,(.90,0.0)), 'B':(300,.90,(.80,0.0)), 'C':(280,.65,(0.0,.95))}
W=(.2,.8); ALPHA=.2; BETA=1.; B=600

def cost(S): return sum(D[d][0] for d in S)
def utility(S):
    return ALPHA*sum(D[d][1] for d in S)+BETA*sum(w*(1-prod(1-D[d][2][i] for d in S)) for i,w in enumerate(W))

def greedy():
    selected=[]
    while True:
        feasible=[d for d in D if d not in selected and cost(selected)+D[d][0]<=B]
        if not feasible: break
        d=min(feasible,key=lambda d:(-(utility(selected+[d])-utility(selected))/D[d][0],d))
        if utility(selected+[d])<=utility(selected): break
        selected.append(d)
    singleton=max(([d] for d in D if D[d][0]<=B),key=utility,default=[])
    return max([selected,singleton],key=utility)

if __name__=='__main__':
    subsets=[S for k in range(len(D)+1) for S in combinations(D,k) if cost(S)<=B]
    for S in subsets: print(f'{str(S):12} {cost(S):3} tokens  F={utility(S):.3f}')
    exact=max(subsets,key=utility); selected=greedy()
    assert set(exact)==set(selected)=={'A','C'}
    assert isclose(utility(exact),1.26) and isclose(utility(('A','B')),.566)
    assert cost(selected)<=B
    print('Exact optimum:',exact,'; greedy:',selected,'; checks passed.')
