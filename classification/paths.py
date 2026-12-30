"""Check the algebraic witnesses and rational margins used in the routing appendix.

Run with Python 3.10+ and no dependencies.  Arithmetic in Q(z), z^5=1,
is exact.  This checks finite identities, not the topological part of the
argument, and it does not certify that an odd cover can be repaired.
"""
from fractions import Fraction as F


def check(condition, why):
    if not condition:
        raise ArithmeticError(why)


class K:
    """Q(z) in basis (1,z,z^2,z^3)."""
    def __init__(self, a=0, b=0, c=0, d=0):
        self.q = tuple(map(F, (a, b, c, d)))

    @staticmethod
    def cast(v):
        return v if isinstance(v, K) else K(v)

    def __eq__(self, v):
        return self.q == K.cast(v).q

    def __neg__(self):
        return K(*(-x for x in self.q))

    def __add__(self, v):
        return K(*(x+y for x,y in zip(self.q, K.cast(v).q)))

    __radd__ = __add__

    def __sub__(self, v):
        return self + (-K.cast(v))

    def __rsub__(self, v):
        return (-self) + v

    def __mul__(self, v):
        q = [F(0)]*5
        for i,x in enumerate(self.q):
            for j,y in enumerate(K.cast(v).q):
                q[(i+j)%5] += x*y
        return K(*(x-q[4] for x in q[:4]))

    __rmul__ = __mul__

    def __truediv__(self, n):
        return self*F(1,n)

    def __pow__(self, n):
        check(n >= 0, 'negative exponent')
        w=K(1)
        for _ in range(n):
            w *= self
        return w

    def star(self):
        a,b,c,d=self.q
        return K(a-b, -b, d-b, c-b)

    def real(self):
        return (self+self.star())/2

    def sq(self):
        return self*self.star()

    def sign(self):
        a,b,c,d=self.q
        check(b==0 and c==d, 'sign requires real argument')
        # a + c (z^2 + z^3) = a - c phi.
        u,v=2*a-c,-c
        w = u if u*u >= 5*v*v else v
        return (w>0)-(w<0)

    def __lt__(self,v):
        return (self-v).sign()<0

    def __gt__(self,v):
        return (self-v).sign()>0


z=K(0,1)
rho=z**2
phi=1+z+z**4
tau=phi-1
sqrt5=2*phi-1
h=phi/2
is_=(rho-rho.star())/2    # i sin(36 degrees)
s2=is_.sq()
t=sqrt5*tau**5/2
W=phi*h

letters={
    'A': (rho,-rho*is_),
    'B': (rho.star(),is_),
    'C': (rho.star(),rho.star()*is_),
    'D': (rho,-is_),
}


def witness(word):
    mult,offset=K(1),K()
    for letter in word:
        m,b=letters[letter]
        mult,offset=m*mult,m*offset+b
        check(offset.sq()<F(92,100)**2,'prefix out of range: '+word)
    return mult,offset


words=['AACCCAACCBBCCACCBBDBBCCACCBBCCAADDAA',
       'BBCCBBDDBBBDDBBCCAAADBBCCBBDDBBBDD',
       'CCAAADBBCCAADDBCCCAACCBBCCADDDBBDAACCCB']
turn='AACCCBDDAACCBBCC'


def main():
    check(z**5==1 and phi**2==phi+1 and sqrt5**2==5,'field')
    d=(1-rho**2)/2
    check(rho.star()*d + d.star()==sqrt5*z**4/2,'(SR)^2')
    check((1-rho)*(1-rho**2)==-sqrt5*z**3,'translation ideal')
    check(W>F(1309,1000),'inradius')
    check(s2>F(587,1000)**2 and s2<F(588,1000)**2,'sine')
    check(F(3,5)**2*s2>F(35,100)**2,'rectangle height')
    for X in [F(-9,10),F(9,10)]:
        for Y in [F(0),F(3,5)]:
            w=rho.star()*(X+Y*is_)+is_
            for j in range(5):
                check((w*z**j).real()>-W,'B corner')
    print('PASS  field, translation lattice generator, B rectangle')
    step=F(1,1000)
    check(F(587,1000)*(F(7,10)-F(588,1000))>step,'A gain')
    check(F(8,10)*s2>step,'B gain')
    check(F(9,10)**2+s2<W**2,'A intermediate')
    check(F(9,10)**2+F(35,100)**2<1,'AA or BB endpoint')
    # AA = rho^2 (x - p), BB = rho^{-2} (x - q).
    p=is_*(1+rho.star())
    q=-is_*(rho+rho**2)
    check(p.sq()==q.sq() and p.sq()==s2*tau**2,'AA and BB')
    check(F(363,1000)**2<p.sq()<F(364,1000)**2,'short shifts')
    check(F(363,1000)*(F(64,100)*F(587,1000)-F(364,1000))>step,'AA or BB gain')
    # AD = rho^2(x + U - i V).
    U=sqrt5/4
    iV=is_*(1+tau/2)
    check(-is_*(1+z)==U-iV,'AD shift')
    check(2*F(9,10)*U-U**2-iV.sq()>step,'AD gain')
    check(2*W*U>U**2+iV.sq() and W>U and iV.sq()>F(35,100)**2,'AD endpoint')
    print('PASS  four contraction cases')
    for j,word in enumerate(words):
        m,b=witness(word)
        check(m==1 and b==t*z**j,'wrong shift')
    m,b=witness(turn)
    check(m==rho and b.sq()<F(9,100)**2,'wrong linear part or large shift')
    check(F(10,100)<t<F(101,1000),'generator length')
    check((1+h)/2>F(95,100)**2,'cos 18')
    check(F(10,100)*(2*F(6,100)*F(95,100)-F(101,1000))>step,'central gain')
    check(F(32,100)+F(92,100)<W,'central contraction safe')
    check(4*t*tau**7<F(2,100),'rounding bound')
    check(F(81,1000)+t*phi**2<F(345,1000),'recursive bound')
    check(F(345,1000)+F(92,100)<W,'prefix bound')
    print('PASS  central words, prefix bounds, bounded routing')


if __name__=='__main__':
    main()
