from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
NS=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',s,index=0)
MONO=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',28)
def ink(im,box,thr=380):
    a=np.array(im.crop(box)).astype(int);m=a.sum(2)<thr;ys,xs=np.nonzero(m)
    return xs.min()+box[0],ys.min()+box[1],xs.max()+box[0],ys.max()+box[1],tuple(a.reshape(-1,3)[a.reshape(-1,3).sum(1).argmin()])
def fill(im,box,bgpt): ImageDraw.Draw(im).rectangle(box,fill=im.getpixel(bgpt))
def red_box(im,box):
    a=np.array(im.crop(box)).astype(int);m=(a[...,0]>200)&(a[...,1]<90)&(a[...,2]<90);ys,xs=np.nonzero(m)
    return xs.min()+box[0],ys.min()+box[1],xs.max()+box[0],ys.max()+box[1]
def move_badge(im,b,newx):
    x0,y0,x1,y1=b;p=im.crop((x0-2,y0-2,x1+3,y1+3));fill(im,(x0-3,y0-3,x1+4,y1+4),(x1+12,(y0+y1)//2));im.paste(p,(newx,y0-2))
def erase_word(im,x,y,w,h): fill(im,(x-2,y-3,x+w+3,y+h+4),(x+w+8,y-6))
def blue_codes(im,x0=260,x1=760):
    a=np.array(im).astype(int);sat=(a[...,2]-a[...,0]);m=(sat>90)&(a[...,2]>180)
    out=[];H=a.shape[0];y=0
    rows=m[:,x0:x1].any(1)
    while y<H:
        if rows[y]:
            y2=y
            while y2<H and rows[y2]:y2+=1
            if 12<y2-y<30:
                xs=np.nonzero(m[y:y2,x0:x1].any(0))[0]+x0;out.append((xs.min(),y,xs.max(),y2))
            y=y2
        else:y+=1
    return out
def code_fix(im,b):
    x0,y0,x1,y1=b
    # so corrige se comecar com VW: confere largura do bloco (VW-2026-00x ~183px)
    a=np.array(im.crop((x0,y0,x1,y1))).astype(int);sat=a[...,2]-a[...,0];k=np.unravel_index(sat.argmax(),sat.shape);col=tuple(a[k])
    fill(im,(x0-3,y0-3,x0+35,y1+3),(x0-8,(y0+y1)//2))
    ImageDraw.Draw(im).text((x0-1,y1),'PC',font=MONO,fill=col,anchor='ls')
# ---- h1
t=Image.open('realh/h1.png').convert('RGB')
hx0,hy0,hx1,hy1,col=ink(t,(284,548,330,590))
badge=red_box(t,(740,530,1000,600))
fill(t,(284,545,badge[0]-4,593),(274,570))
d=ImageDraw.Draw(t);f=NS('Medium',34);d.text((hx0,hy1),'Usinagem Gama Ltda',font=f,fill=col,anchor='ls')
move_badge(t,badge,int(hx0+d.textlength('Usinagem Gama Ltda',font=f)+18))
ex0,ey0,ex1,ey1,col=ink(t,(284,596,620,628),500)
fill(t,(284,594,780,630),(274,610))
d.text((ex0,ey1-5),'contato@usinagem-gama.exemplo.com.br',font=NS('Regular',26),fill=col,anchor='ls')
erase_word(t,1524,1705,49,23)
dm=ink(t,(1420,1696,1522,1736));b2=red_box(t,(1560,1680,1800,1750));move_badge(t,b2,dm[2]+18)
t.save('realh/r_h1.png')
# ---- h2/h3
for n in ('h2','h3'):
    t=Image.open(f'realh/{n}.png').convert('RGB')
    codes=[(280,178,462,197),(280,589,462,608),(280,999,462,1018)]
    for b in codes: code_fix(t,b)
    for (x,y,w,h) in ((1474,60,42,20),(1495,181,36,17),(793,593,36,17),(812,1003,36,17),(810,1413,36,17),(810,1823,36,17)): erase_word(t,x,y,w,h)
    if n=='h3':
        x0,y0,x1,y1,col=ink(t,(740,262,1400,300))
        fill(t,(740,262,1420,300),(1430,281))
        fnt=NS('Bold',33);asc,_=fnt.getmetrics()
        ImageDraw.Draw(t).text((744,y1-asc+ (0)),'PC-2026-001 · Conjunto Tampa Traseira',font=fnt,fill=col)
        im=cv2.cvtColor(np.array(t),cv2.COLOR_RGB2BGR)
        X0,Y0,X1,Y1=1120,340,1420,420;roi=im[Y0:Y1,X0:X1];bl=cv2.GaussianBlur(roi,(0,0),9)
        m=np.zeros(roi.shape[:2],np.float32);cv2.ellipse(m,((X1-X0)//2,(Y1-Y0)//2),(130,30),-5,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),8)[...,None]
        im[Y0:Y1,X0:X1]=(roi*(1-m)+bl*m).astype(np.uint8);t=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
    t.save(f'realh/r_{n}.png')
Image.open('realh/h4.png').convert('RGB').save('realh/r_h4.png')
