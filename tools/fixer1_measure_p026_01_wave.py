import sys, math, cv2, numpy as np
sys.path.insert(0,'tools')
from fixer1_lib import *
from scipy.optimize import least_squares
S=sys.argv[1]; ax=0.0364
g=blurred(S+'/l01.png')
top=[];bot=[]
for x in np.arange(-0.54,0.5401,0.02):
    e=[v for v in edges_col(g,x,ax) if v[0]>0.575]
    if len(e)>=2: top.append((x,e[0][0])); bot.append((x,e[1][0]))
    if abs(x*50-round(x*50))<1e-6 and int(round(x*50))%5==0: print(round(x,2),e)
top=np.array(top);bot=np.array(bot)
print('thickness vertical', np.round(bot[:,1]-top[:,1],3)[::3])
for y in (0.62,0.66,0.7,0.75,0.8,0.85,0.9): print('row',y,edges_row(g,y,ax))
def res(p,sym=False,tfix=None):
    x1,y1,x2,y2,r1,t=p[:6]
    if tfix: t=tfix
    D=math.hypot(x2-x1,y2-y1); r2o=D-r1; r2i=r2o-t
    if sym: pass
    xj=x1+(x2-x1)*r1/D
    out=[]
    for P,ra,rb in ((top,r1,r2o),(bot,r1+t,r2i)):
        xjj=x1+(x2-x1)*ra/D
        for x,y in P:
            out.append(math.hypot(x-x1,y-y1)-ra if x<xjj else math.hypot(x-x2,y-y2)-rb)
    return out
p0=[-0.27,0.25,0.29,1.30,0.49,0.21]
s=least_squares(res,p0); p=s.x; D=math.hypot(p[2]-p[0],p[3]-p[1])
print('free: C1',np.round(p[:2],3),'C2',np.round(p[2:4],3),'r1',round(p[4],3),'t',round(p[5],3),'r2out',round(D-p[4],3),'r2in',round(D-p[4]-p[5],3),'rms',round(float(np.sqrt(np.mean(s.fun**2))),4),'max',round(float(np.abs(s.fun).max()),4))
# half-turn symmetric: r2in = r1 -> D = 2 r1 + t ; parametrise centre M, angle, r1, t
def res2(q):
    mx,my,th,r1,t=q; D=2*r1+t; dx,dy=math.cos(th)*D/2,math.sin(th)*D/2
    return res([mx-dx,my-dy,mx+dx,my+dy,r1,t])
s2=least_squares(res2,[0,0.77,math.atan2(1.05,0.56),0.49,0.21]); q=s2.x
print('half-turn: M',np.round(q[:2],3),'angle',round(math.degrees(q[2]),2),'r1',round(q[3],3),'t',round(q[4],3),'rms',round(float(np.sqrt(np.mean(s2.fun**2))),4),'max',round(float(np.abs(s2.fun).max()),4))
