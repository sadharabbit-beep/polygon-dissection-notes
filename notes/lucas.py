"""Integer calculations for the interval lower bounds proved in Lucas.md."""
from math import sqrt

def sign(a,b):
    # Sign of a+b*phi, without floating-point comparisons.
    u=2*a+b
    v=u if u*u>5*b*b else b
    return (v>0)-(v<0)

def bound(reciprocal):
    # Find the first k with phi^k >= reciprocal+1.
    k=0
    a,b=1,0
    while sign(a-1-reciprocal,b)<0:
        a,b=b,a+b
        k+=1
    if k<4: raise ValueError('Use a narrower interval')
    L,nextL=2,1
    for _ in range(k-2):
        L,nextL=nextL,L+nextL
    M=2*L-(0 if k%2 else 2)
    # Verify the rounding in the conjugate inequality at this k.
    # (1-phi)^(-k) = (-phi)^k, a' = 2 - 2*(-phi)^k.
    def ok(n):
        c,d=2-2*(-1)**k*a,-2*(-1)**k*b
        return (sign(2*c+6+4*n,2*d+7+4*n)>=0 and
                sign(4+4*n-2*c,9+4*n-2*d)>=0)
    n=(M-2)//2
    if not ok(n) or ok(n-1):raise ArithmeticError('Incorrect rounding')
    return k,L,M

if __name__=='__main__':
    phi=(1+sqrt(5))/2
    for q in (5,10,100,200,1000,10000):
        k,L,M=bound(q)
        print('0 < delta <= 1/%-5d   k=%2d   delta_k=%12.8f%%   L_%d=%-6d   M >= %d'
              %(q,k,100/(phi**k-1),k-2,L,M))
