import cv2,numpy as np,os
from PIL import Image
FPS=30;N=885;os.makedirs('out',exist_ok=True)
def clipframe(c,t):
    i=min(239,max(0,int(round(t*FPS))));return cv2.imread(f'cf/c{c}/f{i+1:04d}.jpg')
def base(T):
    if T<5.0: return clipframe(1,T),None
    if T<6.7: return clipframe(2,0.3+(T-5.0)),None
    if T<8.6: return clipframe(2,4.2+(T-6.7)),None
    return clipframe(3,T-8.6),'tab'
def order(pts):
    pts=pts.reshape(4,2).astype(np.float32);s=pts.sum(1);d=np.diff(pts,axis=1).ravel()
    return np.array([pts[np.argmin(s)],pts[np.argmin(d)],pts[np.argmax(s)],pts[np.argmax(d)]],np.float32)
prevq=None
for i in range(N):
    T=i/FPS;img,kind=base(T)
    if kind=='tab' and 10.6<=T<16.7:
        g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
        m=((g>200)&(hsv[...,1]<40)).astype(np.uint8)*255
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
        cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        if cs:
            c=max(cs,key=cv2.contourArea);A=cv2.contourArea(c)
            if A>0.04*1080*1920:
                hull=cv2.convexHull(c);q=None
                for eps in (0.01,0.02,0.03,0.05):
                    ap=cv2.approxPolyDP(hull,eps*cv2.arcLength(hull,True),True)
                    if len(ap)==4:q=order(ap);break
                if q is None:
                    rect=cv2.minAreaRect(hull);q=order(cv2.boxPoints(rect))
                if prevq is not None and np.abs(q-prevq).max()<40: q=0.6*q+0.4*prevq
                prevq=q
                ui=cv2.imread(f'ov_ui/f{int(round(T*FPS)):05d}.jpg')
                if ui is None: ui=cv2.imread(f'ov_ui/f{int(T*FPS):05d}.jpg')
                h,w=ui.shape[:2];src=np.float32([[0,0],[w,0],[w,h],[0,h]])
                M=cv2.getPerspectiveTransform(src,q)
                warp=cv2.warpPerspective(ui,M,(1080,1920),flags=cv2.INTER_LINEAR)
                quad=np.zeros((1920,1080),np.uint8);cv2.fillConvexPoly(quad,q.astype(np.int32),255)
                # so onde a tela esta visivel (dedos por cima ficam)
                mm=cv2.bitwise_and(quad,cv2.dilate(m,np.ones((5,5),np.uint8)))
                mm=cv2.GaussianBlur(mm,(5,5),0).astype(np.float32)[...,None]/255
                # leve ajuste de brilho/tom para casar com a cena
                warp=(warp.astype(np.float32)*0.97).clip(0,255)
                img=(img*(1-mm)+warp*mm).astype(np.uint8)
    ov=Image.open(f'ov_ov/f{i:05d}.png').convert('RGBA')
    bg=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)).convert('RGBA')
    bg.alpha_composite(ov);bg.convert('RGB').save(f'out/f{i:05d}.jpg',quality=93)
print('ok')
