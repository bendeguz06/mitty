import json
from ktools import *
t=json.load(open('../../lean/core-poly.target.json'))
st=t['statement']; body=st.split('→')[-1].strip()
assert body.startswith('0 ≤ ')
F=body[4:].strip()
e=parse(F)
print(e[0])
Wl=e[1][1][1]  # sub(pow(W,3), ...)
print(len(real(Wl)), len(render(Wl,{v:i for i,v in enumerate('rp a b q g'.split())})))
