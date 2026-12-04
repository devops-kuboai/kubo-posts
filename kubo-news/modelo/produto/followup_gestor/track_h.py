import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d
def order(p):
    p=p.reshape(4,2).astype(np.float32);s=p.sum(1);d=np.diff(p,axis=1).ravel()
    return np.array([p[np.argmin(s)],p[np.argmin(d)],p[np.argmax(s)],p[np.argmax(d)]],np.float32)
def inter(l1,l2):
    (vx1,vy1,x1,y1),(vx2,vy2,x2,y2)=l1,l2
    t=np.linalg.solve(np.array([[vx1,-vx2],[vy1,-vy2]]),np.array([x2-x1,y2-y1]));return np.array([x1+vx1*t[0],y1+vy1*t[0]])
def mask(img):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    m=((g>230)&(hsv[...,1]<25)).astype(np.uint8)*255
    return cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
F0=96;Q=[]
for f in range(F0,215):
    img=cv2.imread(f'cf/c4/f{f+1:04d}.jpg');m=mask(img)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=cv2.contourArea)
    hull=cv2.convexHull(c);q=None
    for eps in (0.01,0.02,0.03,0.05):
        ap=cv2.approxPolyDP(hull,eps*cv2.arcLength(hull,True),True)
        if len(ap)==4:q=order(ap);break
    if q is None:q=order(cv2.boxPoints(cv2.minAreaRect(hull)))
    pts=hull.reshape(-1,2).astype(np.float32)
    # densifica o casco para ter pontos ao longo das arestas
    dense=[];n=len(pts)
    for i in range(n):
        a,b=pts[i],pts[(i+1)%n];L=int(np.linalg.norm(b-a))+1
        dense+= [a+(b-a)*k/L for k in range(L)]
    pts=np.array(dense,np.float32);lines=[]
    for k in range(4):
        a,b=q[k],q[(k+1)%4];ab=b-a;L=np.linalg.norm(ab);nrm=np.array([-ab[1],ab[0]])/L
        tp=((pts-a)@ab)/L**2;dist=np.abs((pts-a)@nrm)
        sel=pts[(tp>0.15)&(tp<0.85)&(dist<8)]
        lines.append(cv2.fitLine(sel,cv2.DIST_HUBER,0,0.01,0.01).ravel() if len(sel)>20 else None)
    if all(l is not None for l in lines):
        q=np.array([inter(lines[(k-1)%4],lines[k]) for k in range(4)],np.float32)
    Q.append(q)
Q=np.array(Q).reshape(len(Q),8)
sm=gaussian_filter1d(Q,sigma=2.5,axis=0,mode='nearest')
print('jitter (2a diferença) bruto',np.abs(np.diff(Q,2,axis=0)).mean(),'suave',np.abs(np.diff(sm,2,axis=0)).mean())
np.save('quads_h.npy',{'f0':F0,'q':sm.reshape(-1,4,2)})
