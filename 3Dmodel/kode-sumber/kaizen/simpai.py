from collections import defaultdict
class Topo:
    def __init__(s,faces):
        s.nb=defaultdict(set); s.fe=defaultdict(list); s.vf=defaultdict(list)
        for i,f in enumerate(faces):
            for a,b in zip(f,list(f[1:])+[f[0]]): s.nb[a].add(b); s.nb[b].add(a); s.fe[frozenset((a,b))].append(i); s.vf[a].append(i)
        s.F=faces
    def lanjut(s,a,b):
        if len(s.nb[b])!=4: return None
        fs=set(s.fe[frozenset((a,b))]); 
        for c in s.nb[b]:
            if c!=a and not fs & set(s.fe[frozenset((b,c))]): return c
    def simpul(s,a,b,maks=400):
        p=[a,b]
        while len(p)<maks:
            c=s.lanjut(p[-2],p[-1])
            if c is None: return p,False
            if c==p[0]: return p,True
            p.append(c)
        return p,False
