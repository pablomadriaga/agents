"""Búsqueda local. Solo abre el índice de términos hasta que se pide un pasaje."""
import argparse,math,json,re,unicodedata,sys
from pathlib import Path
from collections import defaultdict,Counter
D=Path(__file__).resolve().parents[1]
if sys.platform=='win32' and not str(D).startswith('\\\\?\\'):
    D=Path('\\\\?\\'+str(D))
STOP=set('el la los las un una uno unas unos de del al a y en e o por para por que como con sin se si su sus cuando hay tengo puede son es mi mis quiero necesito sobre desde entre este esta estos estas ese esa eso lo me nos ya mas mucho muy hacer cual cuales debo deberia the and or for what how with do is i it to una cada antes despues donde porque ahora solo mismo'.split())
familias="""cayó caída bajó faltan incompleta pérdidas cobertura hueco desapareció
cambié sustituir reemplazo recambio cambio sustitución reemplazar
releer reprocesar recalcular recálculo dependientes
lector extractor parser lectura
revertir reversión rollback deshacer retorno
agrupar agrupamiento clúster clustering segmentar
anomalía atípico raro rareza outlier extraño
registrar captura recolectar adquirir adquisición
conjuntos coocurrencia juntas juntos asociación
denominador universo cobertura población
actualización reciente novedad vigencia
trazabilidad procedencia linaje origen
geografía espacial geoespacial territorial
barrios municipio límites superponer cruces intersección
equipo dispositivo sensor instrumento
evidencia prueba comprobar verificar validar validación
alternativa comparar rival opción
separar dividir extraer límites modularidad
publicar desplegar despliegue versiones
datos base persistencia escritura
importador importación trabajador lote proceso
sitio web portada interfaz diseño
dirección estética visual identidad arte
animar animación movimiento transición gesto
luz iluminación sombra
móvil pantalla responsive teléfono
votar voto preferencias preferir potencia
estudio ensayo histórico antecedente evidencia
guardar guardado confirmar confirmación escritura
volver regresar recuperar retorno
foco atención encuadre composición"""
def tokens(s):
    t=unicodedata.normalize('NFKD',s.casefold()).encode('ascii','ignore').decode()
    return [x[:-2] if len(x)>6 and x.endswith(('ores','ales','ones')) else x[:-1] if len(x)>4 and x.endswith('s') else x for x in re.findall('[a-z0-9]+',t) if x not in STOP and len(x)>1]
def construir(docs):
    idx=defaultdict(list);meta=[]
    for rec,title,keys,body in docs:
        i=len(meta);meta.append(rec)
        a,b,c=map(lambda s:Counter(tokens(s)),(title,keys,body))
        length=sum(c.values())
        for w in a.keys()|b.keys()|c.keys():
            score=4*(w in a)+2.6*(w in b)+1.8*c[w]/(c[w]+.65+.35*length/160)
            idx[w].append([i,round(score,3)])
    return dict(pasajes=meta,terminos=dict(sorted(idx.items())))
def buscar(ix,q,k=5):
    meta=ix['pasajes'];idx=ix['terminos']
    hits=defaultdict(float);seen=defaultdict(set);query=set(tokens(q));exp={}
    for group in familias.splitlines():
        g=set(tokens(group))
        if query&g:exp.update(dict.fromkeys(g,.22))
    exp.update(dict.fromkeys(query,1))
    for w,weight in exp.items():
        rows=idx.get(w,[])
        idf=math.log(1+(len(meta)+1)/(len(rows)+1))
        for i,score in rows:
            hits[i]+=score*weight*idf
            if w in query:seen[i].add(w)
    for i,r in enumerate(meta):
        if q.casefold() in (r['id'].casefold(),r['archivo'].casefold()):hits[i]+=10000;seen[i].add(q)
    ranked=sorted(seen,key=lambda i:(-hits[i]*(1+.16*len(seen[i]))*(1.19 if meta[i]['tipo']=='guía' else 1),meta[i]['id']))
    out=[];files=set()
    for i in ranked:
        if meta[i]['archivo'] in files:continue
        files.add(meta[i]['archivo']);out.append(dict(meta[i],coinciden=sorted(seen[i])))
        if len(out)==k:break
    return out
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('consulta',nargs='+');p.add_argument('-k',type=int,default=5);p.add_argument('--json',action='store_true');p.add_argument('--leer',action='store_true',help='Exige ID exacto')
    a=p.parse_args();q=' '.join(a.consulta)
    ix=json.loads((D/'references/terminos.json').read_bytes())
    if a.leer:
        r=next((r for r in ix['pasajes'] if r['id']==q),None)
        if not r:sys.exit('Se requiere ID exacto')
        print('\n'.join((D/r['archivo']).read_text(encoding='utf8').splitlines()[r['desde']-1:r['hasta']]));return
    hits=buscar(ix,q,max(1,min(a.k,50)))
    if a.json:print(json.dumps(hits,ensure_ascii=False));return
    if not hits:print('Sin coincidencias. Probá el objeto o la decisión en references/MAPA.md. Si falta evidencia, registrá el límite.');return
    for r in hits:print(f"{r['id']} | {r['titulo']} | {r['archivo']} (líneas {r['desde']}-{r['hasta']})")
if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    main()
