"""Localizador de guías de producto por vocabulario cotidiano. Sólo biblioteca estándar."""
from pathlib import Path
import json
import re
import sys
import unicodedata


def normalizar(s):
    s = unicodedata.normalize("NFKD", s.casefold())
    return " ".join(re.findall(r"[a-z0-9]+", "".join(c for c in s if not unicodedata.combining(c))))


def coincidencias(consulta, frases):
    return {f for f in map(normalizar, frases) if f" {f} " in consulta}


def buscar(texto, etapas):
    consulta = " " + normalizar(texto) + " "
    # Desambiguar la sigla inglesa cuando aparece en minúsculas dentro de una frase.
    rice_es_metodo = (consulta == " rice " or re.search(r"\bRICE\b", texto)
                      or re.search(r"\b(compar\w*|prioriz\w*|metodo|impacto|kano|cost of delay)\b",
                                   consulta))
    respuestas = []
    for ficha in etapas:
        aciertos = coincidencias(consulta, ficha["frases"])
        if consulta.strip() in map(normalizar, ficha.get("consultas_completas", [])):
            aciertos.add(consulta.strip())
        metodos = []
        for metodo in ficha.get("metodos", []):
            nombre = metodo["nombre"]
            pistas = coincidencias(consulta, metodo["frases"])
            if nombre != "RICE" or rice_es_metodo:
                pistas.update(coincidencias(consulta, [nombre]))
            if pistas:
                metodos.append(metodo)
                aciertos.update(pistas)
        if aciertos:
            peso = sum(1 + len(f.split()) for f in aciertos)
            resultado = dict(ficha, metodos=metodos)
            respuestas.append((-peso, ficha["id"], resultado, sorted(aciertos)))
    orden = sorted(respuestas, key=lambda r: (not r[2]["metodos"], r[0], r[1]))
    return [r for i, r in enumerate(orden) if i < 3 or r[2]["metodos"]]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    datos = json.loads(Path(__file__).with_name("etapas.json").read_text(encoding="utf-8"))
    resultado = buscar(" ".join(sys.argv[1:]), datos)
    for _, etapa, ficha, pistas in resultado:
        print(etapa, ficha["pregunta"], "Coincidencias:", ", ".join(pistas))
        print("  ", ficha["guia"], "·", ficha["ejemplo"])
        for metodo in ficha["metodos"]:
            print("  ", metodo["nombre"], "·", metodo["guia"])
    if not resultado:
        print("Sin coincidencia directa. Revisá references/INDICE.md por la decisión que falta.")
    print("Elegí por intención. Si hay varias causas, empezá por la que afecta a las demás.")


if __name__ == "__main__":
    main()
