"""builderC, 2026-12-06 (p031 hexagon-dot family only). Step 2 of 3: group the dots into 13 figures and fit a triangular lattice to each -> <scratch>/lattice.json (lattice coords + colour per dot)
usage (from the project root): python tools/builderC_hexdots_lattice.py <scratch dir>   then builderC_hexdots_scan.py <scratch dir>, then builders/p031_hexdots.py
Note: dot centres come from a 6x resize, so they carry a pixel-centre offset of 0.5/6 - 0.5 px; builderC_hexdots_scan.py corrects it."""
import cv2, numpy as np, sys, json, math
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import cdist
S=sys.argv[1]
D=np.load(S+'/dots.npy'); D=D[D[:,2]>0.5]
A=cdist(D[:,:2],D[:,:2])<10.5
n,lab=connected_components(A)
figs=[D[lab==k] for k in range(n)]
print(n,[len(f) for f in figs])
cen=[f[:,:2].mean(0) for f in figs]
top=min(range(n),key=lambda k:cen[k][1]); rest=[k for k in range(n) if k!=top]
rest.sort(key=lambda k:cen[k][1]); rows=[sorted(rest[i:i+4],key=lambda k:cen[k][0]) for i in (0,4,8)]
order=[top]+[k for r in rows for k in r]
out={}
for idx,k in enumerate(order,1):
    f=figs[k]; P=f[:,:2]; dd=cdist(P,P); np.fill_diagonal(dd,99); p=np.median(dd.min(1))
    flat = idx in (2,6,10); th=0 if flat else 30
    b1=np.array([math.cos(math.radians(th)),math.sin(math.radians(th))]); b2=np.array([math.cos(math.radians(th+60)),math.sin(math.radians(th+60))])
    c=P[np.argmin(np.linalg.norm(P-P.mean(0),axis=1))] if idx>1 else P[np.argmin(np.linalg.norm(P-(P.mean(0)),axis=1))]
    p=7.9; M=np.array([b1*p,b2*p]).T
    for it in range(40):
        ij=np.round(np.linalg.solve(M,(P-c).T).T)
        X=np.c_[ij,np.ones(len(P))]; sol,_,_,_=np.linalg.lstsq(X,P,rcond=None)
        M=sol[:2].T; c=sol[2]
    res=np.linalg.norm(X@sol-P,axis=1)
    # recentre on centroid of lattice coords (rounded)
    red=f[:,3]>0.25
    out[idx]=dict(center=c.tolist(),M=M.tolist(),flat=flat,pitch_px=float(p),res_max=float(res.max()),res_mean=float(res.mean()),
                  dots=[[int(a),int(b),int(r)] for (a,b),r in zip(ij,red)])
    v1,v2=M[:,0],M[:,1]
    print(idx,len(P),'pitch %.2f |b1| %.2f |b2| %.2f ang1 %.1f ang between %.1f res max %.2f mean %.2f'%(p,np.linalg.norm(v1),np.linalg.norm(v2),math.degrees(math.atan2(v1[1],v1[0])),math.degrees(math.acos(v1@v2/np.linalg.norm(v1)/np.linalg.norm(v2))),res.max(),res.mean()),'red',int(red.sum()),'dup',len(P)-len(set(map(tuple,ij.tolist()))))
    print('   ij range',ij.min(0),ij.max(0),'mean',ij.mean(0))
json.dump(out,open(S+'/lattice.json','w'))
