import sys, math, cv2, numpy as np
sys.path.insert(0,'tools')
from fixer1_lib import *
import builderA_lib as A
from arcfit import fit_mask, describe, overlay
S=sys.argv[1]; scan='shapes/p026/p026-01.scan.png'
# residual shear: try levels, maximise mirror symmetry of the body (rows above the wave)
best=None
for deg in np.arange(-4,1.01,0.25):
    level(scan,deg,S+'/l01.png'); g=A.load(S+'/l01.png'); ax,_,e=A.best_centre(g,'mirror',0.1,rows=(20,385))
    if best is None or e<best[0]: best=(e,deg,ax)
    print(deg, round(ax,4), round(e,1))
print('best',best)
deg=best[1]; level(scan,deg,S+'/l01.png'); g=A.load(S+'/l01.png'); ax=best[2]
gs=A.mirror_mean(A.shifted(g,ax,0)); cv2.imwrite(S+'/s01.png',np.clip(gs,0,255).astype(np.uint8))
for tol in (2.3,):
    outs=fit_mask(S+'/s01.png',tol=tol,thr=150); describe(outs); overlay(cv2.imread(S+'/s01.png'),outs,S+'/o01.png')
gb=cv2.GaussianBlur(gs,(0,0),1.0)
for y in (-0.8,-0.6,-0.4,-0.2,-0.1,0,0.1,0.2,0.3,0.45,0.5,0.7,0.75,0.8): print('row',y,edges_row(gb,y))
for x in (-0.5,-0.4,-0.3,-0.1,0,0.1,0.3,0.4,0.5,0.57): print('col',x,edges_col(gb,x))
