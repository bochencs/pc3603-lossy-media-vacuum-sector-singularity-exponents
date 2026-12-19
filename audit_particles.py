"""Independent bounds for all five rows of SECTORS.md via the arcsine formula.
Run with python-flint. Every input is an exact rational or an interval enclosing it.
"""
import flint
from flint import acb, arb, ctx, fmpq

ROWS = (
    ('6/5', '2/5', '49/100', '0.142842', '0.598408', '0.623182'),
    ('2', '2/5', '9/20', '0.460811', '0.580052', '0.686539'),
    ('5/4', '12/25', '49/100', '0.145687', '0.517394', '0.554024'),
    ('3/2', '19/50', '12/25', '0.313815', '0.612838', '0.668712'),
    ('1000001/1000000', '2/5', '49999999/100000000',
     '0.0000008', '0.5999999999', '0.6000001274'),
)


def check(row):
    M, c, x = (arb(fmpq(s)) for s in row[:3])
    kappa = M.sqrt()
    w = acb(kappa.log(), c.acos())
    d = 1 - 2*x
    h = d*w.tanh()
    k = w.cosh()*(1-h*h).sqrt()
    assert k.real > 0 and k.imag > 0 and h.imag > 0
    nu = k*(1-2*h.asin()/arb.pi())
    gap = 2*(k-nu).real
    assert gap > 0 and 0 < nu.real < arb('0.5')
    # Product of the two simple factors of det(M_pair^2-I).
    t = arb.pi()*nu/(2*k)
    U = 4/(1-h*h)
    S = U*t.sin()**2
    DS = U*t.sin()*t.cos()*arb.pi()/k
    residual = S*(4-S)
    derivative = (4-2*S)*DS
    assert residual.contains(0) and abs(residual) < arb('1e-60')
    assert abs(derivative) > 0
    old = 1 - (1-2*w.tanh().asin()/arb.pi()).real
    new = 1 - nu.real
    upper = 1 - c*(1-2*kappa.log().tanh().asin()/arb.pi())
    assert old < arb(row[3]) < arb('0.5') < arb(row[4]) < new < upper < arb(row[5])
    assert (4*w.sinh()/arb.pi()).real > 0
    if row == ROWS[-1]:
        assert gap < arb('6e-15')
    print(row[0], *(t.str(19) for t in (old, new, upper, gap, abs(derivative))))


if __name__ == '__main__':
    ctx.prec = 256
    print('python-flint', flint.__version__, 'precision', ctx.prec)
    print('M old new upper separation |det derivative|')
    for row in ROWS:
        check(row)
    print('PASS five outward-rounded rows, derivative and separation')
