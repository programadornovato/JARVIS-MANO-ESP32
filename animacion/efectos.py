# Efectos de sonido comunes (sin voz ni musica). Los usa sonidos.py
import numpy as np, wave, sys, os
SR=48000
def T(d):return np.arange(int(SR*d))/SR
class S:
    def __init__(s,n,d=8): s.N=SR*d;s.o=np.zeros((s.N,2)); s.r=np.random.default_rng(n)
    def put(s,x,t,g=1,p=0):
        i=int(t*SR);x=x[:s.N-i];p=(np.asarray(p)+1)*np.pi/4;p=p[:len(x)] if p.ndim else p
        s.o[i:i+len(x),0]+=x*g*np.cos(p);s.o[i:i+len(x),1]+=x*g*np.sin(p)
    def band(s,n,lo,hi):
        f=np.fft.rfft(s.r.standard_normal(n));q=np.fft.rfftfreq(n,1/SR)
        f*=np.exp(-(np.maximum(0,lo-q)/(lo*.2))**2-(np.maximum(0,q-hi)/(hi*.2))**2);x=np.fft.irfft(f,n);return x/np.abs(x).max()
    def tono(s,t,f0,f1,d,g,p=0): s.put(fade(np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(T(d)/d))/SR),min(.02,d/4),min(.06,d/2)),t,g,p)
    def camp(s,t,f,d=1.1,g=.25,p=0,k=4):
        x=T(d);s.put(fade(sum(a*np.sin(2*np.pi*f*m*x)*np.exp(-x*z) for m,a,z in((1,1,k),(2,.35,2*k),(3.01,.15,3*k))),.002,.05),t,g,p)
    def aire(s,t,d,g,p0=0,p1=0):
        n=int(d*SR);u=np.linspace(0,1,n);s.put(fade(sum(s.band(n,*r)*np.exp(-((u-c)/.2)**2) for r,c in(((300,900),.25),((900,2500),.5),((2000,6000),.75))),.05,.08),t,g,np.linspace(p0,p1,n))
    def pop(s,t,p=0,f=420,g=.3): x=T(.13);s.put(fade(np.sin(2*np.pi*(f*x+f*2.2*x*x*4))*np.exp(-x*26),.002,.02),t,g,p)
    def golpe(s,t,g=.6,p=0):
        x=T(.4);s.put(fade(np.sin(2*np.pi*(55*x+45*(1-np.exp(-x*28))/28))*np.exp(-x*9)+.35*s.band(len(x),200,2000)*np.exp(-x*45),.001,.05),t,g,p)
    def clic(s,t,g=.4,p=0): x=T(.05);s.put(fade(s.band(len(x),1500,7000)*np.exp(-x*110)+.5*np.sin(2*np.pi*900*x)*np.exp(-x*80),.0008,.01),t,g,p)
    def tecla(s,t,p=.5): x=T(.05);s.put(fade(s.band(len(x),900,5000)*np.exp(-x*120),.0008,.01),t,.3,p)
    def aviso(s,t,p=.5): s.camp(t,1318.5,1.2,.28,p);s.camp(t+.13,1975.5,1.4,.28,p);x=T(.4);s.put(fade(np.tanh(2*np.sin(2*np.pi*165*x)),.02,.05),t+.08,.09,p)
    def ping(s,t,p=0,g=.13): s.camp(t,1500,.5,g,p,9);s.camp(t+.16,1500,.4,g*.35,p,11)
    def ruido(s,t,d,lo,hi,g,p=0,a=.1,b=.4): s.put(fade(s.band(int(SR*d),lo,hi),a,b),t,g,p)
    def gota(s,t,p=0,g=.35): s.tono(t,600,1700,.07,g,p);s.camp(t+.05,1250,.35,g*.35,p,12)
    def burbujas(s,t,d,c,g=.1,p=0):
        for u in np.sort(s.r.uniform(t,t+d,c)): f=s.r.uniform(350,900);s.tono(u,f,f*1.8,s.r.uniform(.04,.08),g*s.r.uniform(.4,1),p)
    def bien(s,t,g=.18,p=0):
        for i,f in enumerate((784,987.8,1174.7,1568)): s.camp(t+.08*i,f,1.2,g,p)
def fade(x,a=.004,b=.01):
    a,b=max(1,int(a*SR)),max(1,int(b*SR));x=x.copy();x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b);return x
def abre(s,t,p=0,g=1):          # puerta que se abre: picaporte, rechinido suave y aire
    s.clic(t,.5*g,p);s.clic(t+.07,.35*g,p);x=T(.75);f=170+70*np.sin(np.pi*x/.75)+9*np.sin(2*np.pi*13*x)
    s.put(fade(np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*24*x)),.06,.2),t+.1,.045*g,p);s.aire(t+.1,.8,.24*g,p,p)
def luz(s,t,p=0): s.clic(t,.55,p);s.camp(t+.02,1760,.8,.13,p,6);s.camp(t+.1,2349,.8,.1,p,6)
def asis(s,t,p=0): s.camp(t,880,.5,.16,p,8);s.camp(t+.12,1318.5,.7,.16,p,7)
def habla(s,t,d,p=0):            # barritas de voz (sin voz real)
    for u in np.arange(t,t+d,.115): f=s.r.uniform(380,620);s.tono(u,f,f*1.15,.08,.05,p)
def viaje(s,t,d,p0,p1): s.tono(t,500,1500,d,.08,np.linspace(p0,p1,int(SR*d)))
def guardar(ruta,hacer,seg,semilla):
    s=S(semilla,seg);hacer(s);o=s.o;o[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None];o*=.8/max(1e-9,np.abs(o).max())
    w=wave.open(ruta,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
