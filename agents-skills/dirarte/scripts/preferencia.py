"""Potencia binomial exacta unilateral, fija y condicional en votos decisivos independientes."""
from pathlib import Path
import math,json,sys,argparse
def distrib(n,p):
    # Recurrencia relativa a la moda, normalizada para no perder colas al arrancar en cero.
    m=int((n+1)*p);f=[0.]*(n+1);f[m]=1.
    for k in range(m,0,-1):f[k-1]=f[k]*k/(n-k+1)*((1-p)/p)
    for k in range(m,n):f[k+1]=f[k]*(n-k)/(k+1)*(p/(1-p))
    s=math.fsum(f);return [v/s for v in f]
def calcular(d):
    n=d['decisivos'];p=d['p_nula'];q=d['p_alternativa'];a=d['alfa']
    if type(n)!=int or not 1<=n<=1000000 or any(type(x) not in (int,float) or not 0<x<1 for x in (p,q,a)) or q<=p:raise ValueError('Requiere 1..1000000 decisivos, 0<p_nula<p_alternativa<1 y 0<alfa<1')
    f=distrib(n,p);g=distrib(n,q);k=n+1;tail=0.
    while k>0 and (tail+f[k-1]<=a or math.isclose(tail+f[k-1],a,rel_tol=1e-13)):
        k-=1;tail+=f[k]
    r=dict(decisivos=n,minimo=k if k<=n else None,alfa_efectiva=tail,potencia=math.fsum(g[k:]))
    if 'favor' in d:
        v=d['favor']
        if type(v)!=int or not 0<=v<=n:raise ValueError('Votos inválidos')
        r['cola_superior']=math.fsum(f[v:])
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archivo',type=Path);a=p.parse_args()
    try:print(json.dumps(calcular(json.loads(a.archivo.read_bytes())),indent=2))
    except (ValueError,TypeError,KeyError,OSError) as e:sys.exit('Entrada inválida '+str(e))
