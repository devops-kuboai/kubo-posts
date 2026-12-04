import cv2,numpy as np,os,sys
from PIL import Image
FPS=30;N=885;OUT=sys.argv[1] if len(sys.argv)>1 else 'out2';UIDIR=sys.argv[2] if len(sys.argv)>2 else 'ov_ui'
os.makedirs(OUT,exist_ok=True)
D=np.load('quads_h5.npy',allow_pickle=True).item();F0=D['f0'];QS=D['q']
BG=np.array([251,246,243],np.float32)  # fundo claro do app (BGR)
def clipframe(c,t):
    i=min(239,max(0,int(round(t*FPS))));return i,cv2.imread(f'cf/c{c}/f{i+1:04d}.jpg')
def wmask(img):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    m=((g>215)&(hsv[...,1]<35)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    return m
UI=cv2.imread('realh/u1.jpg')
def uiimg(T): return UI
for i in range(N):
    T=i/FPS
    if T<5.0: _,img=clipframe(1,T)
    elif T<6.7: _,img=clipframe(2,0.3+(T-5.0))
    elif T<8.6: _,img=clipframe(2,4.2+(T-6.7))
    else:
        f=min(191,int(round((T-8.6)*24)));img=cv2.imread(f'cf/c5/f{f+1:04d}.jpg')
        if 56<=f<F0+len(QS):
            m=wmask(img)
            cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
            scr=np.zeros_like(m)
            if cs:
                c=max(cs,key=cv2.contourArea)
                if cv2.contourArea(c)>0.01*1080*1920: cv2.drawContours(scr,[c],-1,255,-1)
            scr=cv2.bitwise_and(scr,m)
            out=np.empty_like(img,dtype=np.float32);out[:]=BG
            alpha_ui=0.0
            if F0<=f<F0+len(QS):
                q=QS[f-F0].astype(np.float32);ui=uiimg(T);h,w=ui.shape[:2]
                M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q)
                warp=cv2.warpPerspective(ui,M,(1080,1920),flags=cv2.INTER_CUBIC,borderValue=tuple(int(x) for x in BG)).astype(np.float32)
                alpha_ui=1.0
                k=f-F0;v=np.abs(QS[min(k+1,len(QS)-1)]-QS[max(k-1,0)]).mean()/2
                s=min(3.0,v/15.0)
                if s>0.4: warp=cv2.GaussianBlur(warp,(0,0),s)
                out=out*(1-alpha_ui)+warp*alpha_ui
            mm=cv2.GaussianBlur(scr,(3,3),0).astype(np.float32)[...,None]/255
            img=(img*(1-mm)+out*0.98*mm).clip(0,255).astype(np.uint8)
    ov=Image.open(f'ov_ov/f{i:05d}.png').convert('RGBA')
    bg=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)).convert('RGBA');bg.alpha_composite(ov)
    bg.convert('RGB').save(f'{OUT}/f{i:05d}.jpg',quality=93)
print('ok')
