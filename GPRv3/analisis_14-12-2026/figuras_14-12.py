import sys,glob,os
SW=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','software')
sys.dont_write_bytecode=True
sys.path.insert(0,SW)
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import config as cfg
from fuentes import leer_grabacion
from modelo import Radar
from proceso import cargar_curva
OUT=os.path.dirname(os.path.abspath(__file__))
FILES=sorted(glob.glob(cfg.DATOS+'/*.gpr3'))
def cargar(f,ret=0.0):
    ev=leer_grabacion(f); r=Radar(cargar_curva()); r.retardo=ret; r.n_rampas=2; r.ventana=1e9; r.en_metros=True
    r.alimentar(ev); return ev,r
import math, scipy.fft as sfft
from scipy.interpolate import CubicSpline
from proceso import Procesador
class PC(Procesador):
    """igual a Procesador.procesar pero guarda el espectro complejo"""
    def procesar(self, muestras, rampas):
        E=np.empty((len(rampas),self.k),np.float32); Z=np.empty((len(rampas),self.k),np.complex64)
        if not rampas: return E
        a=np.array([r.a for r in rampas]); L=np.array([r.b-r.a for r in rampas]); up=np.array([r.sube for r in rampas])
        m=cfg.MARGEN_MUESTRAS; i0=int(math.floor(a.min()))-m; i1=int(math.ceil((a+L).max()))+m+1
        sp=CubicSpline(np.arange(i1-i0),muestras.tramo(i0,i1)); ps=np.array([self.afinado(x) for x in L])
        for p,s in {(int(p),bool(s)) for p,s in zip(ps,up)}:
            sel=np.flatnonzero((ps==p)&(up==s)); u,w,n=self.grilla(p,s); fr=u if s else 1-u
            Y=sp(a[sel,None]-i0+fr[None,:]*L[sel,None]); Y-=Y.mean(1,keepdims=True); Y*=w
            Z[sel]=sfft.rfft(Y,n=n,axis=1,workers=-1)[:,:self.k]
        self.Zs.append(Z); return np.abs(Z)**2
import modelo
modelo.Procesador=PC; PC.Zs=[]
def coh(f,ret=0.0):
    PC.Zs=[]; ev,r=cargar(f,ret); Z=np.concatenate(PC.Zs); n=r.n_perf
    assert len(Z)==n
    return r.tp[:n]-ev.muestras[0][0]/ev.info['sps'],r.sube[:n].copy(),Z,r.proc.eje_m
def pk(p,d,a,b):
    i0,i1=np.searchsorted(d,[a,b]); i=i0+int(np.argmax(p[i0:i1])); 
    y=np.log(p[i-1:i+2]+1e-30); q=y[0]-2*y[1]+y[2]; o=.5*(y[0]-y[2])/q if q<0 else 0
    return d[i]+o*(d[1]-d[0]),10*np.log10(p[i])
# ---------- figuras de la jornada 14-12-2026 ----------
OFF=2.08                       # m: crudo - real, de la captura 18:59:10
g=lambda s:[f for f in FILES if s in f][0]
plt.rcParams.update({'font.size':13,'axes.titlesize':14,'savefig.dpi':170})
dB=lambda x:10*np.log10(x+1e-9)
def fondo(nm,a,b):
    t,up,Z,d=coh(g(nm)); return {k:Z[(up==k)&(t>=a)&(t<b)].mean(0) for k in (True,False)}
def resta(Z,up,f): return Z-np.where(up[:,None],f[True],f[False])
def pares(P): n=len(P)//2*2; return (P[:n:2]+P[1:n:2])/2     # subida+bajada
def prom(Z,up,s): return sum(np.abs(Z[s&(up==k)].mean(0))**2 for k in (True,False))/2
V=fondo('19-01-11',30,33.5)
d=coh(g('18-59-07'))[3]; r=d-OFF; vis=(r>=0)&(r<=4)
def radarg(a,Z,t,vmin,vmax):
    m=pares(np.abs(Z)**2)[:,vis]
    im=a.imshow(dB(m),aspect='auto',cmap='inferno',vmin=vmin,vmax=vmax,extent=(r[vis][0],r[vis][-1],t[-1],0),interpolation='nearest')
    a.set_xlabel('Distancia calibrada [m]'); a.set_ylabel('Tiempo [s]'); return im
