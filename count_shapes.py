"""Check Section 15 directly on every noncrossing state of three plane grids."""
from itertools import product

def components(items, links):
    parent = {v:v for v in items}
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for a,b in links:
        parent[root(a)] = root(b)
    return len({root(x) for x in parent})

def verify(w,h):
    vertices = list(product(range(w), range(h)))
    faces = list(product(range(w-1), range(h-1))) + [None]
    def face(x,y):
        return (x,y) if 0 <= x < w-1 and 0 <= y < h-1 else None
    bonds = []
    for x,y in vertices:
        if x+1<w:
            bonds.append(((x,y),(x+1,y),face(x,y),face(x,y-1)))
        if y+1<h:
            bonds.append(((x,y),(x,y+1),face(x,y),face(x-1,y)))
    # Four ends at a bond. Join them round vertices in counterclockwise order.
    ends = {v:[] for v in vertices}
    for i,(u,v,f,g) in enumerate(bonds):
        if u[1]==v[1]:
            ends[u].append((0,4*i+1,4*i))
            ends[v].append((2,4*i+2,4*i+3))
        else:
            ends[u].append((1,4*i,4*i+1))
            ends[v].append((3,4*i+3,4*i+2))
    corners = []
    for row in ends.values():
        row.sort()
        corners.extend((row[j-1][2],end[1]) for j,end in enumerate(row))
    assert sorted(e for pair in corners for e in pair)==list(range(4*len(bonds)))
    for states in product('ABJ',repeat=len(bonds)):
        links = list(corners)
        primal,dual = [],[]
        for i,(t,(u,v,f,g)) in enumerate(zip(states,bonds)):
            z = 4*i
            if t!='B': links.extend([(z,z+1),(z+2,z+3)])
            if t!='A': links.extend([(z,z+2),(z+1,z+3)])
            if t=='A': dual.append((f,g))
            if t=='B': primal.append((u,v))
        s = components(range(4*len(bonds)),links)
        assert s == components(vertices,primal)+components(faces,dual)-states.count('J')-1
    print(w,h,3**len(bonds),'assignments passed')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    for w,h in [(2,2),(2,3),(3,2)]:
        verify(w,h)
