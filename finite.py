"""Exact finite checks on distinct integer sites. Times are doubled."""
import itertools
from math import prod,comb

def need(b):
    if not b:raise ArithmeticError

def hit(x,v,i,j):
    return 2*(x[j]-x[i])//(v[i]-v[j])

def dynamics(x,v):
    alive=list(range(len(x)))
    events=[]
    while True:
        u=min(((hit(x,v,i,j),i,j) for i,j in zip(alive,alive[1:]) if v[i]>v[j]),default=None)
        if u is None:break
        t,i,j=u
        need(not events or t>=events[-1][0])
        events.append(u)
        alive.remove(i)
        alive.remove(j)
    return alive,events

def independent(x,v):
    crossings=sorted((hit(x,v,i,j),i,j) for i,j in itertools.combinations(range(len(x)),2) if v[i]>v[j])
    live=set(range(len(x)))
    events=[]
    for t,i,j in crossings:
        if i in live and j in live:
            events.append((t,i,j))
            live.remove(i)
            live.remove(j)
    return sorted(live),events

def generic(x):
    return all(x[i]+x[k]!=2*x[j] for i,j,k in itertools.combinations(range(len(x)),3))

def checks(x):
    need(generic(x))
    n=len(x)-1
    stat={}
    count=0
    A=[182,615,1043,2000]
    times=[(t,t*u) for t,u in zip(A,[1,3,2,3])]
    for i in range(n):
        for j in range(i+1,n+1):
            data={}
            for v in itertools.product([-1,0,1],repeat=j-i-1):
                loc=x[i+1:j]
                a,e=dynamics(loc,v)
                need((a,e)==independent(loc,v))
                w=prod(2 if k==0 else 3 for k in v)
                left=min([k+i+1 for k in a if v[k]==-1],default=None)
                right=max([k+i+1 for k in a if v[k]==1],default=None)
                key=(left,right,len(a))
                data[key]=data.get(key,0)+w
                count+=1
            stat[i,j]=data
    # Integer weights of first exits on the shortest required prefix or suffix.
    def f(i,k):return sum(w for (a,b,m),w in stat[i,k+1].items() if a==k)
    def g(j,k):return sum(w for (a,b,m),w in stat[k-1,j].items() if b==k)
    def B(i,j):return sum(w for (a,b,m),w in stat[i,j].items() if a==b==None)
    for (i,j),d in stat.items():
        for t,u in times:
            L=[k for k in range(i+1,j) if x[k]-x[i]<=t]
            R=[k for k in range(i+1,j) if x[j]-x[k]<=u]
            direct=sum(w for (a,b,m),w in d.items() if a not in L and b not in R)
            test=8**(j-i-1)
            test-=sum(f(i,k)*8**(j-k-1) for k in L)
            test-=sum(g(j,k)*8**(k-i-1) for k in R)
            test+=sum(f(i,k)*g(j,h)*8**(h-k-1) for k in L for h in R if k<h)
            need(direct==test)
        for k in range(j-i):
            direct=sum(w*comb(m,k) for (a,b,m),w in d.items() if a==b==None)
            test=0
            for sub in itertools.combinations(range(i+1,j),k):
                indices=(i,)+sub+(j,)
                test+=2**k*prod(B(a,b) for a,b in zip(indices,indices[1:]))
            need(direct==test)
    print('Exact no-exit and static marking identities',count,'weighted words')

def boundary(x,i,j):
    need(generic(x))
    n=len(x)
    D=x[j]-x[i]
    total=0
    for vals in itertools.product([-1,0,1],repeat=n-2):
        v=vals[:i]+(0,)+vals[i:j-1]+(0,)+vals[j-1:]
        live,pairs=dynamics(x,v)
        need((live,pairs)==independent(x,v))
        death=[10**8]*n
        for t,a,b in pairs:death[a]=death[b]=t
        def survivors(i,j):return [i+k for k in dynamics(x[i:j],v[i:j])[0]]
        X=[x[i]-x[k] for k in reversed(survivors(0,i)) if v[k]==1]+[10**8]*n
        Y=min([x[k]-x[j] for k in survivors(j+1,n) if v[k]==-1],default=10**8)
        M=survivors(i+1,j)
        L=min([x[k]-x[i] for k in M if v[k]==-1],default=10**8)
        R=min([x[j]-x[k] for k in M if v[k]==1],default=10**8)
        for t,u in [(D//2,2*D),(D//2,D),(D,2*D),(D,3*D),(D+100,2*D+250)]:
            true=death[i]>2*t and death[j]>2*u
            upper=X[0]>t and Y>u and L>t and R>u
            lower=upper and X[0]>u-D
            need(lower<=true<=upper)
            if D<=t:
                need(true==(upper and X[len(M)+1]>u-D))
            total+=1
    print("Exact endpoint indicators",total)

def example():
    data=[]
    for b in [120,140]:
        x=(-110,-102,0,8,b,150)
        v=(1,1,0,0,-1,0)
        stay,events=dynamics(x,v)
        need((stay,events)==independent(x,v))
        need(not dynamics(x[3:5],v[3:5])[0])
        data.append(5 in stay)
    need(data==[False,True])
    print("Same isolated interior outcome, opposite later survival",data)

if __name__=='__main__':
    for x in [[2048*k+k*k for k in range(11)],[2**k for k in range(11)]]:
        checks(x)
    boundary([128*k+k*k for k in range(11)],3,7)
    boundary([2**k for k in range(11)],4,8)
    example()
