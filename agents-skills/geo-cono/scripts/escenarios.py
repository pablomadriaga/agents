"""Suma unidades enteras por asignación exclusiva. Python 3.8+."""
import json, sys

def unico(pares):
    d = {}
    for k, v in pares:
        if k in d or not k.strip():
            raise ValueError("Clave vacía o duplicada")
        d[k] = v
    return d

def calcular(x):
    if set(x) != {"unidades", "reglas"}:
        raise ValueError("Se esperan unidades y reglas")
    u, reglas = x["unidades"], x["reglas"]
    if not isinstance(u, dict) or not u or not isinstance(reglas, dict) or len(reglas)<2:
        raise ValueError("Se necesitan unidades y al menos dos escenarios")
    zonas = set()
    total = 0
    for ident, fila in u.items():
        if not isinstance(fila,dict) or set(fila)!={"peso","posibles"}:
            raise ValueError("Se esperan peso y posibles")
        w, z = fila["peso"], fila["posibles"]
        if type(w)!=int or w<=0 or not isinstance(z,list) or any(not isinstance(a,str) or not a.strip() for a in z) or len(z)!=len(set(z)):
            raise ValueError("Peso entero positivo y lista de zonas distintas")
        zonas.update(z)
        total += w
    out = {}
    for nombre, asignacion in reglas.items():
        if not isinstance(asignacion,dict) or set(asignacion)!=set(u):
            raise ValueError("Cada regla debe declarar todos y solo los mismos IDs")
        t = dict.fromkeys(sorted(zonas),0)
        pendiente = 0
        for i, a in asignacion.items():
            if a is None:
                pendiente += u[i]["peso"]
            elif a not in u[i]["posibles"]:
                raise ValueError("Destino fuera del soporte de "+i)
            else:
                t[a] += u[i]["peso"]
        if sum(t.values())+pendiente!=total:
            raise ArithmeticError("Balance")
        out[nombre] = dict(zonas=t, sin_asignar=pendiente)
    extremos = {}
    for z in sorted(zonas):
        v = [r["zonas"][z] for r in out.values()]
        extremos[z] = [min(v),max(v)]
    return dict(total_observado=total, escenarios=out, rango_en_escenarios=extremos,
                cambian=[i for i in u if len({a[i] for a in reglas.values()})>1])

if __name__=="__main__":
    import sys
    if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv)!=2:
        raise SystemExit("Uso: python scripts/escenarios.py entrada.json")
    with open(sys.argv[1],encoding="utf-8-sig") as f:
        print(json.dumps(calcular(json.load(f,object_pairs_hook=unico)),ensure_ascii=False,indent=2))
