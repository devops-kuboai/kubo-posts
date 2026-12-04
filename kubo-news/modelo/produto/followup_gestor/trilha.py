import numpy as np,wave
from scipy.signal import lfilter
SR=44100;dur=28.0;N=int(SR*dur);t=np.arange(N)/SR;mix=np.zeros((N,2))
BPM=120;beat=60/BPM;T0=8.3  # virada
def add(sig,start,pan=0.5,g=1.0):
    i=int(start*SR);j=min(N,i+len(sig))
    if i>=N or j<=i:return
    s=sig[:j-i]*g;mix[i:j,0]+=s*(1-pan)*1.41;mix[i:j,1]+=s*pan*1.41
def env(n,a=.005,r=.2):x=np.arange(n)/SR;return np.minimum(1,x/a)*np.exp(-x/r)
def lp(x,a):return lfilter([a],[1,a-1],x)
def saw(f,n,det=0):
    x=np.arange(n)/SR;o=0
    for d in(-det,0,det):o=o+2*((x*f*(1+d))%1)-1
    return o/3
mtof=lambda m:440*2**((m-69)/12)
def kick(g=1):n=int(.35*SR);x=np.arange(n)/SR;f=45+120*np.exp(-x*35);return np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*7))*g
rng=np.random.default_rng(3)
def hat(op=False):n=int((.18 if op else .05)*SR);w=np.diff(np.concatenate([[0],rng.standard_normal(n)]));return w*env(n,.001,.06 if op else .015)*.35
def clap():n=int(.25*SR);w=rng.standard_normal(n);w=np.convolve(w,np.ones(6)/6,'same')-np.convolve(w,np.ones(60)/60,'same');return w*env(n,.002,.07)*.6
def pad(ch,n,a=.05):
    p=sum(saw(mtof(m),n,.004) for m in ch)/len(ch);p=lp(p,a);x=np.arange(n)
    return p*np.minimum(1,x/(.3*SR))*np.minimum(1,(n-x)/(.2*SR))
# ---- parte A: tensao (0-8.3)
add(pad([45,52,57,60],int(T0*SR),.03),0,.35,.30);add(pad([45,52,57,60],int(T0*SR),.03),.015,.65,.30)
for k in range(int(T0/beat)):  # pulso grave tipo coracao
    st=k*beat
    if st<T0-.2:add(kick(.45),st,.5);add(kick(.25),st+.22,.5)
    add(hat(),st+beat/2,.7,.5)
def ring(st,d=.9):  # toque de telefone
    n=int(d*SR);x=np.arange(n)/SR;s=(np.sin(2*np.pi*440*x)+np.sin(2*np.pi*480*x))*.5
    s*=((x*20)%1<.5)*1.0;s*=np.minimum(1,x/.01)*np.minimum(1,(d-x)/.05);add(lp(s,.4),st,.5,.10)
ring(.4);ring(1.75);ring(2.95,.6)
n=int(1.0*SR);x=np.arange(n)/SR;ris=(lp(rng.standard_normal(n),.03)*(1-(x/1.0)**2)+lp(rng.standard_normal(n),.35)*(x/1.0)**2)*(x/1.0)**2;add(ris,T0-1.0,.5,.9)
n=int(1.5*SR);imp=lp(rng.standard_normal(n),.05)*env(n,.001,.4);add(imp,T0,.5,.8);add(kick(1.2),T0,.5)
# ---- parte B: solucao (8.3-28), C G Am F
prog=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]];bass=[48,43,45,41]
bar=4*beat;nb=int((dur-T0)/bar)+1
side=np.ones(N)
for b in range(nb):
    st0=T0+b*bar;ch=prog[b%4]
    p=pad(ch,int(bar*SR),.07);add(p,st0,.35,.2);add(p,st0+.012,.65,.2)
    for k in range(4):
        st=st0+k*beat
        full=st>=10.2
        add(kick(.9 if full else .5),st,.5)
        i=int(st*SR);j=min(N,i+int(.25*SR))
        if i<N:side[i:j]=np.minimum(side[i:j],.3+.7*np.linspace(0,1,j-i)**.6)
        if full:add(hat(True),st+beat/2,.6,.5);[add(hat(),st+beat/4*q,.4,.3) for q in(1,3)]
        if full and k in(1,3):add(clap(),st,.5,.5)
        for h in (1,3):
            if st>=10.2:
                s0=st+h*beat/4;n=int(beat/4*.9*SR);add(lp(saw(mtof(bass[b%4]),n),.12)*env(n,.003,.15),s0,.5,.45)
    if st0>=12.3:
        notas=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+24]
        for k in range(16):
            st=st0+k*beat/4;n=int(beat/4*SR);x=np.arange(n)/SR;f=mtof(notas[k%4])
            s=np.sign(np.sin(2*np.pi*f*x))*.5+np.sin(2*np.pi*f*x)*.5;add(lp(s,.25)*env(n,.002,.06),st,.3+.4*(k%2),.12)
mix*=(.55+.45*side)[:,None]
fi=np.minimum(1,t/.3);fo=np.minimum(1,(dur-t)/2.2);mix*=(fi*fo)[:,None]
d=int(beat*.75*SR);mix[d:]+=mix[:-d][:,::-1]*.15
mix=np.tanh(mix*1.3);mix/=np.max(np.abs(mix))*1.12
w=wave.open('trilha.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes());w.close();print('ok')
