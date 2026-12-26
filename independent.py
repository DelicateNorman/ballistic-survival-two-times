"""Alternative quadrature, with distance to the upper endpoint as variable."""
import mpmath as m
import json
from pathlib import Path
m.mp.dps=65
s=m.mpf(1)/3
a=2**s
c=a/m.gamma(1-s)
def kernel(x):
    excess=(x-1)**(1-s)*x**(-1-s)*m.hyp2f1(1+s,1-s,2-s,(x-1)/x)/(1-s)
    return c*c/(16*3**s)*(a*a*x**(-2*s)/m.gamma(1-2*s)+
            a*c*s*excess/m.gamma(1-s))
def mass(low):
    def integrand(z):
        x=1+z**3
        return kernel(x)*3*z*z*((3-x)**(-s) if low else 1)
    return m.quad(integrand,[0,1])

data=json.loads(Path('bracket.json').read_text())
for k in [0,1]:
    v=mass(k==0)
    if not m.mpf(data[2*k])<v*10**25<m.mpf(data[2*k+1]):raise ArithmeticError
    print("Quadrature",m.nstr(v,33))
