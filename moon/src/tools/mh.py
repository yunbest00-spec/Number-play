import json,numpy as np,os
D='/home/claude/ext/makehuman/makehuman/data/'
V=[];VT=[];F={};g=None
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('vt '): VT.append([float(x) for x in l.split()[1:3]])
    elif l.startswith('g '): g=l[2:].strip()
    elif l.startswith('f '):
        F.setdefault(g,[]).append([[int(y)-1 for y in x.split('/')[:2]] for x in l.split()[1:]])
V=np.array(V);VT=np.array(VT)
_t={}
def tgt(p):
    if p not in _t:
        d=np.zeros_like(V)
        for l in open(D+'targets/'+p+'.target'):
            if l[0]=='#' or not l.strip(): continue
            a=l.split(); d[int(a[0])]=[float(x) for x in a[1:4]]
        _t[p]=d
    return _t[p]
def morph(gender,ages,race='asian',muscle='average',weight='average',extra=()):
    v=V.copy()
    for age,w in ages.items():
        v+=w*tgt(f'macrodetails/{race}-{gender}-{age}')
        for m,mw in (muscle if isinstance(muscle,dict) else {muscle:1}).items():
            for b,bw in (weight if isinstance(weight,dict) else {weight:1}).items():
                v+=w*mw*bw*tgt(f'macrodetails/universal-{gender}-{age}-{m}muscle-{b}weight')
    for p,w in extra: v+=w*tgt(p)
    return v
SK=json.load(open(D+'rigs/default.mhskel'));WT=json.load(open(D+'rigs/default_weights.mhw'))['weights']
BN=SK['bones']
def joints(v): return {k:v[i].mean(0) for k,i in SK['joints'].items()}
