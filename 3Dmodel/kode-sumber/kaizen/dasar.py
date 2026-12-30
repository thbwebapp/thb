"""Tubuh dasar CC0 (MakeHuman/MPFB hm08) -> numpy; koordinat Blender (Z atas, muka -Y), meter."""
import numpy as np, gzip, json, os
D='/home/claude/unduh/mpfb2/src/mpfb/data/'
def muat():
    V=[];VT=[];F=[];FT=[];G=[];g=''
    for l in open(D+'3dobjs/base.obj'):
        s=l.split()
        if not s: continue
        if s[0]=='v': V.append([float(x) for x in s[1:4]])
        elif s[0]=='vt': VT.append([float(x) for x in s[1:3]])
        elif s[0]=='g': g=s[1]
        elif s[0]=='f':
            a=[p.split('/') for p in s[1:]]; F.append([int(p[0])-1 for p in a]); FT.append([int(p[1])-1 for p in a]); G.append(g)
    return np.array(V),np.array(VT),F,FT,np.array(G)
def target(p):
    i=[];d=[]
    for l in gzip.open(D+'targets/'+p+'.target.gz','rt'):
        s=l.split()
        if len(s)==4 and s[0][0]!='#': i.append(int(s[0])); d.append([float(x) for x in s[1:]])
    return np.array(i,int),np.array(d).reshape(-1,3)
def terap(V,daftar):
    for p,w in daftar:
        ps=[p]
        if p.split('/')[-1].startswith('l-') : ps.append(p.replace('/l-','/r-'))
        for q in ps:
            i,d=target(q); V[i]+=w*d
    return V
def ke_blender(V): return np.stack([V[:,0],-V[:,2],V[:,1]],1)*0.1
def bobot(nama='game_engine'):
    w=json.load(open(D+f'rigs/standard/weights.{nama}.json'))['weights']; r=json.load(open(D+f'rigs/standard/rig.{nama}.json'))
    return w,r
