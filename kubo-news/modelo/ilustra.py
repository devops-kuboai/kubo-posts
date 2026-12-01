"""Ilustrações vetoriais das capas do KUBO NEWS (3:2, 1500x1000), quando não há foto livre disponível.
Uso: python3 ilustra.py  -> gera px/<nome>.jpg para cada cena."""
import os,subprocess
W,H=1500,1000
NAVY='#0c1b40';BLUE='#1668f0';SKY='#dbe8ff';LIL='#ece6ff';YEL='#ffc94d';GRN='#2fbf71';PINK='#ff8fa3';WHITE='#ffffff'
SKINS=['#f2c7a5','#c98b62','#8d5a3b','#e8b48f','#a8714d']
HAIRS=['#2b1d16','#5a3825','#111111','#b5763c','#3a2a20']
def bg(c1,c2,extra=''):
    return f'''<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#0c1b40" flood-opacity="0.16"/></filter></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<circle cx="1320" cy="140" r="260" fill="#ffffff" opacity="0.35"/><circle cx="120" cy="900" r="300" fill="#ffffff" opacity="0.30"/>{extra}'''
def person(x,y,s=1,skin=0,hair=0,shirt=BLUE,style='short',arm=None,flip=False):
    """Busto de pessoa. (x,y)= centro da cabeça. arm: None, 'up' (mão levantada à frente), 'phone'."""
    sk=SKINS[skin];hr=HAIRS[hair]
    t=f'translate({x},{y}) scale({-s if flip else s},{s})'
    hairp={'short':f'<path d="M-62,-10 C-66,-80 66,-80 62,-10 C55,-45 30,-52 0,-50 C-30,-52 -55,-45 -62,-10Z" fill="{hr}"/>',
           'long':f'<path d="M-64,10 C-70,-82 70,-82 64,10 C58,-30 20,-46 -6,-44 C-30,-40 -56,-30 -64,10Z" fill="{hr}"/>',
           'bun':f'<circle cx="0" cy="-78" r="30" fill="{hr}"/><path d="M-62,-10 C-66,-80 66,-80 62,-10 C50,-50 -50,-50 -62,-10Z" fill="{hr}"/>',
           'curly':''.join(f'<circle cx="{cx}" cy="{cy}" r="30" fill="{hr}"/>' for cx,cy in [(-50,-30),(-30,-62),(0,-72),(30,-62),(50,-30),(-58,5),(58,5)])}[style]
    back=f'<path d="M-66,-8 C-72,-86 72,-86 66,-8 L72,120 C40,130 -40,130 -72,120Z" fill="{hr}"/>' if style=='long' else ''
    body=f'<path d="M-150,330 C-150,190 -110,140 -40,128 L40,128 C110,140 150,190 150,330Z" fill="{shirt}"/>'
    neck=f'<rect x="-22" y="50" width="44" height="90" rx="20" fill="{sk}"/>'
    head=f'<ellipse cx="0" cy="0" rx="62" ry="72" fill="{sk}"/><circle cx="-22" cy="4" r="6" fill="{NAVY}"/><circle cx="22" cy="4" r="6" fill="{NAVY}"/><path d="M-20,32 Q0,50 20,32" stroke="{NAVY}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    arms=''
    if arm=='up':
        arms=f'<path d="M100,170 C150,200 170,120 150,60" stroke="{shirt}" stroke-width="58" fill="none" stroke-linecap="round"/><circle cx="150" cy="40" r="30" fill="{sk}"/>'
    if arm=='phone':
        arms=f'<path d="M95,175 C150,220 120,120 70,110" stroke="{shirt}" stroke-width="58" fill="none" stroke-linecap="round"/><rect x="40" y="30" width="70" height="120" rx="14" fill="{NAVY}" transform="rotate(-12 75 90)"/><rect x="48" y="40" width="54" height="96" rx="8" fill="#9fd0ff" transform="rotate(-12 75 90)"/><circle cx="70" cy="112" r="26" fill="{sk}"/>'
    return f'<g transform="{t}">{back}{body}{arms}{neck}{head}{hairp}</g>'
