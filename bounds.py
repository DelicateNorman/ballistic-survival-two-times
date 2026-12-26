"""Rational polynomial integration and real-ball constants for the critical window."""
from flint import fmpq as Q,fmpq_poly as P,arb as R,ctx
ctx.prec=320
w=P([0,1])
z=Q(1,3)

def expansion(arg,p,n):
    value=P([0])
    term=P([1])
    for k in range(n+1):
        value+=term
        term=term*arg*((p+k)/(2*(k+1)))
    return value

def integral(p,offset=Q(0)):
    return sum(c/(i+1+offset) for i,c in enumerate(p))

def bounds(n):
    a=R(2).root(3)
    g=R(2*z).gamma()
    c=a/g
    K=c*c/(16*R(3).root(3))
    D=a*a/R(z).gamma()
    E=a*c/(3*g)
    A=expansion(1-w,2*z,n)
    B=expansion(w,z,n)
    C=P([q/(i+2*z) for i,q in enumerate(expansion(1-w,z,n))])
    err=Q(1,2**n)
    out=[]
    for delta in [Q(0),err]:
        for low in [True,False]:
            R0=(B+delta) if low else P([1])
            H=(A+delta)*R0
            J=K/a**(3 if low else 2)
            out.append(J*(D*R(integral(H))+E/a*R(integral(H*(C+3*delta/2),2*z))))
    return out

def check(data):
    if type(data)!=list or len(data)!=4:raise ValueError
    if not all(type(q) is str and q.isdigit() and q.isascii() and len(q)==24 for q in data):
        raise ValueError
    a,b,c,d=[R(int(q))/10**25 for q in data]
    l,u,L,U=bounds(105)
    if not (a<l and L<b and b<c and c<u and U<d and
            (b-a)<R(2)/10**25 and (d-c)<R(2)/10**25):
        raise ValueError
    return [a,b,c,d]

if __name__=='__main__':
    import json
    from pathlib import Path
    data=json.loads(Path('bracket.json').read_text())
    check(data)
    print("Verified lower and upper comparison masses")
    print(*["0.0"+k for k in data])
    for k in range(4):
        bad=data[:]
        bad[k]=str(int(data[k])+[1,-1,1,-1][k])
        try:check(bad)
        except ValueError:pass
        else:raise ValueError("accepted shifted comparison")
    print("Rejected all four inward endpoint shifts")
