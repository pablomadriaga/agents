"""Moran global unilateral o transferencia extensiva. Ver references/INSTRUMENTOS.md."""
import argparse,sys,json,random,math
from pathlib import Path

def numero(x):
    if type(x) not in (int,float) or not math.isfinite(x):raise ValueError('Se espera número finito')
    return float(x)

def reparto(d):
    out={};v=set();total=0.;resto={}
    if not isinstance(d,list) or not d:raise ValueError('Lista vacía o inválida')
    for r in d:
        i=r['origen'];x=numero(r['cantidad'])
        if not isinstance(i,str) or not i.strip() or i in v or x<0:raise ValueError('Origen o cantidad inválida')
        v.add(i);total+=x
        w={k:numero(a) for k,a in r['pesos'].items()}
        s=math.fsum(w.values())
        if any(a<0 or not k.strip() for k,a in w.items()) or s>1+1e-12:raise ValueError('Pesos incompatibles con partición')
        resto[i]=max(0,1-s)*x
        for k,a in w.items():out[k]=out.get(k,0.)+a*x
    if not math.isclose(sum(out.values())+sum(resto.values()),total,rel_tol=2e-12):raise ValueError('Falla de conservación')
    return dict(destinos=out,remanente_por_origen=resto,total_original=total)

def moran(d):
    ids=sorted(d['valores']);w=d['pesos'];n=len(ids)
    if n<3 or set(w)!=set(ids):raise ValueError('Se necesitan al menos tres IDs coincidentes')
    x=[numero(d['valores'][i]) for i in ids];media=math.fsum(x)/n
    z=[a-media for a in x];ss=math.fsum(t*t for t in z)
    if not ss:raise ValueError('Sin variación')
    idx={k:i for i,k in enumerate(ids)};edges=[]
    for i in ids:
        fila=[]
        for j,a in w[i].items():
            a=numero(a)
            if a<0 or (a and i==j) or j not in idx:raise ValueError('Revisar matriz')
            if a:fila.append((idx[i],idx[j],a))
        if not fila:raise ValueError('Resolver islas antes del contraste')
        edges+=fila
    s=math.fsum(a for _,_,a in edges)
    def stat(t):return n*math.fsum(a*t[i]*t[j] for i,j,a in edges)/(s*ss)
    obs=stat(z);b=d['permutaciones'];seed=d['semilla']
    if type(b)!=int or b<1 or type(seed)!=int:raise ValueError('Sorteos positivos y semilla entera')
    rng=random.Random(seed);k=0
    for _ in range(b):
        rng.shuffle(z);v=stat(z)
        k+=v>=obs or math.isclose(v,obs,rel_tol=1e-12,abs_tol=1e-14)
    return dict(I=obs,esperanza=-1/(n-1),cola_superior=(k+1)/(b+1),extremos=k,permutaciones=b,semilla=seed,ids=ids,suma_pesos=s)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('modo',choices=['moran','reparto']);p.add_argument('archivo',type=Path);a=p.parse_args()
    try:print(json.dumps(dict(moran=moran,reparto=reparto)[a.modo](json.loads(a.archivo.read_bytes())),indent=2,allow_nan=False))
    except (KeyError,ValueError,TypeError,AttributeError,OSError,OverflowError) as e:sys.exit('Entrada inválida '+str(e))
