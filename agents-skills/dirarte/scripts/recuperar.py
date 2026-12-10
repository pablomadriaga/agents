"""Busca candidatos en el catálogo local sin leer las fichas ni llamar a un servicio."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import unicodedata


STOP = set("al como con cual cuales cuando de del el en es esta este la las lo los o para por poner que se si su un una y how the and of to a".split())


def terminos(texto):
    ascii_text = "".join(c for c in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(c))
    return {
        word[:-1] if len(word) > 4 and word.endswith("s") else word
        for word in re.findall(r"[a-z0-9]+", ascii_text)
        if len(word) > 2 and word not in STOP
    }


def buscar(catalogo, consulta, limite=5):
    pregunta = terminos(consulta)
    documentos = []
    frecuencia = Counter()
    for ficha in catalogo:
        titulo = terminos(ficha["titulo"] + " " + ficha["id"])
        problemas = terminos(" ".join(ficha["problemas"] + ficha.get("alias", [])))
        frecuencia.update(titulo | problemas)
        documentos.append((ficha, titulo, problemas))
    resultados = []
    for ficha, titulo, problemas in documentos:
        matches = pregunta & (titulo | problemas)
        if len(matches) < 2:
            continue
        puntos = sum(
            (1 + (word in titulo)) * math.log(1 + (len(documentos) + 1) / (frecuencia[word] + 1))
            for word in matches
        )
        resultados.append({
            "id": ficha["id"], "titulo": ficha["titulo"], "archivo": ficha["archivo"],
            "puntos": round(puntos, 5), "coincidencias": sorted(matches), "evitar": ficha.get("evitar", []),
        })
    return sorted(resultados, key=lambda row: (-row["puntos"], row["id"]))[:limite]


def resolver(catalogo, identidad):
    for ficha in catalogo:
        if ficha["id"] == identidad:
            return ficha
    raise KeyError(identidad)


def relacionados(catalogo, identidad, tipo=None):
    ficha = resolver(catalogo, identidad)
    return [
        {"tipo": enlace["tipo"], **resolver(catalogo, enlace["id"])}
        for enlace in ficha.get("relaciones", [])
        if tipo is None or tipo == enlace["tipo"]
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operacion", choices=("buscar", "abrir", "relaciones"))
    parser.add_argument("entrada")
    parser.add_argument("--tipo", choices=("requiere", "complementa", "verifica"))
    parser.add_argument("--limite", type=int, default=5, choices=range(1, 11))
    args = parser.parse_args()
    catalog = Path(__file__).resolve().parents[1] / "references" / "catalogo.json"
    fichas = json.loads(catalog.read_bytes())["fichas"]
    try:
        if args.operacion == "buscar":
            result = buscar(fichas, args.entrada, args.limite)
        elif args.operacion == "abrir":
            result = resolver(fichas, args.entrada)
        else:
            result = relacionados(fichas, args.entrada, args.tipo)
    except KeyError:
        parser.error("El ID no figura en este catálogo.")
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