# 1 calibracion
t,up,Z,_=coh(g('18-59-10')); fig,(a,b)=plt.subplots(1,2,figsize=(15,6.5))
im=radarg(a,Z,t,85,125); fig.colorbar(im,ax=a,label='dB (cuentas² ADC)'); a.set_title('Placa metálica en 5 posiciones (18:59:10)')
seg=[(4,6.5),(9,14.5),(18,22),(25,29.5),(32,38.5)]; real=np.array([.7,1,1.2,1.5,2]); cr=np.array([pk(prom(Z,up,(t>=x)&(t<y)),d,2,5)[0] for x,y in seg])
for R in real: a.axvline(R,color='c',ls=':',lw=1)
p=np.polyfit(real,cr,1); off=(cr-real).mean(); res=(cr-real-off)*100
b.plot(real,cr,'o',ms=10,label='medido'); x=np.array([.5,2.2]); b.plot(x,np.polyval(p,x),label=f'ajuste: pendiente {p[0]:.3f}'); b.plot(x,x+off,'--',label=f'pendiente 1, offset {off:.2f} m')
b.set_xlabel('Distancia real (marcas) [m]'); b.set_ylabel('Distancia cruda del radar [m]'); b.legend(); b.grid(alpha=.3); b.set_title(f'Calibración: error máx. {abs(res).max():.1f} cm'); fig.tight_layout(); fig.savefig(OUT+'/1_calibracion.png'); print('crudo',cr.round(3),'offset',off.round(3),'pend',p[0].round(3),'res cm',res.round(1))
# 2 perfiles
fig,a=plt.subplots(figsize=(12,6)); tp,upp,Zp,_=coh(g('19-01-11')); tj,uj,Zj,_=coh(g('19-04-01'))
a.plot(r,dB(prom(Zp,upp,tp<9)),label='Placa a ~1,5 m (19:01:11)',lw=2); a.plot(r,dB(prom(resta(Zj,uj,V),uj,(tj>10)&(tj<10.9))),label='Bidón con agua a ~1,5 m (19:04:01, fondo restado)',lw=2); a.plot(r,dB(prom(Zp,upp,tp>30)),'k--',label='Sala vacía (19:01:11, final)',lw=1.3)
a.set_xlim(0,5); a.set_ylim(75,128); a.set_xlabel('Distancia calibrada [m]'); a.set_ylabel('Potencia [dB]'); a.grid(alpha=.3); a.legend(fontsize=11); a.set_title('Placa metálica, bidón con agua y sala vacía'); fig.tight_layout(); fig.savefig(OUT+'/2_perfiles.png')
# 3 captura 19:01:48 y 4 captura 19:04:01
t,up,Z,_=coh(g('19-01-48')); fig,(a,b)=plt.subplots(1,2,figsize=(15,6.5),width_ratios=[1.4,1]); F=resta(Z,up,V); radarg(a,F,t,85,125); a.set_title('Placa a ~1,5 m (19:01:48), fondo restado')
i=int(np.argmin(abs(d-3.55))); L=dB(pares(np.abs(F)**2)[:,i]); tt=pares(t); b.plot(L,tt); b.set_ylim(t[-1],0); b.set_xlim(114,126); b.set_xlabel('Nivel del eco de la placa [dB]'); b.grid(alpha=.3); b.set_title('Cae 3–4 dB en dos tramos')
for x,y in ((13,22.5),(31.2,36.5)): b.axhspan(x,y,color='tab:orange',alpha=.2)
fig.tight_layout(); fig.savefig(OUT+'/3_placa_fija_1m50.png')
fig,a=plt.subplots(figsize=(11,6.5)); im=radarg(a,resta(Zj,uj,V),tj,75,112); fig.colorbar(im,ax=a,label='dB'); a.set_title('Bidón con agua en las mismas marcas (19:04:01), fondo restado')
for R in real[:4]: a.axvline(R,color='c',ls=':',lw=1)
fig.tight_layout(); fig.savefig(OUT+'/4_bidon.png')
# 7 placa contra bidon, escalon por escalon
tc,uc,Zc,_=coh(g('18-59-10')); Fp,Fb=resta(Zc,uc,V),resta(Zj,uj,V)
sb=[(2,3.8),(5,6.3),(7.8,8.8),(10,10.9),(12.9,13.6)]
lp=[pk(prom(Fp,uc,(tc>=x)&(tc<y)),d,2.3,4.6) for x,y in seg]; lb=[pk(prom(Fb,uj,(tj>=x)&(tj<y)),d,2.3,4.6) for x,y in sb]
for R,x,y in zip(real,lp,lb): print(f'marca {R}: placa {x[0]-OFF:.2f} m {x[1]:.1f} dB | bidon {y[0]-OFF:.2f} m {y[1]:.1f} dB | dif {y[1]-x[1]:.1f}')
fig,a=plt.subplots(figsize=(10,6)); a.plot([x[0]-OFF for x in lp],[x[1] for x in lp],'o-',ms=10,lw=2,label='Placa metálica (18:59:10)'); a.plot([x[0]-OFF for x in lb],[x[1] for x in lb],'s-',ms=10,lw=2,label='Bidón con agua (19:04:01)')
for x,y in zip(lp,lb): a.annotate(f'{y[1]-x[1]:.0f} dB',(y[0]-OFF,y[1]),xytext=(0,-22),textcoords='offset points',ha='center')
a.set_ylim(90,130); a.set_xlabel('Distancia calibrada [m]'); a.set_ylabel('Nivel del eco [dB]'); a.grid(alpha=.3); a.legend(); a.set_title('Mismos escalones, menos energía'); fig.tight_layout(); fig.savefig(OUT+'/7_placa_vs_bidon.png')
print('pico cada 0,5 s (m calibrados)')
for n,T,U,F,t0,t1 in (('placa',tc,uc,Fp,28,41),('bidon',tj,uj,Fb,8,17)):
    print(n,' '.join('%.1fs:%.2f/%.0f'%(k,*(lambda q:(q[0]-OFF,q[1]))(pk(prom(F,U,abs(T-k)<=.25),d,2.3,5))) for k in np.arange(t0,t1,.5)))
