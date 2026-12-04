from decimal import Decimal as Dm, getcontext
getcontext().prec=80
PI=Dm('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899')
Om=Dm(1)
def quants(D,r,a,l):
    Xi=1-a*a/(l*l)
    m=(r*r+a*a)*(1+r*r/(l*l))*r**(D-5)/2
    M=m*Om/(4*PI*Xi**2)*(1+Dm(D-4)/2*Xi)
    J=m*a*Om/(4*PI*Xi**2)
    S=Om/(4*Xi)*(r*r+a*a)*r**(D-4)
    P=Dm((D-1)*(D-2))/(16*PI*l*l)
    return M,S,J,P
def jac(D,x,idx,h=Dm('1e-25')):
    rows=[]
    cols=[]
    for k in range(3):
        xp=list(x); xm=list(x); xp[k]+=h; xm[k]-=h
        qp=quants(D,*xp); qm=quants(D,*xm)
        cols.append([(qp[i]-qm[i])/(2*h) for i in range(4)])
    return [[cols[k][i] for k in range(3)] for i in range(4)]
def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
for D in [5,6,7,9]:
  for (r,a) in [(Dm(1),Dm(10)),(Dm('0.7'),Dm('1.3'))]:
    for l in [Dm(10)**6, Dm(10)**9]:
        Jm=jac(D,[r,a,l],None)
        M,S,J,P=0,1,2,3
        V=det3([Jm[M],Jm[S],Jm[J]])/det3([Jm[P],Jm[S],Jm[J]])
        A=Om*(r*r+a*a)*r**(D-4)
        eq50=A*r/(D-1)*(1+a*a/((D-2)*r*r))
        cgkp=A*r/(D-1)*(1+(1+r*r/(l*l))*a*a/((D-2)*r*r*(1-a*a/(l*l))))
        print(D,r,a,'l=1e%d'%(len(str(int(l)))-1),'V/eq50=',str(V/eq50)[:22],' V/CGKP=',str(V/cgkp)[:22])
    # flat: first-law temperature at fixed J (2 vars r,a)
    def flat(rr,aa):
        mu=(rr*rr+aa*aa)*rr**(D-5)
        return (Om*(D-2)/(16*PI)*mu, Om/4*(rr*rr+aa*aa)*rr**(D-4), Om/(8*PI)*mu*aa)
    h=Dm('1e-30')
    d=[[ (flat(r+h,a)[i]-flat(r-h,a)[i])/(2*h), (flat(r,a+h)[i]-flat(r,a-h)[i])/(2*h)] for i in range(3)]
    T=(d[0][0]*d[2][1]-d[0][1]*d[2][0])/(d[1][0]*d[2][1]-d[1][1]*d[2][0])
    Tp=((D-3)*r*r+(D-5)*a*a)/(4*PI*r*(r*r+a*a))
    print('   T_firstlaw/T_paper=',str(T/Tp)[:22], ' J flat check (2/(D-2))Ma ratio=', str(flat(r,a)[2]/(Dm(2)/(D-2)*flat(r,a)[0]*a))[:10])