def laptop(x,y,s=1,screen='#cfe0ff',content=''):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)"><rect x="-190" y="-230" width="380" height="240" rx="18" fill="{NAVY}"/>
<rect x="-172" y="-212" width="344" height="204" rx="8" fill="{screen}"/>{content}<path d="M-240,10 L240,10 L210,40 L-210,40Z" fill="#c4cfe3"/></g>'''
def desk(y,c='#ffffff'):
    return f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{c}"/><rect x="0" y="{y}" width="{W}" height="14" fill="#cfdcf2"/>'
def bubble(x,y,w,h,text,c=WHITE,tc=NAVY,fs=40,tail='left'):
    tx=x+40 if tail=='left' else x+w-40
    return f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2 if h<120 else 30}" fill="{c}"/>
<path d="M{tx-18},{y+h-2} L{tx-30 if tail=='left' else tx+30},{y+h+34} L{tx+18},{y+h-2}Z" fill="{c}"/></g>
<text x="{x+w/2}" y="{y+h/2+fs*0.36}" font-family="Inter Display" font-weight="800" font-size="{fs}" fill="{tc}" text-anchor="middle">{text}</text>'''
def check(x,y,r=46,c=GRN):
    return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/></g><path d="M{x-r*0.42},{y} L{x-r*0.1},{y+r*0.32} L{x+r*0.45},{y-r*0.32}" stroke="#fff" stroke-width="{r*0.22}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def sparkle(x,y,s=1,c=YEL):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,-30 C4,-6 6,-4 30,0 C6,4 4,6 0,30 C-4,6 -6,4 -30,0 C-6,-4 -4,-6 0,-30Z" fill="{c}"/>'
def card(x,y,w,h,c=WHITE,r=26):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" filter="url(#sh)"/>'
def lines(x,y,w,n,c='#c9d6ee',gap=34,h=16):
    return ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w*(1 if i%3!=2 else 0.6)}" height="{h}" rx="8" fill="{c}"/>' for i in range(n))

S={}
# 1 re:Invent / Greenlight: regras para agentes
S['reinvent']=bg('#e3ecff','#f4f0ff')+desk(800)+person(520,370,1,skin=1,hair=2,shirt=NAVY,style='short')+laptop(520,795,1.05,content=
 f'<rect x="-150" y="-190" width="300" height="160" rx="10" fill="#fff"/>'+lines(-125,-165,200,4))+ \
 card(860,150,470,520)+f'<text x="900" y="225" font-family="Inter Display" font-weight="800" font-size="34" fill="{BLUE}">REGRAS DO AGENTE</text>'+ \
 ''.join(check(925,300+i*115,30)+f'<rect x="975" y="{285+i*115}" width="{300-i*50}" height="28" rx="14" fill="#d6e2f7"/>' for i in range(3))+ \
 f'<g transform="translate(1290,640)" filter="url(#sh)"><path d="M0,-110 L95,-70 L95,20 C95,85 40,120 0,140 C-40,120 -95,85 -95,20 L-95,-70Z" fill="{BLUE}"/></g>'+ \
 f'<path d="M1250,650 L1280,682 L1335,620" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'+sparkle(800,140,1.2)+sparkle(1400,420,0.8,BLUE)
# 2 agente de compras
S['compras']=bg('#fff3e0','#e8efff')+person(560,330,1.15,skin=0,hair=3,shirt='#7b5cff',style='long',arm='phone')+ \
 bubble(860,180,440,110,'Achei 3 opções!',fs=44)+card(860,360,440,300)+ \
 f'<g transform="translate(940,430)"><path d="M0,0 L30,0 L60,130 L200,130 L230,40 L45,40" stroke="{NAVY}" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="75" cy="170" r="18" fill="{NAVY}"/><circle cx="185" cy="170" r="18" fill="{NAVY}"/></g>'+ \
 f'<g filter="url(#sh)"><rect x="1050" y="560" width="220" height="72" rx="36" fill="{GRN}"/></g><text x="1160" y="607" font-family="Inter Display" font-weight="800" font-size="34" fill="#fff" text-anchor="middle">Aprovar</text>'+sparkle(1360,320,1)+sparkle(800,620,0.7,BLUE)
# 3 escolas
board=f'<g filter="url(#sh)"><rect x="180" y="250" width="560" height="320" rx="20" fill="#1f6b4f"/></g><rect x="200" y="270" width="520" height="280" rx="12" fill="#2a8463"/>'+ \
 f'<text x="240" y="370" font-family="Inter Display" font-weight="800" font-size="64" fill="#fff">A B C</text><text x="240" y="470" font-family="Inter Display" font-weight="700" font-size="54" fill="#d8fbe9">2 + 3 = 5</text>'+sparkle(660,330,1,YEL)
