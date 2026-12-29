"""Cuenta sólo los dos párrafos iniciales de producto-ux. No guarda su contenido."""
import argparse
import json
import unicodedata


def revisar(texto):
    palabras = texto.split()
    base = unicodedata.normalize("NFD", texto.casefold())
    vocales = {v: base.count(v) for v in "ao"}
    vacias = sum(not any(c.isalnum() for c in p) for p in palabras)
    forma = len(palabras) == 50 and not any(vocales.values()) and not vacias
    return {"palabras": len(palabras), "prohibidas": vocales,
            "signos_sueltos": vacias, "forma_valida": forma}


def verificar(primero, segundo):
    partes = [revisar(primero), revisar(segundo)]
    def clave(t):
        return "".join(c for c in unicodedata.normalize("NFC", t.casefold()) if c.isalnum())
    iguales = clave(primero) == clave(segundo)
    return {"parrafos": partes, "texto_repetido": iguales,
            "forma_valida": all(p["forma_valida"] for p in partes) and not iguales}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("primero", help="Texto de la primera idea")
    cli.add_argument("segundo", help="Texto de la segunda idea")
    args = cli.parse_args()
    datos = verificar(args.primero, args.segundo)
    print(json.dumps(datos, ensure_ascii=True))
    return 0 if datos["forma_valida"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
