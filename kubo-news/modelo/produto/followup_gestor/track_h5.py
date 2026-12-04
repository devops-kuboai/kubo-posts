import cv2,numpy as np
from scipy.signal import savgol_filter
def order(p):
    p=p.reshape(4,2).astype(np.float32);s=p.sum(1);d=np.diff(p,axis=1).ravel()
    return np.array([p[np.argmin(s)],p[np.argmin(d)],p[np.argmax(s)],p[np.argmax(d)]],np.float32)
def inter(l1,l2):
    (vx1,vy1,x1,y1),(vx2,vy2,x2,y2)=l1,l2
    t=np.linalg.solve(np.array([[vx1,-vx2],[vy1,-vy2]]),np.array([x2-x1,y2-y1]));return np.array([x1+vx1*t[0],y1+vy1*t[0]])
def contour(f):
    img=cv2.imread(f'cf/c5/f{f+1:04d}.jpg');g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    m=((g>225)&(hsv[...,1]<30)).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=cv2.contourArea)
    return c if cv2.contourArea(c)>0.006*1080*1920 else None
def fit(pts,a,b,t0,t1,tol):
    ab=b-a;L=np.linalg.norm(ab);n=np.array([-ab[1],ab[0]])/L
    tp=((pts-a)@ab)/L**2;dist=np.abs((pts-a)@n)
    sel=pts[(tp>t0)&(tp<t1)&(dist<tol)&(pts[:,0]<1060)&(pts[:,1]>4)&(pts[:,1]<1915)]
    return cv2.fitLine(sel,cv2.DIST_HUBER,0,0.01,0.01).ravel() if len(sel)>12 else None
def measure(f,q0):
    c=contour(f)
    if c is None: return None
    pts=c.reshape(-1,2).astype(np.float32)
    q=q0
    for tol in (45,20,8,5):
        lt=fit(pts,q[0],q[1],0.06,0.55,tol);lb=fit(pts,q[3],q[2],0.06,0.55,tol);ll=fit(pts,q[0],q[3],0.12,0.88,tol)
        if lt is None or lb is None or ll is None: return None
        TL=inter(ll,lt);BL=inter(ll,lb)
        dt=np.array(lt[:2]);db=np.array(lb[:2])
        if dt[0]<0: dt=-dt
        if db[0]<0: db=-db
        h=np.linalg.norm(BL-TL);q=np.array([TL,TL+dt*1.5*h,BL+db*1.5*h,BL],np.float32)
    return TL,BL,dt,db
# inicializacao com casco num quadro bom
c=contour(120);hull=cv2.convexHull(c);ap=cv2.approxPolyDP(hull,0.02*cv2.arcLength(hull,True),True);q=order(ap)
R={}
for f in range(120,172):
    m=measure(f,q)
    if m is None: break
    R[f]=m;TL,BL,dt,db=m;h=np.linalg.norm(BL-TL);q=np.array([TL,TL+dt*1.5*h,BL+db*1.5*h,BL],np.float32)
TL,BL,dt,db=R[120];h=np.linalg.norm(BL-TL);q=np.array([TL,TL+dt*1.5*h,BL+db*1.5*h,BL],np.float32)
for f in range(119,56,-1):
    m=measure(f,q)
    if m is None: break
    R[f]=m;TL,BL,dt,db=m;h=np.linalg.norm(BL-TL);q=np.array([TL,TL+dt*1.5*h,BL+db*1.5*h,BL],np.float32)
fs=sorted(R);print('faixa',fs[0],fs[-1],len(fs))
A=np.array([np.concatenate([R[f][0],R[f][1],R[f][2],R[f][3]]) for f in fs])  # TLx,TLy,BLx,BLy,dtx,dty,dbx,dby
win=9
S=savgol_filter(A,win,2,axis=0,mode='interp')
print('residuo TL/BL medio',np.abs(S[:,:4]-A[:,:4]).mean(),'max',np.abs(S[:,:4]-A[:,:4]).max())
# razao largura/altura: tela de tablet 16:10 vista em perspectiva; usa uma curva suave que cresce com a abertura
h=np.linalg.norm(S[:,2:4]-S[:,0:2],axis=1)
fr=(np.array(fs)-fs[0])/(fs[-1]-fs[0])
r_top=1.30+0.15*fr; r_bot=1.30+0.15*fr
Q=[]
for i,f in enumerate(fs):
    TL=S[i,0:2];BL=S[i,2:4];dt=S[i,4:6]/np.linalg.norm(S[i,4:6]);db=S[i,6:8]/np.linalg.norm(S[i,6:8])
    Q.append([TL,TL+dt*r_top[i]*h[i],BL+db*r_bot[i]*h[i],BL])
res=np.abs(S[:,:4]-A[:,:4]).max(1);print('frames res>2.5',[ (f,round(float(res[i]),1)) for i,f in enumerate(fs) if res[i]>2.5])
np.save('quads_h5.npy',{'f0':fs[0],'q':np.array(Q,np.float32)})
