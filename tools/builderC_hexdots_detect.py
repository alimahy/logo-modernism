"""builderC, 2026-12-06 (p031 hexagon-dot family only). Step 1 of 3: detect the dot centres and colours on pages/p015.jpeg -> <scratch>/dots.npy, det.png
usage (from the project root): python tools/builderC_hexdots_detect.py <scratch dir>   then builderC_hexdots_scan.py <scratch dir>, then builders/p031_hexdots.py
Note: dot centres come from a 6x resize, so they carry a pixel-centre offset of 0.5/6 - 0.5 px; builderC_hexdots_scan.py corrects it."""
import cv2, numpy as np, sys, json
from scipy import ndimage as ndi
S=sys.argv[1]
a=cv2.imread('pages/p015.jpeg').astype(np.float32)
x0,y0,x1,y1=520,55,870,480
c=a[y0:y1,x0:x1]; K=6
u=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4)
bg=cv2.GaussianBlur(cv2.dilate(u,np.ones((61,61),np.uint8)),(0,0),30)
n=np.clip(u/bg,0,1)
dark=1-n.min(axis=2)            # both red and black are dark in the min channel
dark=cv2.GaussianBlur(dark,(0,0),K*0.5)
mx=ndi.maximum_filter(dark,size=int(K*4.5))
pk=np.argwhere((dark==mx)&(dark>0.22)); pk=pk[(pk[:,0]>20)&(pk[:,1]>20)&(pk[:,0]<dark.shape[0]-20)&(pk[:,1]<dark.shape[1]-20)]
out=[]
for y,x in pk:
    b,g,r=n[y-3:y+4,x-3:x+4].reshape(-1,3).mean(0)
    red=(r-(g+b)/2)
    out.append([x0+x/K,y0+y/K,float(dark[y,x]),float(red)])
out=np.array(out); print(len(out)); np.save(S+'/dots.npy',out)
print(np.histogram(out[:,3],bins=12)); print(np.histogram(out[:,2],bins=10))
vis=np.clip(u,0,255).astype(np.uint8)
for X,Y,d,rd in out:
    cv2.circle(vis,(int((X-x0)*K),int((Y-y0)*K)),14,(0,0,255) if rd>0.15 else (0,255,0),1)
cv2.imwrite(S+'/det.png',vis[:, :])