S['escolas']=bg('#e6f6ff','#fff7e6')+board+person(930,300,1.05,skin=2,hair=2,shirt='#ff7a59',style='curly',arm='up')+desk(760,'#f7efe2')+ \
 person(330,640,0.72,skin=0,hair=3,shirt=BLUE,style='short')+person(640,650,0.72,skin=4,hair=0,shirt=GRN,style='long')+ \
 f'<g filter="url(#sh)"><rect x="250" y="730" width="170" height="115" rx="14" fill="{NAVY}"/><rect x="560" y="740" width="170" height="115" rx="14" fill="{NAVY}"/></g><rect x="262" y="742" width="146" height="91" rx="8" fill="#9fd0ff"/><rect x="572" y="752" width="146" height="91" rx="8" fill="#ffd98a"/>'+ \
 f'<g filter="url(#sh)"><rect x="1150" y="560" width="230" height="300" rx="16" fill="#fff"/></g>'+lines(1180,600,170,6)+bubble(1110,360,320,100,'Que legal!',fs=40)
# 4 museu
def frame(x,y,w,h,inner):
    return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#c9a25b"/></g><rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" fill="#fff"/>{inner}'
S['museu']=bg('#f6efe6','#efe9ff')+f'<rect x="0" y="830" width="{W}" height="170" fill="#d9c7ae"/>'+ \
 frame(120,250,360,300,f'<circle cx="300" cy="410" r="90" fill="{YEL}"/><path d="M136,534 L250,410 L330,490 L390,440 L464,534Z" fill="{GRN}"/>')+ \
 frame(560,90,300,380,f'<rect x="600" y="140" width="220" height="280" fill="{LIL}"/><circle cx="710" cy="250" r="70" fill="{PINK}"/><rect x="640" y="330" width="140" height="60" rx="30" fill="{BLUE}"/>')+ \
 frame(940,160,420,280,f'<path d="M956,424 C1050,300 1150,380 1344,250 L1344,424Z" fill="{BLUE}"/><circle cx="1260" cy="230" r="40" fill="#ff7a59"/>')+ \
 bubble(1090,455,340,96,'Me pergunte!',fs=40,tail='right')+ \
 person(520,600,1.05,skin=3,hair=0,shirt='#ff7a59',style='bun',arm='phone',flip=False)+person(1000,640,0.95,skin=2,hair=2,shirt=NAVY,style='short')
# 5 gastos dobraram
bars=''.join(f'<g filter="url(#sh)"><rect x="{820+i*120}" y="{760-hh}" width="86" height="{hh}" rx="14" fill="{c}"/></g>' for i,(hh,c) in enumerate([(160,'#b9cdf5'),(250,'#8fb1f2'),(380,'#5b8ef0'),(560,BLUE)]))
S['gastos']=bg('#e7f0ff','#eafaf1')+desk(780)+bars+ \
 f'<path d="M800,560 C950,520 1060,400 1250,170" stroke="{GRN}" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M1205,165 L1262,152 L1258,212" stroke="{GRN}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'+ \
 person(330,380,1,skin=1,hair=0,shirt=NAVY,style='long')+person(590,420,0.95,skin=0,hair=1,shirt=GRN,style='short',arm='up')+ \
 laptop(450,790,0.9,content='<rect x="-150" y="-190" width="300" height="160" rx="10" fill="#fff"/>'+''.join(f'<rect x="{-120+i*60}" y="{-60-hh}" width="36" height="{hh}" rx="6" fill="#5b8ef0"/>' for i,hh in enumerate([30,55,80,110])))+ \
 bubble(1180,560,220,96,'+176%',c=GRN,tc='#fff',fs=46,tail='right')+sparkle(1350,120,1.1)
# 6 Eddie: atendimento por telefone com IA
wave=''.join(f'<path d="M{1010+i*40},{430-20*i} Q{1060+i*45},{500} {1010+i*40},{570+20*i}" stroke="{BLUE}" stroke-width="12" fill="none" stroke-linecap="round" opacity="{1-i*0.25}"/>' for i in range(3))
S['eddie']=bg('#e6f3ff','#fff0f3')+person(560,360,1.1,skin=4,hair=2,shirt=BLUE,style='bun')+ \
 f'<path d="M490,330 C490,230 630,230 630,330" stroke="{NAVY}" stroke-width="16" fill="none"/><rect x="470" y="315" width="36" height="66" rx="16" fill="{NAVY}"/><rect x="614" y="315" width="36" height="66" rx="16" fill="{NAVY}"/><path d="M632,375 Q640,430 590,440" stroke="{NAVY}" stroke-width="8" fill="none"/><circle cx="584" cy="441" r="10" fill="{NAVY}"/>'+ \
 f'<g filter="url(#sh)"><rect x="860" y="330" width="170" height="320" rx="30" fill="{NAVY}"/></g><rect x="874" y="350" width="142" height="280" rx="20" fill="#9fd0ff"/><circle cx="945" cy="470" r="40" fill="{GRN}"/><path d="M928,455 C928,490 960,500 965,488" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>'+wave+ \
 bubble(860,150,330,100,'Olá! 👋'.replace(' 👋',''),fs=48)+bubble(1150,640,260,90,'Resolvido',c=GRN,tc='#fff',fs=36,tail='right')+sparkle(1370,200,1)+desk(860,'#ffffff')
