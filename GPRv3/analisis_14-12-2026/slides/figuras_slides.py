import os,sys
FIUBA='--fiuba' in sys.argv   # fondo blanco, para la presentacion con la plantilla de la facultad (salen en slides/fiuba/)
AQUI=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(AQUI,'..','figuras_14-12.py'),encoding='utf-8').read().split('# ---------- figuras')[0]
__file__=os.path.join(AQUI,'..','figuras_14-12.py'); exec(src)
from matplotlib.ticker import FuncFormatter
import matplotlib.patheffects as pe
OFF=2.08; g=lambda s:[f for f in FILES if s in f][0]; dB=lambda x:10*np.log10(x+1e-9)
OSC,CLA,NAR,AZU='#14111F','#F7F3EA','#F28C28','#2F6DB5'; coma=FuncFormatter(lambda v,_:f'{v:g}'.replace('.',','))
if FIUBA: CLA,AZU='#FFFFFF','#0095D8'
def tema(osc):
    f,b=(CLA,OSC) if osc and not FIUBA else (OSC,CLA)
    plt.rcParams.update({'figure.facecolor':b,'axes.facecolor':b,'savefig.facecolor':b,'text.color':f,'axes.labelcolor':f,'xtick.color':f,'ytick.color':f,'axes.edgecolor':f,'font.size':24,'axes.titlesize':26,'font.family':'Arial','axes.spines.top':False,'axes.spines.right':False})
