import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d
D=np.load('quads_h.npy',allow_pickle=True).item();F0=D['f0'];QS=list(D['q'])  # quads ja suavizados a partir de F0
def mask(img):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    m=((g>230)&(hsv[...,1]<25)).astype(np.uint8)*255
    return cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
def inter(l1,l2):
    (vx1,vy1,x1,y1),(vx2,vy2,x2,y2)=l1,l2
    t=np.linalg.solve(np.array([[vx1,-vx2],[vy1,-vy2]]),np.array([x2-x1,y2-y1]));return np.array([x1+vx1*t[0],y1+vy1*t[0]])
def unit(v): return v/np.linalg.norm(v)
# razao largura/altura (borda de cima / borda da esquerda) nos quadros completos
def ratio(q): return np.linalg.norm(q[1]-q[0])/np.linalg.norm(q[3]-q[0]), np.linalg.norm(q[2]-q[3])/np.linalg.norm(q[3]-q[0])
R=np.array([ratio(q) for q in QS[:20]]);fs=np.arange(20)
pt=np.polyfit(fs,R[:,0],1);pb=np.polyfit(fs,R[:,1],1)
prev=QS[0].copy();back=[]
f=F0-1
while f>=70:
    img=cv2.imread(f'cf/c4/f{f+1:04d}.jpg');m=mask(img)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    if not cs: break
    c=max(cs,key=cv2.contourArea)
    if cv2.contourArea(c)<0.006*1080*1920: break
    hull=cv2.convexHull(c).reshape(-1,2).astype(np.float32)
    dense=[];n=len(hull)
    for i in range(n):
        a,b=hull[i],hull[(i+1)%n];L=int(np.linalg.norm(b-a))+1;dense+=[a+(b-a)*k/L for k in range(L)]
    pts=np.array(dense,np.float32);pts=pts[(pts[:,0]<1072)&(pts[:,1]>2)&(pts[:,1]<1917)]
    lines={}
    for k,(i,j) in {'top':(0,1),'bot':(3,2),'left':(0,3)}.items():
        a,b=prev[i],prev[j];ab=b-a;L=np.linalg.norm(ab);nrm=np.array([-ab[1],ab[0]])/L
        tp=((pts-a)@ab)/L**2;dist=np.abs((pts-a)@nrm)
        sel=pts[(tp>0.02)&(tp<(0.98 if k=='left' else 1.5))&(dist<25)]
        if len(sel)<15: lines=None;break
        lines[k]=cv2.fitLine(sel,cv2.DIST_HUBER,0,0.01,0.01).ravel()
    if lines is None: break
    TL=inter(lines['left'],lines['top']);BL=inter(lines['left'],lines['bot'])
    h=np.linalg.norm(BL-TL);x=f-F0
    rt=max(0.3,np.polyval(pt,x));rb=max(0.3,np.polyval(pb,x))
    dt=unit(np.array(lines['top'][:2]));db=unit(np.array(lines['bot'][:2]))
    if dt[0]<0: dt=-dt
    if db[0]<0: db=-db
    TR=TL+dt*rt*h;BR=BL+db*rb*h
    q=np.array([TL,TR,BR,BL],np.float32);back.append(q);prev=q;f-=1
back=back[::-1];start=F0-len(back)
allq=np.array(back+QS).reshape(-1,8)
sm=gaussian_filter1d(allq,sigma=1.5,axis=0,mode='nearest')
# mantem os quadros completos como estavam (ja suavizados), suaviza a juncao
sm[len(back)+3:]=allq[len(back)+3:]
np.save('quads_h2.npy',{'f0':start,'q':sm.reshape(-1,4,2)})
print('inicio',start,'quadros extras',len(back))
