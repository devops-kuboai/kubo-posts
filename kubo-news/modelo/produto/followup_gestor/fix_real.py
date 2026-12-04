from PIL import Image,ImageDraw,ImageFont
import numpy as np
NS=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',s,index=0)
MONO=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',28)
def ink(im,box,thr=380):
    a=np.array(im.crop(box)).astype(int);m=a.sum(2)<thr;ys,xs=np.nonzero(m)
    return xs.min()+box[0],ys.min()+box[1],xs.max()+box[0],ys.max()+box[1],tuple(a.reshape(-1,3)[a.reshape(-1,3).sum(1).argmin()])
def fill(im,box,bgpt):
    ImageDraw.Draw(im).rectangle(box,fill=im.getpixel(bgpt))
def move_badge(im,badge,newx):
    x0,y0,x1,y1=badge;b=im.crop((x0-2,y0-2,x1+3,y1+3));fill(im,(x0-3,y0-3,x1+4,y1+4),(x1+12,(y0+y1)//2));im.paste(b,(newx,y0-2))
def code_fix(im,y):
    a=np.array(im.crop((60,y-4,110,y+24))).astype(int);m=(a[...,2]-a[...,0])>60;ys,xs=np.nonzero(m)
    col=tuple(a[ys[0],xs[0]]) if len(xs) else (22,104,240)
    # cor mais saturada
    sat=a[...,2]-a[...,0];k=np.unravel_index(sat.argmax(),sat.shape);col=tuple(a[k])
    fill(im,(63,y-3,101,y+22),(58,y+10))
    ImageDraw.Draw(im).text((64,y+19),'PC',font=MONO,fill=col,anchor='ls')
def erase_word(im,x,y,w,h):
    fill(im,(x-2,y-3,x+w+3,y+h+4),(x+w+8,y-6))
# ---- tela1
t1=Image.open('tela1.png').convert('RGB')
hx0,hy0,hx1,hy1,col=ink(t1,(70,548,115,590))   # 'Hc' -> baseline = hy1
fill(t1,(70,545,550,593),(60,570))
d=ImageDraw.Draw(t1);f=NS('Medium',34);d.text((hx0,hy1),'Usinagem Gama Ltda',font=f,fill=col,anchor='ls')
end=hx0+d.textlength('Usinagem Gama Ltda',font=f);move_badge(t1,(556,544,713,591),int(end+18))
ex0,ey0,ex1,ey1,col=ink(t1,(70,596,400,628),500)
fill(t1,(70,594,560,630),(60,610))
d.text((ex0,ey1-5),'contato@usinagem-gama.exemplo.com.br',font=NS('Regular',26),fill=col,anchor='ls')
# Demo VW titulo
erase_word(t1,1182,1769,49,23)
dm=ink(t1,(1080,1760,1180,1800));move_badge(t1,(1248,1756,1405,1803),dm[2]+18)
t1.save('r_tela1.png')
# ---- tela2 e tela3
DEMO=((913,144),(1281,265),(579,725),(598,1135),(596,1593),(596,2003),(598,2413))
for name in ('tela2','tela3'):
    t=Image.open(name+'.png').convert('RGB')
    for y in (261,721,1131,2409): code_fix(t,y)
    for x,y in DEMO: erase_word(t,x,y,36,17)
    erase_word(t,918,138,48,30)
    if name=='tela3':
        x0,y0,x1,y1,col=ink(t,(400,612,1200,652))
        fill(t,(400,612,1200,652),(1150,630))
        fnt=NS('Bold',33);asc,_=fnt.getmetrics();ImageDraw.Draw(t).text((403,645-asc),'PC-2026-001 · Conjunto Tampa Traseira',font=fnt,fill=col)
    t.save('r_'+name+'.png')
# ---- tela4
t4=Image.open('tela4.png').convert('RGB')
erase_word(t4,416,2098,33,16);erase_word(t4,186,2502,43,20)
t4.save('r_tela4.png')
t4=Image.open('r_tela4.png').convert('RGB')
fill(t4,(95,2680,340,2767),(60,2700))
ImageDraw.Draw(t4).text((101,2712),'Usinagem Gama',font=NS('Medium',27),fill=(30,41,59),anchor='ls')
t4.save('r_tela4.png')
