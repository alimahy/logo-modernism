import sys, math, cv2, numpy as np
sys.path.insert(0,'tools')
import builderA_lib as A
S=sys.argv[1]; scan='shapes/p026/p026-04.scan.png'
g=A.load(scan); cs=A.contours_img(g)
co,ro,_=A.fit_circle(cs[0]['pts']); big=[c for c in cs if c['depth']==1][0]
d=np.hypot(big['pts'][:,0]-co[0],big['pts'][:,1]-co[1]); ci,ri,_=A.fit_circle(A.on_circle(big['pts'],co,float(np.percentile(d,90)),0.02))
print('ring',co,ro,ci,ri, 'k',ri/ro)
# resample so that ring centre -> image centre and ro -> 1 (R' units), scale Z px per R'
Z=560; W=int(1.7*Z); H=int(2.0*Z)
M=np.float32([[ro*A.R0/Z,0,(co[0]*A.R0+A.N/2)-0.85*Z*ro*A.R0/Z],[0,ro*A.R0/Z,(co[1]*A.R0+A.N/2)-1.0*Z*ro*A.R0/Z]])
im=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderValue=230)
np.save(S+'/f04.npy',im)
v=cv2.cvtColor(np.clip(im,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
for k in range(-8,9):
    x=int(0.85*Z+k*0.1*Z); col=(0,0,255) if k%5==0 else (0,170,255)
    cv2.line(v,(x,0),(x,H),col,1); cv2.putText(v,f'{k/10:.1f}',(x+2,12),0,0.4,(200,0,0),1); cv2.putText(v,f'{k/10:.1f}',(x+2,H-6),0,0.4,(200,0,0),1)
for k in range(-10,11):
    y=int(1.0*Z+k*0.1*Z); col=(0,0,255) if k%5==0 else (0,170,255)
    cv2.line(v,(0,y),(W,y),col,1); cv2.putText(v,f'{k/10:.1f}',(2,y-2),0,0.4,(200,0,0),1); cv2.putText(v,f'{k/10:.1f}',(W-30,y-2),0,0.4,(200,0,0),1)
cv2.imwrite(S+'/z04g.png',v)
# translation vs mirror between the outer columns (inside the ring only)
ink=(cv2.GaussianBlur(im,(0,0),1.5)<150).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W]; rr=np.hypot((xx-0.85*Z)/Z,(yy-Z)/Z); ink[rr>ri/ro-0.03]=0
def X(x): return int(0.85*Z+x*Z)
L=ink[:, X(-0.62):X(-0.2)]
best={}
for name,src in (('translate',ink),('mirror',ink[:,::-1])):
    b=(0,0,0)
    for dx in range(X(0.1)-X(-0.62), X(0.5)-X(-0.62)):
        for dy in range(-25,26,2):
            x0=X(-0.62)+dx
            if x0+L.shape[1]>W: continue
            Rg=np.roll(src,-dy,0)[:, x0:x0+L.shape[1]]
            i=(L*Rg).sum()/max(1,np.maximum(L,Rg).sum())
            if i>b[0]: b=(float(i),dx/Z,dy/Z)
    best[name]=b
print(best)
