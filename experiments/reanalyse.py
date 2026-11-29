"""Recompute retrieval metrics from the bundled projection or original JSON."""
import csv, json, sys
from pathlib import Path
from statistics import mean
METHODS=['dense','lexical','hybrid','hybrid_no_expansion','hybrid_temporal']
def load(path):
    if path.suffix=='.json': return json.loads(path.read_text(encoding='utf-8'))['retrieval']['rows']
    def ids(s): return [int(x) for x in s.split(',') if x]
    with path.open(encoding='utf-8', newline='') as f:
        return [dict(id=r['id'], language=r['language'], split=r['split'], relevant=ids(r['relevant']),top4={m:ids(r[m]) for m in METHODS}) for r in csv.DictReader(f,delimiter=';')]
def measures(r,m):
    gold=set(r['relevant']); pred=r['top4'][m][:4]; hits=len(gold.intersection(pred))
    return (int(hits>0), hits/len(gold), next((1/i for i,x in enumerate(pred,1) if x in gold),0))
if __name__=='__main__':
    rows=load(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1] / 'datasets' / 'darisai' / 'retrieval_rows.csv')
    print('Method                         Hit@4    Recall@4   MRR@4')
    for m in METHODS:
        h,r,mrr=map(mean,zip(*(measures(x,m) for x in rows)))
        print(f'{m:28} {h:8.4f} {r:10.4f} {mrr:8.4f}')
    print('Split/language counts:', {(s,l):sum(r['split']==s and r['language']==l for r in rows) for s in ['tune','holdout'] for l in ['ru','en','kk']})
