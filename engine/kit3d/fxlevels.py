"""How loud is every single sound effect of a scene?  python3 fxlevels.py <name>
After `make3d.py sound`. An effect that stands out by more than about 8 dB, or that you can't hear at all, gets another g in K.sfx(...)."""
import os, sys, numpy as np
K=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[K, os.path.dirname(K)]
import make3d as m, engine as E
from scipy.signal import butter, sosfilt
n=sys.argv[1]; own=m.inside(n); SR=m.SR; R=np.random.default_rng(11); d=m.data(n)
sos=butter(2,150,'high',fs=SR,output='sos')
def loud(x,win=.3):
    y=sosfilt(sos,x); k=int(win*SR); y=np.pad(y,(0,max(0,k-len(y)))); c=np.cumsum(np.r_[0,y**2]); r=(c[k:]-c[:-k])/k; return 10*np.log10(r.max()+1e-12)
rows=[]
for q in own['fx']:
    x=m.foley(E,R,q['k'],q.get('args',[])); x=x/(np.abs(x).max()+1e-9)*q.get('g',.5)*.30
    rows.append((q['at'],q['k'],q.get('g'),len(x)/SR,loud(x)))
for a,k,g,L,l in rows: print(f"{a:6.2f} {k:15s} g {g:.2f}  {L:4.1f} s  {l:6.1f} dB")
