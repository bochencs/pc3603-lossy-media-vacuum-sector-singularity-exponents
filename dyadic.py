"""Independent integer enclosures for SECTORS §5. Pure standard library.
All endpoints represent integers times 2^(-220)."""
from math import isqrt

scale=1<<220
def I(n):return n if isinstance(n,Box) else Box(n*scale,n*scale)
class Box:
    def __init__(self,l,h):
        assert isinstance(l,int) and isinstance(h,int) and l<=h
        self.l,self.h=l,h
    def __neg__(self):return Box(-self.h,-self.l)
    def __add__(self,b):
        b=I(b);return Box(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __sub__(self,b):return self+(-I(b))
    def __rsub__(self,b):return I(b)+(-self)
    def __mul__(self,b):
        b=I(b); c=[x*y for x in (self.l,self.h) for y in (b.l,b.h)]
        return Box(min(c)//scale,-((-max(c))//scale))
    __rmul__=__mul__
    def inv(self):
        assert self.l>0
        return Box(scale**2//self.h,-((-scale**2)//self.l))
    def __truediv__(self,b):return self*I(b).inv()
    def __rtruediv__(self,b):return I(b)*self.inv()
    def root(self):
        assert self.l>=0
        return Box(isqrt(self.l*scale),isqrt(self.h*scale)+1)
    def __lt__(self,b):return self.h<I(b).l
    def __gt__(self,b):return self.l>I(b).h
    def __repr__(self):
        return f'[{self.l*10**18//scale},{-(-self.h*10**18//scale)}]e-18'
class C:
    def __init__(self,x,y=0):self.x,self.y=I(x),I(y)
    def __neg__(self):return C(-self.x,-self.y)
    def __add__(self,b):
        if not isinstance(b,C):b=C(b)
        return C(self.x+b.x,self.y+b.y)
    def __sub__(self,b):return self+(-b)
    def __mul__(self,b):
        if not isinstance(b,C):b=C(b)
        return C(self.x*b.x-self.y*b.y,self.x*b.y+self.y*b.x)
    def norm2(self):return self.x*self.x+self.y*self.y
    def __truediv__(self,b):
        if not isinstance(b,C):b=C(b)
        tmp=self*C(b.x,-b.y);den=b.norm2()
        return C(tmp.x/den,tmp.y/den)
    def root(self):
        u=((self.x+self.norm2().root())/2).root()
        return C(u,self.y/(2*u))

def atan(z):
    assert z.norm2()<I(1)/4
    e=C(0)
    for j in range(110,-1,-1):
        e=C(I(1)/(2*j+1))-e*z*z
    # Taylor remainder at |z|<=1/2 bounded by 4/3 * 2^-223.
    return e*z+C(Box(-1,1),Box(-1,1))
pi=16*atan(C(I(1)/5)).x-4*atan(C(I(1)/239)).x
def atan_real(a):
    if a>1:return pi/2-atan_real(1/a)
    if a<I(1)/2:return atan(C(a)).x
    return pi/4+atan(C((a-1)/(a+1))).x
def test(M,c,x,old,lo,hi,d=10**6):
    ep=(1-c*c).root()
    physical=C(c,ep)*C(c,ep)*M
    a=C(1)+(physical-1)*x
    b=physical+(C(1)-physical)*x
    k=(a*b/physical).root()
    u=(a/b).root()
    # arctan u=pi/4+arctan((u-1)/(u+1)) for Re u>0
    assert u.x>0
    angle=atan((u-1)/(u+1))+pi/4
    nu=(k*angle*4/pi).x
    gap=k.x*2-2*nu
    previous=1-2*atan_real(2*c*M.root()/(M-1))/pi
    ceiling=1-4*c*atan_real(1/M.root())/pi
    assert previous<I(old)/d and gap>0 and nu>0
    assert 1-nu>I(lo)/d and ceiling<I(hi)/d
    print('old',previous,'lower',1-nu,'upper',ceiling,'gap',gap)

if __name__=='__main__':
    test(I(6)/5,I(2)/5,I(49)/100,142842,598408,623182)
    test(I(2),I(2)/5,I(9)/20,460811,580052,686539)
    test(I(5)/4,I(12)/25,I(49)/100,145687,517394,554024)
    test(I(3)/2,I(19)/50,I(12)/25,313815,612838,668712)
    test(I(1000001)/1000000,I(2)/5,I(49999999)/100000000,
         8000,5999999999,6000001274,10**10)
    print('PASS exact integer enclosures of the five rows')

