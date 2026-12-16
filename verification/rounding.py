"""Integer checks of the small table in the text and the scalar inequalities."""
from itertools import combinations, permutations, product
from fractions import Fraction as F
from pathlib import Path
import re

ROWS = """
BAA ABB BAA ACA ACB ACB
BAB BAB BAA cCc ACB ACB
CAA ABA CAA ACC ABC ACC
CAA bBb CAC CAC ABC ACC
CAB CAB BAC BAC abB aba
CAB CAB CAC CAC Cca CcC
BAA ABB BAA cbb ABB Aaa
BAB BAB BAA cba ABB cba
""".split()

orders = list(permutations(range(3)))
pairs = list(combinations(range(3), 2))

def vertices(order):
    # Six times the coordinates u=1-p, in increasing order.
    for pattern in [(0,6,6), (3,3,6), (4,4,4)]:
        yield tuple(pattern[order.index(i)] for i in range(3))

def twice_bound(symbol, x, y):
    vals = [x[i]*y[j] + x[j]*y[i] for i,j in pairs]
    index = 'ABC'.index(symbol.upper())
    return 2*vals[index] if symbol.isupper() else sum(vals)-vals[index]

def table():
    if len(ROWS) != 48:
        raise ValueError("Wrong table size")
    source = Path(__file__).resolve().parents[1] / 'paper' / 'main.tex'
    entries = re.findall(r'\\texttt\{([a-cA-C]{3})\}',source.read_text(encoding='utf-8'))
    if entries != ROWS:
        raise ValueError('TeX and verifier words differ')
    counts = [0,0]
    for idx, word in enumerate(ROWS):
        row, col = divmod(idx,6)
        case = int(row >= 6)
        order = (orders[0],orders[row % 6],orders[col])
        if len(word) != 3:
            raise ValueError(word)
        for xyz in product(*map(vertices,order)):
            # Scale everything by 144.
            h,k = map(min,xyz[:2])
            need = (144 - 24*(h+k) + 6*h*k) if case else (24*h - 3*h*k)
            total = sum(2*twice_bound(ch,xyz[i],xyz[j])
                        for ch,(i,j) in zip(word,pairs))
            if 432-total < need:
                raise ArithmeticError((idx,word,xyz,432-total,need))
            counts[case] += 1
    print('Table corners verified:', *counts)

def box(fn,*intervals):
    # For expressions affine in each argument separately.
    for pt in product(*(tuple(map(F,interval)) for interval in intervals)):
        if fn(*pt)<0:
            raise ArithmeticError((fn.__name__,pt))

def scalars():
    a=F(2,3)
    full=(0,a)
    g=lambda x,y:x*(1-F(3,4)*y)
    b=lambda x,y:1-x-y+F(3,2)*x*y
    box(lambda x,y,m:m/2-F(3,4)*((x+y)*m-2*x*y),full,full,full)
    box(lambda x,y:b(x,y)-F(1,3),full,full)
    box(lambda x,y:(b(x,y)+g(x,y)+y-1),full,full)
    box(lambda x,y:b(x,y)+(x+y)/3-a,(0,F(4,9)),(0,F(4,9)))
    box(lambda x,y:(2*b(x,y)+g(x,y)+x+y)/3-a,(F(4,9),a),full)
    box(lambda m,z:g(m,z)+z/6-2*m/3,full,full)
    box(lambda x,y:1-F(3,4)*(x+y),full,full)
    # Check the finite cutoff and both branches of the scale calculation.
    r = F(1,55)
    val = 1-112*r+3255*r*r-6510*r**3
    deriv = -112+6510*r-19530*r*r
    if (val,deriv)!=(F(18,33275),-F(56,605)):
        raise ArithmeticError('tangent')
    if 6510-39060*F(3,100)<=5000 or val<=deriv**2/10000:
        raise ArithmeticError('cutoff')
    for sign,i in product((-1,1),range(50)):
        r = F(i,100)
        v = F(1,2)+sign*r
        L2 = (2-v+abs(1-2*v))**2/(4*(1-v*v))
        diff = 2*r/(1-(2*r if sign==1 else 2*r/3))
        if L2-F(3,4)!=diff or diff>2*r/(1-2*r):
            raise ArithmeticError('scale')
    for t in range(4,1001):
        u=F(t-1,2*(t+1))
        z,w=1-u*u,(1+u)/2
        loss=F(9*t,4) - ((t-1)*(z+2*w)+2*z)
        if loss!=F(3,4)-F(1,t+1):
            raise ArithmeticError(t)
    print("Scalar corner tests and 997 upper-bound examples verified.")

def identities():
    # The surplus when U and V meet at a vertex of height y=b.
    # Each side is polynomial of degree at most two in each variable.
    # Values at three distinct nodes in each coordinate suffice.
    q = F(3,4)
    nodes = (F(0),F(1,3),F(2,3))
    for x,y in product(nodes,repeat=2):
        surplus = (x+y)*(1-q*y) - (x+y-F(3,2)*x*y)
        if surplus != q*y*(x-y):
            raise ArithmeticError('meeting surplus')
    # In the second case of Theorem 9, sqrt(1-M)=1/2-r.
    # Check this square and the quadratic upper bound at c=M.
    for r in (F(0),F(1,4),F(1,3)):
        cap = q+r-r*r
        root = F(1,2)-r
        if 1-cap != root*root or 3+cap+2*r*root != F(15,4)+2*r-3*r*r:
            raise ArithmeticError('reference cap')
    print('Meeting surplus and reference cap identities verified.')

if __name__ == '__main__':
    table()
    scalars()
    identities()