# 5 pasadas del matafuegos y 6 enfoque
pas=[('19-06-55',(0,1.2),(13,15.2),7.7,None,'primera pasada, sin datos anotados'),('19-09-20',(0,1.5),(14.5,17.2),8.35,4/11.15,'4 m en 11,15 s, ~1,5 m'),('19-11-55',(0,5),(17.5,18.8),11.4,4/11.6,'4 m en 11,6 s, ~1,0 m')]
fig,ax=plt.subplots(1,3,figsize=(19,6.5)); fg,bx=plt.subplots(1,2,figsize=(14,6.5)); C0=299792458.
for a,(nm,q0,q1,t0,v,tit) in zip(ax,pas):
    t,up,Z,_=coh(g(nm)); D=np.empty_like(Z)
    for k in (True,False):
        m=up==k; z0=Z[m&(t>=q0[0])&(t<q0[1])].mean(0); z1=Z[m&(t>=q1[0])&(t<q1[1])].mean(0); f=np.clip((t[m]-q0[1])/(q1[0]-q0[1]),0,1)[:,None]; D[m]=Z[m]-((1-f)*z0+f*z1)
    P=pares(np.abs(D)**2)[:,vis]; vv=v or .35; x=(t-t0)*(vv if v else 1)
    a.imshow(dB(P).T,aspect='auto',cmap='inferno',vmin=80,vmax=116,extent=(x[0],x[-1],r[vis][-1],r[vis][0]),interpolation='nearest'); a.set_ylabel('Distancia calibrada [m]'); a.set_xlabel('Posición lateral [m]' if v else 'Tiempo desde el punto más cercano [s]')
    s=abs(t-t0)<.35; R0,lv=pk((np.abs(D[s])**2).mean(0),d,2.5,4); R0-=OFF; c=R0+.135; xs=np.linspace(-2,2,200) if v else np.linspace(-5.7,5.7,200); a.plot(xs,np.sqrt(c*c+(xs*(1 if v else vv))**2)-.135,'c--',lw=1.5); a.set_title(f'{nm.replace("-",":")} · {tit}\nmínimo medido {R0:.2f} m'); print(nm,'min',R0.round(3),'nivel',lv.round(1))
    if v:
        # retroproyeccion coherente: cada pixel (x,y) suma su hiperbola con fase
        X=np.arange(-2,2.01,.04); Y=np.arange(.4,3,.02); I=np.zeros((len(Y),len(X))); s=abs(x)<=2; xa=x[s]
        for k in (True,False):
            m=up[s]==k; Dk=D[s][m]; xk=xa[m]; n=np.arange(len(xk))
            for j,X0 in enumerate(X):
                w=abs(xk-X0)<.6*1.3; R=np.sqrt(Y[:,None]**2+(xk[w]-X0)**2)+OFF; q=R/.02; q0i=q.astype(int); fr=q-q0i; Dw=Dk[w]; ii=np.arange(w.sum())
                S=((Dw[ii,q0i]*(1-fr)+Dw[ii,q0i+1]*fr)*np.exp(-4j*np.pi*994e6*R/C0)).sum(1); I[:,j]+=np.abs(S)**2
        b=bx[0 if nm[3:5]=='09' else 1]; im=b.imshow(dB(I/I.max()),aspect='equal',cmap='inferno',vmin=-20,vmax=0,extent=(-2,2,3,.4)); jj=np.unravel_index(I.argmax(),I.shape); b.set_title(f'{nm.replace("-",":")} enfocado: máximo en x={X[jj[1]]:+.2f}, y={Y[jj[0]]:.2f} m'); b.set_xlabel('Posición lateral [m]'); b.set_ylabel('Distancia calibrada [m]'); fg.colorbar(im,ax=b,shrink=.7,label='dB')
        cut=I[jj[0]]/I.max(); on=X[cut>.5]; print('   foco',X[jj[1]].round(2),Y[jj[0]].round(2),'ancho lateral -3 dB',(on.max()-on.min()).round(2))
fig.tight_layout(); fig.savefig(OUT+'/5_bscan_matafuegos.png'); fg.tight_layout(); fg.savefig(OUT+'/6_bscan_enfocado.png')
