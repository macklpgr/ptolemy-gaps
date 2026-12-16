"""Check both matching inequalities by exact arithmetic. Standard library only."""
from itertools import combinations, permutations, product
import gzip
import json
from pathlib import Path

def require(ok):
    if not ok:
        raise ArithmeticError('Invalid certificate')

def integers(data):
    if type(data) is list:
        for item in data:
            integers(item)
    else:
        require(type(data) is int)

# Sparse affine forms indexed by the constant and the 15 distances.
def combine(*args):
    out={}
    for factor,form in args:
        for i,x in form.items():
            out[i]=out.get(i,0)+factor*x
    return {i:x for i,x in out.items() if x}

basis=[{i:1} for i in range(16)]
one=basis[0]
pairs=list(combinations(range(6),2))
D={}
for pair,x in zip(pairs,basis[1:]):
    D[pair]=D[pair[::-1]]=x

def deficit(i,j,k):
    return combine((9,one),(-4,D[i,j]),(-4,D[i,k]),(-4,D[j,k]))

def mass(w):
    require(len(w)==6 and min(w)>=0)
    v={0:sum(w)**2}
    for k,(i,j) in enumerate(pairs,1):
        if w[i]*w[j]:
            v[k]=-4*w[i]*w[j]
    return v

def factors(params,path,weights):
    a,b,q=params  # 2a, 100b, 400q
    R,T=deficit(0,1,2),deficit(3,4,5)
    L=[combine((4,x)) for x in basis]
    L.extend(combine((4,one),(-4,x)) for x in basis[1:])
    L.append(combine((1,T),(-1,R)))
    Q=[]
    for i,j,k in combinations(range(6),3):
        H=deficit(i,j,k)
        L.append(H)
        for u,v,w in [(i,j,k),(j,k,i),(k,i,j)]:
            x,y,z=D[u,v],D[u,w],D[v,w]
            L.append(combine((4,x),(4,y),(-4,z)))
            r=combine((1,x),(-1,y))
            s=combine((1,x),(1,y),(-1,one))
            Q.append([(1,z,H),(-1,r,r)])
            Q.append([(1,one,combine((1,one),(-1,z))),(-1,s,s)])
    for i,j,k,l in combinations(range(6),4):
        p=[(D[i,j],D[k,l]),(D[i,k],D[j,l]),(D[i,l],D[j,k])]
        for h in range(3):
            Q.append([(1-2*(m==h),x,y) for m,(x,y) in enumerate(p)])
    for p in list(permutations((3,4,5)))[1:]:
        terms=[(4,D[i,p[i]]) for i in range(3)]
        terms.extend((-4,D[i,i+3]) for i in range(3))
        L.append(combine(*terms))
    L.extend(mass(w) for w in product(range(2),repeat=6) if sum(w)>3)
    L.append(combine((q,one),(-100,T),(-50*a,R),(-4*b,D[1,3]),
                     (4*b,D[0,3]),(-25,D[0,2]),(25,D[1,2])))
    for i,j,h,sig in path:
        L.append(combine((100*sig,D[i,j]),(-h*sig,one)))
    L.extend(map(mass,weights))
    return L,Q

def sylvester(M):
    # Fraction-free elimination. Each pivot is a leading principal minor.
    prev=1
    for i in range(16):
        pivot=M[i][i]
        require(pivot>0)
        for j in range(i+1,16):
            for k in range(i+1,16):
                x=pivot*M[j][k]-M[j][i]*M[i][k]
                M[j][k],r=divmod(x,prev)
                require(r==0)
        prev=pivot

def leaf(params,path,weights,coeffs,rows):
    L,Q=factors(params,path,weights)
    M=[[0]*16 for _ in range(16)]
    def add(c,x,y):
        for i,u in x.items():
            for j,v in y.items():
                M[i][j]-=c*u*v
                M[j][i]-=c*u*v
    require(len(coeffs)==len(Q) and min(coeffs)>=0)
    for c,test in zip(coeffs,Q):
        for sign,x,y in test:
            add(c*sign,x,y)
    for i,j,c in rows:
        require(0<=i<=j<len(L) and c>0)
        add(c,L[i],L[j])
    sylvester(M)

def verify(name,params):
    with gzip.open(Path(__file__).with_name(name+'.json.gz'),'rt') as f:
        data=json.load(f)
    for record in data.values():
        integers(record)
    def visit(code,path):
        if code in data:
            record=data.pop(code)
            require(record[0]==path)
            leaf(params,*record)
            return 1
        below=[v for k,v in data.items() if k.startswith(code)]
        require(len(below)>1)
        i,j,h,_=below[0][0][len(path)]
        require((i,j) in pairs)
        return sum(visit(code+str(bit),path+[[i,j,h,2*bit-1]]) for bit in (0,1))
    count=visit('',[])
    require(not data)
    print(name, count, 'leaves,', 16*count, 'positive leading minors')

if __name__=='__main__':
    verify('triangles',(5,25,70))
    verify('cubic',(3,23,60))
