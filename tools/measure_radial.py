"""Measure a radial mark: crop -> ellipse-normalise -> symmetry order, ring radii, phase.
usage: python tools/measure_radial.py pages/p010.jpeg x0 y0 x1 y1 out_prefix"""
import cv2, numpy as np, sys, json
f,x0,y0,x1,y1,out=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
im=cv2.imread(f); c=im[y0:y1,x0:x1]
S=8
big=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
g=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY).astype(np.float32)
bg=cv2.GaussianBlur(cv2.dilate(g,np.ones((int(sys.argv[7]) if len(sys.argv)>7 else 1,)*2,np.uint8)),(0,0),60); n=np.clip(g/bg,0,1.2)   # flatten lighting; optional 7th arg = paper-max window (px at 8x) for FILLED marks, so solid ink doesn't count as background
import os
ink=(n<float(os.environ.get('INK',0.80))).astype(np.uint8)   # INK=0.5 for solid marks: ignore soft halo
cnts,_=cv2.findContours(ink,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
pts=np.vstack([k for k in cnts if cv2.contourArea(k)>50])
hull=cv2.convexHull(pts)
(cx,cy),(MA,ma),ang=cv2.fitEllipse(hull)
if os.environ.get('ASPECT'):   # non-circular silhouettes: ASPECT="ratio,angle" borrows the page distortion from a neighbouring round mark
    ratio,ang=map(float,os.environ['ASPECT'].split(',')); t=np.deg2rad(ang); Rm=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
    A0=Rm.T@np.diag([1.0,1.0/ratio])@Rm; hp=(hull.reshape(-1,2).astype(np.float64))@A0.T
    (ex,ey),er=cv2.minEnclosingCircle(hp.astype(np.float32)); cx,cy=np.linalg.inv(A0)@np.array([ex,ey]); MA=2*er; ma=2*er*ratio
# affine: ellipse -> circle radius 220 in 512 canvas
N=512; R=220.
t=np.deg2rad(ang); Rm=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
A=Rm.T@np.diag([2*R/MA,2*R/ma])@Rm
M=np.hstack([A,(np.array([N/2,N/2])-A@np.array([cx,cy]))[:,None]])
norm=cv2.warpAffine(n,M,(N,N),borderValue=1.0)
cv2.imwrite(out+'_norm.png',np.clip(norm*255/1.05,0,255).astype(np.uint8))
dark=1-np.clip(norm,0,1)
pol=cv2.warpPolar(dark,(256,720),(N/2,N/2),256,cv2.WARP_POLAR_LINEAR)  # rows=angle(0.5deg), cols=radius px
# symmetry order from angular spectrum in mid band
band=pol[:,int(.35*R):int(.75*R)].mean(1); sp=np.abs(np.fft.rfft(band-band.mean()))
order=int(np.argmax(sp[2:64])+2)
ph=np.angle(np.fft.rfft(band-band.mean())[order])
line_ang=(-ph/order)*180/np.pi % (360/order)   # angle (deg, image coords, clockwise from +x) of a dark radial line
prof=pol.mean(0)/ (1e-6+pol.mean(0).max())
print(json.dumps(dict(ellipse=[cx/S+x0,cy/S+y0,MA/S,ma/S,ang],order=order,line_angle_deg=round(float(line_ang),2),top5_orders=[int(i+2) for i in np.argsort(sp[2:64])[::-1][:5]])))
print('radial darkness profile (r/R : value)')
for r in range(0,250,4): print(f'{r/R:.2f} {"#"*int(prof[r]*50)}')