SAL=os.path.join(AQUI,'fiuba') if FIUBA else AQUI; os.makedirs(SAL,exist_ok=True)
def fin(fig,n): fig.tight_layout(); fig.savefig(os.path.join(SAL,n),dpi=170 if FIUBA else 100); plt.close(fig)
pares=lambda P:(P[:len(P)//2*2:2]+P[1:len(P)//2*2:2])/2
prom=lambda Z,up,s:sum(np.abs(Z[s&(up==k)].mean(0))**2 for k in (True,False))/2
tv,uv,Zv,d=coh(g('19-01-11')); V={k:Zv[(uv==k)&(tv>=30)&(tv<33.5)].mean(0) for k in (True,False)}
resta=lambda Z,up:Z-np.where(up[:,None],V[True],V[False]); r=d-OFF
def rad(a,Z,t,lo,hi,rm=2.6,marcas=()):
    v=(r>=.2)&(r<=rm); im=a.imshow(dB(pares(np.abs(Z)**2))[:,v],aspect='auto',cmap='inferno',vmin=lo,vmax=hi,extent=(r[v][0],r[v][-1],t[-1],0),interpolation='bilinear')
    a.set_xlabel('Distancia calibrada [m]'); a.set_ylabel('Tiempo [s]'); a.set_xticks(marcas if len(marcas) else [.5,1,1.5,2,2.5]); a.xaxis.set_major_formatter(coma); return im
tc,uc,Zc,_=coh(g('18-59-10')); tj,uj,Zj,_=coh(g('19-04-01')); Fp,Fb=resta(Zc,uc),resta(Zj,uj)
real=np.array([.7,1,1.2,1.5,2]); seg=[(4,6.5),(9,14.5),(18,22),(25,29.5),(32,38.5)]; sb=[(2,3.8),(5,6.3),(7.8,8.8),(10,10.9),(12.9,13.6)]
cr=np.array([pk(prom(Zc,uc,(tc>=x)&(tc<y)),d,2,5)[0] for x,y in seg])
def guia(a,tramos,ini,fin_,etiq=False):
    # linea de puntos: la marca en la que estaba el blanco en cada momento
    b=[ini]+[(tramos[i][1]+tramos[i+1][0])/2 for i in range(len(tramos)-1)]+[fin_]; bor=[pe.withStroke(linewidth=7,foreground=OSC)]
    a.plot(np.repeat(real,2),[y for i in range(len(real)) for y in (b[i],b[i+1])],':',color='white',lw=4,path_effects=bor)
    if etiq:
        for i,m in enumerate(real): izq=m>1.8; a.text(m+(-.2 if izq else .2),(b[i]+b[i+1])/2,f'{m:.2f} m'.replace('.',','),ha='right' if izq else 'left',va='center',color='white',weight='bold',path_effects=bor)
tema(1)
fig,a=plt.subplots(figsize=(10.4,6.6)); rad(a,Zc,tc,95,125,2.6,real); guia(a,seg,0,tc[-1],True); fin(fig,'escalones.png')
fig,ax=plt.subplots(1,2,figsize=(16.64,6),layout=None)
for a,Z,t,n in zip(ax,(Fp,Fb),(tc,tj),('Placa metálica','Bidón con agua')): im=rad(a,Z,t,90,125,2.6,real); a.set_title(n,loc='left'); guia(a,seg if Z is Fp else sb,0 if Z is Fp else 1.6,tc[-1] if Z is Fp else 14.5)
cb=fig.colorbar(im,ax=ax[1]); cb.set_label('Eco [dB]'); fin(fig,'placa_bidon.png')
P=[('19-06-55',(0,1.2),(13,15.2),7.7,None,'Primera pasada (sin datos)'),('19-09-20',(0,1.5),(14.5,17.2),8.35,4/11.15,'A 1,5 m'),('19-11-55',(0,5),(17.5,18.8),11.4,4/11.6,'A 1,0 m')]
fig,ax=plt.subplots(1,3,figsize=(16.64,6),sharey=True); fg,bx=plt.subplots(1,2,figsize=(11,6.2),sharey=True)
for a,(nm,q0,q1,t0,v,tit) in zip(ax,P):
    t,up,Z,_=coh(g(nm)); D=np.empty_like(Z)
    for k in (True,False):
        m=up==k; z0=Z[m&(t>=q0[0])&(t<q0[1])].mean(0); z1=Z[m&(t>=q1[0])&(t<q1[1])].mean(0); f=np.clip((t[m]-q0[1])/(q1[0]-q0[1]),0,1)[:,None]; D[m]=Z[m]-((1-f)*z0+f*z1)
    w=(r>=.3)&(r<=3); x=(t-t0)*(v or 1); a.imshow(dB(pares(np.abs(D)**2)[:,w]).T,aspect='auto',cmap='inferno',vmin=82,vmax=116,extent=(x[0],x[-1],3,.3),interpolation='bilinear')
    s=abs(t-t0)<.35; R0=pk((np.abs(D[s])**2).mean(0),d,2.5,4)[0]-OFF; print(nm,round(R0,2))
    a.set_title(tit,loc='left'); a.set_xlim((-2,2) if v else (-6,6)); a.set_xlabel('Posición lateral [m]' if v else 'Tiempo [s]'); a.yaxis.set_major_formatter(coma)
    if v:
        c=R0+.135; xs=np.linspace(-2,2,200); a.plot(xs,np.sqrt(c*c+xs**2)-.135,'--',color='#7FE0E8',lw=2.5)
        X=np.arange(-1,1.01,.02); Y=np.arange(.4,2.6,.02); I=np.zeros((len(Y),len(X))); s=abs(x)<=2; xa=x[s]
        for k in (True,False):
            m=up[s]==k; Dk=D[s][m]; xk=xa[m]
            for j,X0 in enumerate(X):
                q_=abs(xk-X0)<.78; R=np.sqrt(Y[:,None]**2+(xk[q_]-X0)**2)+OFF; q=R/.02; i=q.astype(int); fr=q-i; Dw=Dk[q_]; ii=np.arange(q_.sum())
                I[:,j]+=np.abs(((Dw[ii,i]*(1-fr)+Dw[ii,i+1]*fr)*np.exp(-4j*np.pi*994e6*R/299792458.)).sum(1))**2
        jj=np.unravel_index(I.argmax(),I.shape); print('  foco',X[jj[1]].round(2),Y[jj[0]].round(2))
        if '11' not in nm[3:5]: continue
        a=bx[0]; a.imshow(dB(pares(np.abs(D)**2)[:,w]).T,aspect='auto',cmap='inferno',vmin=82,vmax=116,extent=(x[0],x[-1],3,.3),interpolation='bilinear'); a.plot(xs,np.sqrt(c*c+xs**2)-.135,'--',color='#7FE0E8',lw=3); a.set_xlim(-1.5,1.5); a.set_ylim(2.6,.4); a.set_title('Lo que mide el radar',loc='left'); a.set_xlabel('Posición lateral [m]'); a.set_xticks([-1,0,1])
        b=bx[1]; b.set_facecolor('black'); b.imshow(dB(I/I.max()),aspect='auto',cmap='inferno',vmin=-15,vmax=0,extent=(-1,1,2.6,.4),interpolation='bilinear'); b.set_title('Después de enfocar',loc='left'); b.set_xlim(-1.5,1.5); b.set_ylim(2.6,.4); b.set_xlabel('Posición lateral [m]'); b.set_xticks([-1,0,1]); b.yaxis.set_major_formatter(coma)
ax[0].set_ylabel('Distancia calibrada [m]'); bx[0].set_ylabel('Distancia calibrada [m]'); fin(fig,'pasadas.png'); fin(fg,'enfocado.png')
tema(0)
fig,a=plt.subplots(figsize=(10.4,6.6)); x=np.array([.5,2.2]); a.plot(x,x+(cr-real).mean(),color=NAR,lw=4,label='Real + 2,08 m'); a.plot(real,cr,'o',ms=16,color=OSC,label='Medido'); a.plot(x,x,'--',color='#8A8494',lw=2.5,label='Sin corrimiento'); a.text(.55,3.95,'Lo que lee el radar',color='#B45F0C',weight='bold'); a.text(1.3,.6,'Distancia real',color='#6B6476')
for m in real: a.annotate('',(m,m+.03),(m,m+OFF-.1),arrowprops=dict(arrowstyle='<->',color='#6B6476',lw=2.2))
a.text(1.75,2.72,'2,08 m',ha='center',va='center',color='#B45F0C',weight='bold')
a.set_ylim(0,4.7); a.set_xlabel('Distancia real [m]'); a.set_ylabel('Lectura del radar [m]'); a.xaxis.set_major_formatter(coma); a.set_xticks(real); fin(fig,'recta.png')
lp=[pk(prom(Fp,uc,(tc>=x)&(tc<y)),d,2.3,4.6) for x,y in seg]; lb=[pk(prom(Fb,uj,(tj>=x)&(tj<y)),d,2.3,4.6) for x,y in sb]
fig,a=plt.subplots(figsize=(10.4,6.6))
for L,c,m,n in ((lp,AZU,'o','Placa metálica'),(lb,NAR,'s','Bidón con agua')):
    a.plot([q[0]-OFF for q in L],[q[1] for q in L],m+'-',color=c,ms=15,lw=4); a.text(1.3,L[2][1]+2.2,n,color=c if c==AZU else '#B45F0C',weight='bold')
for q,w in zip(lp,lb): a.text(w[0]-OFF,w[1]-3.4,f'−{q[1]-w[1]:.0f} dB',ha='center',size=22)
a.set_ylim(92,130); a.set_xlim(.5,2.12); a.set_xlabel('Distancia calibrada [m]'); a.set_ylabel('Nivel del eco [dB]'); a.xaxis.set_major_formatter(coma); fin(fig,'niveles.png'); print([round(q[1]-w[1],1) for q,w in zip(lp,lb)])
