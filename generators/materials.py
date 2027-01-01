"""WingMates · original generator · CC BY-NC 4.0
https://creativecommons.org/licenses/by-nc/4.0/
Generate seamless material maps in a fresh output directory.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
N=2048
def fft(seed,beta,ax=1.,ay=1.,lo=0,hi=1e9):
    r=np.random.RandomState(seed);f=np.fft.fftfreq(N)*N;X,Y=np.meshgrid(f/ax,f/ay);k=np.hypot(X,Y);k[0,0]=1
    a=k**(-beta/2)*(k>lo)*(k<hi);a[0,0]=0;n=np.fft.ifft2(np.fft.fft2(r.normal(size=(N,N)))*a).real;return ((n-n.mean())/n.std()).astype(np.float32)
def S(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def normal(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2)[...,None];return n
def save(name,c,h,r,ns):
    Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype('uint8')).save(f'{dest}/{name}_BaseColor.jpg',quality=93)
    Image.fromarray(((normal(h,ns)*.5+.5)*255).round().astype('uint8')).save(f'{dest}/{name}_Normal.jpg',quality=95)
    Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).save(f'{dest}/{name}_Roughness.jpg',quality=92)
mix=lambda a,b,t:np.asarray(a)*(1-t[...,None])+np.asarray(b)*t[...,None]
def voro(seed,n):
    from scipy.spatial import cKDTree
    r=np.random.RandomState(seed);p=r.rand(n,2)*N;P=np.vstack([p+[i*N,j*N] for i in (-1,0,1) for j in (-1,0,1)]);g=np.stack(np.meshgrid(np.arange(N),np.arange(N)),-1).reshape(-1,2)
    d,_=cKDTree(P).query(g,2,workers=-1);return (d[:,1]-d[:,0]).reshape(N,N).astype(np.float32)
def warp(a,amt,seed):
    u=gaussian_filter(fft(seed,2.6),2)*amt;v=gaussian_filter(fft(seed+1,2.6),2)*amt;y,x=np.mgrid[0:N,0:N];return map_coordinates(a,[(y+u)%N,(x+v)%N],order=1,mode='wrap')
def stone():
    big=fft(1,3.4);mid=fft(2,2.4);fine=fft(3,1.1,lo=60);bed=fft(4,2.6,ax=.18,ay=1.);grain=fft(5,.3,lo=260)
    pits=S(1.25,2.3,fft(6,1.5,lo=25,hi=420));chis=fft(7,1.4,lo=24,hi=170)
    h=.55*mid+.35*bed+.16*fine-1.5*pits+.10*grain+.12*chis
    c=mix([.335,.285,.222],[.245,.225,.198],S(-1.1,1.2,big+.35*mid));c=mix(c,np.array([.44,.385,.30]),S(.5,2.2,bed+.4*fine)*.55);c=mix(c,np.array([.10,.09,.08]),pits*.62)
    c*=(1+.10*fine+.085*grain)[...,None]
    li=S(1.15,1.75,fft(8,2.0,lo=3)+.35*fine);c=mix(c,np.array([.40,.405,.345]),li*.55);oc=S(1.75,2.25,fft(9,2.0,lo=5)+.3*fine);c=mix(c,np.array([.42,.27,.075]),oc*.5)
    dirt=S(.2,2.,fft(10,2.8));c*=(1-.26*dirt)[...,None];save('Stone',c,h,.86+.05*fine-.06*S(0,2,bed),1.15)
def slate():
    big=fft(21,3.);lay=fft(22,2.3,ax=1.,ay=.28);fine=fft(23,1.2,lo=70);fl=S(.6,.75,fft(24,2.4,lo=4)+.25*fine)
    h=.6*lay+.18*fine+1.1*fl;c=mix([.083,.092,.104],[.125,.128,.130],S(-1.2,1.4,big+.4*lay));c*=(1+.12*fine+.10*fl)[...,None]
    li=S(1.45,1.9,fft(25,1.9,lo=6)+.3*fine);c=mix(c,np.array([.33,.34,.27]),li*.62);save('Slate',c,h,.60+.07*fine+.2*li,.95)
def plaster():
    big=fft(31,3.4);mid=fft(32,2.7,lo=3);fine=fft(33,1.2,lo=90);tr=fft(34,2.5,ax=1.7,ay=.6,lo=5,hi=90)
    e=warp(voro(35,46),26,36);m=S(.1,1.1,fft(37,2.6));cr=(1-S(.5,3.2,e))*m;h=.5*mid+.55*tr+.16*fine-2.6*cr
    c=mix([.60,.535,.425],[.505,.43,.325],S(-1.2,1.5,big));c*=(1+.045*mid+.045*fine)[...,None];c=mix(c,np.array([.13,.105,.08]),cr*.75)
    st=S(.7,2.2,fft(38,2.6,ax=.35,ay=2.2));c=mix(c,np.array([.33,.265,.185]),st*.42);save('Plaster',c,h,.90+.03*fine,.55)
def oak():
    y,x=np.mgrid[0:N,0:N].astype(np.float32)
    g1=fft(41,1.7,ax=.05,ay=1.6);g2=fft(42,1.1,ax=.03,ay=1.5,lo=20);wav=fft(43,3.2,ax=.6,ay=1.)
    ring=np.sin((y/N*2*np.pi*22)+2.3*wav+.8*fft(44,2.6,ax=.12,ay=1.));chk=S(1.55,2.35,fft(45,1.5,ax=.022,ay=1.3,lo=6));fine=fft(46,.8,ax=.12,ay=1.,lo=150)
    h=.42*g1+.2*g2+.30*ring+.10*fine-2.5*chk
    c=mix([.175,.115,.066],[.105,.071,.044],S(-1,1,ring+.5*g1));sil=S(-.3,1.6,fft(47,2.7,ax=.45,ay=1.));c=mix(c,np.array([.205,.182,.150]),sil*.52)
    c*=(1+.15*g2+.08*fine)[...,None];c=mix(c,np.array([.016,.012,.009]),chk*.86);save('Oak',c,h,.80+.06*g2-.05*S(0,1,ring),1.0)
def rock():
    big=fft(71,3.2);bed=fft(72,2.5,ax=.16,ay=1.);mid=fft(73,2.2,lo=5);fine=fft(74,1.1,lo=70);ck=np.minimum(warp(voro(75,170),18,81),warp(voro(76,50),40,83)*1.3);cr=1-S(.3,4.5,ck)
    h=.7*bed+.6*mid+.18*fine-1.9*cr;c=mix([.225,.208,.190],[.150,.146,.145],S(-1.1,1.2,big+.5*bed));c=mix(c,np.array([.30,.262,.205]),S(.6,2.,bed+.4*mid)*.5);c*=(1+.13*fine+.10*mid)[...,None];c=mix(c,np.array([.045,.042,.040]),cr*.7)
    li=S(1.05,1.7,fft(77,2.,lo=4)+.35*fine);c=mix(c,np.array([.33,.335,.27]),li*.5);mo=S(1.5,2.2,fft(78,2.5,lo=2)+.3*fine);c=mix(c,np.array([.085,.105,.040]),mo*.7);save('Rock',c,h,.88+.04*fine,1.0)
def iron():
    a=fft(51,2.2);f=fft(52,1.,lo=80);ru=S(.4,1.5,a+.3*f);c=mix([.045,.044,.045],[.135,.062,.028],ru);c*=(1+.14*f)[...,None];save('Iron',c,.4*a+.2*f,.52+.33*ru,.8)
def ground():
    a=fft(61,2.8);m=fft(62,2.,lo=8);f=fft(63,.9,lo=90);peb=voro(64,2600);p=S(2.5,10,peb);h=.7*m+.9*p+.2*f
    c=mix([.115,.085,.058],[.175,.138,.098],S(-1.2,1.3,a+.4*m));c*=(1+.14*f)[...,None]*(.72+.36*p)[...,None];mo=S(.75,1.7,fft(65,2.4,lo=3)+.3*f);c=mix(c,np.array([.070,.092,.030]),mo*.75);save('Earth',c,h,.93+.02*f,.8)

if __name__ == '__main__':
    import argparse
    from pathlib import Path
    jobs = dict(stone=stone, slate=slate, plaster=plaster, oak=oak, rock=rock, iron=iron, earth=ground)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("material", choices=[*jobs, "all"])
    args = parser.parse_args()
    dest = args.folder
    dest.mkdir(parents=True, exist_ok=False)
    for name in jobs if args.material == "all" else [args.material]:
        jobs[name]()
