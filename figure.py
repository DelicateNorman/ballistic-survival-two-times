import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import numpy as np
from scipy.special import gamma,hyp2f1
ink='#16304A'
teal='#00685E'
red='#B7432B'
blue='#475EBC'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8CA8B7','font.size':10})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(10.5,3.42),gridspec_kw={'width_ratios':[1,1,1.18]})
fig.subplots_adjust(left=.064,bottom=.175,right=.99,top=.83,wspace=.26)
for a,b in zip([ax,bx],[120,140]):
    r=min(b-8,118)
    a.plot([-102,0],[0,102],color=blue)
    a.plot([0,0],[0,102],color=teal,lw=2)
    a.plot([8,8],[0,r],color=teal,lw=2)
    a.plot([150,150],[0,260 if b==120 else 300],color=teal,lw=2)
    a.plot([-110,150 if b==120 else 8],[0,260 if b==120 else 118],color=blue)
    a.plot([b,8 if b==120 else -160],[0,r if b==120 else 300],color=red)
    a.scatter([0,8]+([150] if b==120 else []),[102,r]+([260] if b==120 else []),s=20,color=ink,zorder=5)
    a.axhline(100,lw=.8,ls='--',color=ink)
    a.set(ylim=(-3,306),xlim=(-165,170),xlabel='Position')
    a.set_xticks([-150,0,150])
    a.grid(axis='y',lw=.7,color='#E3EAEE')
    a.set_title('A    Right target lost' if b==120 else 'B    Right target survives',
                loc='left',fontsize=11,weight='bold',pad=15,color=ink)
    a.text(-155 if b==120 else -45,269,f'$b={b}$',fontsize=9,bbox=dict(facecolor='white',edgecolor='none',pad=.8))
ax.set_ylabel('Time')
s=1/3
a=2**s
c=a/gamma(2*s)
x=np.linspace(1,2,600)
H=(x-1)**(1-s)*x**(-1-s)*hyp2f1(1+s,1-s,2-s,(x-1)/x)/(1-s)
U=c*c/(16*3**s)*(a*a*x**(-2*s)/gamma(s)+a*c*s*H/gamma(2*s))
V=U*(3-x)**(-s)
cx.fill_between(x,V,U,color='#CCE6DE')
cx.plot(x,U,color=teal,lw=2)
cx.plot(x,V,color=blue,lw=2)
cx.text(1.13,.02515,'Upper',color=teal)
cx.text(1.35,.01835,'Lower',color=blue)
cx.set_title('C    Density bounds for $v=3$',loc='left',fontsize=11,weight='bold',pad=15,color=ink)
cx.yaxis.set_major_locator(MultipleLocator(.002))
cx.set(xlim=(.99,2.01),ylim=(.015,.026),xlabel='Scaled separation')
cx.grid(axis='y',lw=.7,color='#E3EAEE')
fig.savefig("survival.png",dpi=220)
