"""Controles descriptivos. Uso y esquemas en references/INSTRUMENTOS.md."""
import argparse,json,sys
from collections import Counter
from pathlib import Path

def medir(m,rows):
    if not isinstance(rows,list) or not rows:raise ValueError('Se necesita una lista no vacía')
    visto=set(); por={}; total=Counter(); alertas=[]
    for r in rows:
        i=r['id']; e=r['estrato']
        if not isinstance(i,str) or not i.strip() or i in visto: raise ValueError('Identidad vacía o repetida')
        if not isinstance(e,str) or not e.strip(): raise ValueError('Falta estrato')
        visto.add(i)
        if m=='reglas':
            a,b=r['a'],r['b']
            if any(x is not None and type(x)!=bool for x in (a,b)):raise ValueError('Se espera booleano o null')
            k='desconocida' if None in (a,b) else ('ambas' if a and b else 'solo_a' if a else 'solo_b' if b else 'ninguna')
        elif m=='pares':
            a,b,c=r['control'],r['candidata'],r['critico']
            if any(type(x)!=bool for x in (a,b,c)):raise ValueError('Fijá el criterio de ausencia y codificá aciertos booleanos')
            k=('ambos' if b else 'perdida') if a else ('rescate' if b else 'fallo_comun')
            if c and not b: alertas.append(dict(id=i,estrato=e,motivo=k))
        else:raise ValueError(m)
        total[k]+=1;por.setdefault(e,Counter())[k]+=1
    def div(x,y):return x/y if y else None
    def resumen(c):
        n=sum(c.values())
        if m=='pares':return dict(n=n,**{k:c[k] for k in ['ambos','fallo_comun','rescate','perdida']},mejora=div(c['rescate']-c['perdida'],n))
        n-=c['desconocida'];j=c['ambas'];a=j+c['solo_a'];b=j+c['solo_b']
        return dict(observadas=n,**{k:c[k] for k in ['desconocida','ambas','solo_a','solo_b','ninguna']},soporte=div(j,n),base=div(b,n),confianza=div(j,a),elevacion=div(j*n,a*b),exceso=div(j*n-a*b,a*n))
    return dict(total=resumen(total),estratos={e:resumen(c) for e,c in por.items()},fallos_criticos_candidata=alertas)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('modo',choices=['reglas','pares']);p.add_argument('archivo',type=Path);a=p.parse_args()
    try:print(json.dumps(medir(a.modo,json.loads(a.archivo.read_bytes())),indent=2))
    except (KeyError,ValueError,TypeError,OSError) as e:sys.exit('Entrada inválida '+str(e))
