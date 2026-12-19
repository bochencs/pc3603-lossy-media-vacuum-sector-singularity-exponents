"""Finite exact checks of PC3603, with certified complex-sector examples.
This script does not implement the unbounded compactness search.
"""
import sympy as sy
import flint
from flint import arb, acb, fmpq
from random import Random

def zero(A):
    assert all(sy.cancel(x)==0 for x in A)

def formal():
    x,z,s,p=sy.symbols('x z s p')
    H=z/(z-x*(z-1))
    A=1+x*(z-1)
    d1=sy.diff(1+s*(H-1),s).subs(s,0)
    d2=sy.diff(1/(1+s*(1/A-1)),s).subs(s,0)
    den=z+x*(1-x)*(z-1)**2
    assert sy.cancel(d1+d2-x*(z-1)*(z+1)/den)==0
    assert sy.cancel(d1-d2-x*(2*x-1)*(z-1)**2/den)==0
    a,b,h=sy.symbols('a b h')
    K=sy.Matrix([[a,b],[b,h]])
    I=sy.eye(2)
    J=sy.Matrix([[0,-1],[1,0]])
    N=sy.diag(1,0)
    def W(M):return (I-M).inv()
    zero(W(J*K.inv()*J.T) - (I-J*W(K)*J.T))
    # Independent first-layer matching by the normal flux at fixed mean field
    M=sy.Matrix([[1/(p+(1-p)/a), (1-p)*b/a/(p+(1-p)/a)], [0,0]])
    M[1,:]=(1-p)*b/a*M[0,:]+sy.Matrix([[0,p+(1-p)*(h-b**2/a)]])
    zero(W(K)-(1-p)*W(M)-p*N)
    c,t,u=sy.symbols('c t u')
    R=sy.Matrix([[c,t/u],[-t*u,c]])
    S=sy.Matrix([[c,t*u],[-t/u,c]])
    assert sy.cancel((R*S).trace().subs(c**2,1-t**2) - (2-(u+1/u)**2*t**2))==0
    print('PASS dilute trace and difference, reciprocal law, inverse lamination and angular product')

def pencil():
    rng=Random(3603)
    exact=lambda:sy.Rational(rng.randint(-13,13),rng.randint(1,6))
    mat=lambda m,n:sy.Matrix(m,n,lambda i,j:exact())
    for size in range(1,7):
        for _ in range(15):
            t=mat(size,size)
            L=mat(size,size)
            L=L+L.T
            d10=-L*t
            diag=L-d10.T*t
            a=exact() or sy.Rational(1,4)
            P=diag+a*d10.T+d10/a
            zero((sy.eye(size)-a*t.T)*L*(a*sy.eye(size)-t)/a - P)
    for n in range(2,9):
        for _ in range(9):
            d=sy.diag(*[sy.Rational(i,n+1) for i in range(n)])
            V=mat(n,2)
            N=sy.Matrix([sy.Rational(3,5),sy.Rational(4,5)])
            p=sy.Rational(2,7)
            shift=sy.Rational(1,n+3)
            old=shift*V.T*(sy.eye(n)+shift*d).inv()*V
            de=d-p/(1-p)*V*N*N.T*V.T
            upd=shift/(1-p)*V.T*(sy.eye(n)+shift*de).inv()*V
            zero(upd.inv()-((1-p)*old.inv()-p*N*N.T))
    print('PASS 90 rational transfer pencils and 63 independent inverse-laminate updates')


def sectors():
    flint.ctx.prec=180
    print('python-flint',flint.__version__,'precision',flint.ctx.prec)
    examples=[
        (fmpq(6,5),fmpq(2,5),fmpq(49,100)),
        (fmpq(2),fmpq(2,5),fmpq(9,20)),
        (fmpq(5,4),fmpq(12,25),fmpq(49,100)),
        (fmpq(3,2),fmpq(19,50),fmpq(12,25)),
        (fmpq(1000001,1000000),fmpq(2,5),fmpq(49999999,100000000)),
    ]
    for M,co,xx in examples:
        c=arb(co)
        kappa=arb(M).sqrt()
        q=arb(M)*acb(c,(1-c*c).sqrt())**2
        x=arb(xx)
        a=1-x+x*q
        b=x+(1-x)*q
        k=(a*b/q).sqrt()
        u=(a/b).sqrt()
        nu=4*k*u.atan()/arb.pi()
        other=2*k-nu
        assert nu.real>0 and other.real>nu.real
        d=arb.pi()*nu/(2*k)
        # independently propagate one fundamental solution across 4 sectors
        C=acb(1);S=acb(0)
        R=acb(0);T=acb(1)
        for w in (a/k,b/k):
            C,R,S,T=(d.cos()*C+d.sin()/w*R,-w*d.sin()*C+d.cos()*R,
                     d.cos()*S+d.sin()/w*T,-w*d.sin()*S+d.cos()*T)
        assert (C+T+2).contains(0) and (C*T-R*S-1).contains(0)
        assert abs(C+T+2)<arb('1e-38') and abs(C*T-R*S-1)<arb('1e-38')
        lo=1-nu.real
        base=1-2/arb.pi()*(2*c*kappa/(arb(M)-1)).atan()
        hi=1-4*c/arb.pi()*(1/kappa).atan()
        assert base<arb('0.5')<lo<hi
        if M==fmpq(1000001,1000000): assert hi-lo<arb('1.28e-7')
        print('M',M,'c',co,'x',xx,'previous',base.str(15),'new lower',lo.str(15),
              'strict upper',hi.str(15),'real gap',(other-nu).real.str(12))
    print('PASS five distinct nonunit susceptibilities crossing the local quartic threshold')

if __name__=='__main__':
    formal()
    pencil()
    sectors()