# 7 Ceia Lumi: IA que fala português
S['lumi']=bg('#e9f9ef','#fff8dc')+desk(800)+person(420,380,1,skin=2,hair=0,shirt=GRN,style='curly')+ \
 laptop(420,800,1,content='<rect x="-150" y="-190" width="300" height="160" rx="10" fill="#fff"/>'+''.join(f'<rect x="-125" y="{-165+i*34}" width="{[230,180,210,120][i]}" height="16" rx="8" fill="{["#2fbf71","#ffc94d","#1668f0","#c9d6ee"][i]}"/>' for i in range(4)))+ \
 bubble(760,130,420,110,'Olá, tudo bem?',fs=46)+bubble(880,300,520,110,'Oi! Como posso ajudar?',c=BLUE,tc='#fff',fs=42,tail='right')+ \
 bubble(760,470,360,110,'Bora começar!',c=YEL,fs=44)+sparkle(1300,560,1.1,GRN)+sparkle(700,320,0.8)
# 8 IA mais barata
coins=''.join(f'<g filter="url(#sh)"><ellipse cx="1080" cy="{720-i*36}" rx="110" ry="34" fill="#f2b632"/></g><ellipse cx="1080" cy="{712-i*36}" rx="110" ry="34" fill="{YEL}"/>' for i in range(6))
S['ifood']=bg('#fff4e6','#e8f0ff')+desk(780)+coins+ \
 f'<path d="M820,180 C900,240 960,380 1050,410 C1140,440 1200,470 1300,560" stroke="#ff6b5b" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M1250,560 L1306,566 L1296,510" stroke="#ff6b5b" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'+ \
 person(430,380,1.05,skin=0,hair=1,shirt='#ff7a59',style='long',arm='up')+laptop(430,800,0.95,content='<rect x="-150" y="-190" width="300" height="160" rx="10" fill="#fff"/>'+lines(-125,-165,220,4))+ \
 bubble(1180,180,240,100,'−86%',c=GRN,tc='#fff',fs=52,tail='right')+sparkle(800,560,0.9,BLUE)
# 9 criadores usam IA
S['criadores']=bg('#f3ecff','#e6f6ff')+ \
 f'<circle cx="1000" cy="380" r="200" fill="none" stroke="#fff" stroke-width="34" filter="url(#sh)"/><line x1="1000" y1="580" x2="1000" y2="900" stroke="{NAVY}" stroke-width="14"/>'+ \
 person(1000,370,1,skin=1,hair=2,shirt='#7b5cff',style='long',arm='up')+ \
 f'<g transform="translate(420,520)" filter="url(#sh)"><rect x="-150" y="-95" width="300" height="190" rx="28" fill="{NAVY}"/><circle cx="0" cy="0" r="62" fill="#2d3e68"/><circle cx="0" cy="0" r="36" fill="#7fb2ff"/><rect x="70" y="-130" width="70" height="40" rx="10" fill="{NAVY}"/></g>'+ \
 f'<line x1="420" y1="615" x2="330" y2="900" stroke="{NAVY}" stroke-width="12"/><line x1="420" y1="615" x2="510" y2="900" stroke="{NAVY}" stroke-width="12"/><line x1="420" y1="615" x2="420" y2="900" stroke="{NAVY}" stroke-width="12"/>'+ \
 f'<g filter="url(#sh)"><rect x="1220" y="560" width="200" height="140" rx="30" fill="#ff4d6d"/></g><path d="M1300,595 L1360,630 L1300,665Z" fill="#fff"/>'+ \
 card(560,600,300,190)+f'<path d="M590,760 L670,670 L730,730 L770,690 L830,760Z" fill="{GRN}"/><circle cx="790" cy="650" r="24" fill="{YEL}"/>'+ \
 sparkle(560,180,1.3)+sparkle(1350,320,1,BLUE)+sparkle(700,760,0.8,PINK)

def render(nm):
    os.makedirs('px',exist_ok=True)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{S[nm]}</svg>'
    open(f'/tmp/{nm}.svg','w').write(svg)
    subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),'-o',f'/tmp/{nm}.png',f'/tmp/{nm}.svg'],check=True)
    from PIL import Image
    Image.open(f'/tmp/{nm}.png').convert('RGB').save(f'px/{nm}.jpg',quality=93)
if __name__=='__main__':
    for nm in S: render(nm)
