"""Comprueba registros de producto-ux sin modificar archivos ni aprobar el diseño."""
import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
import sys
import unicodedata

VERSION = 1
MAXIMO = 2_000_000
ETAPAS = {e["id"]: e for e in json.loads(
    Path(__file__).with_name("etapas.json").read_text(encoding="utf-8"))}
TIPOS = {"documento", "inspeccion", "simulacion", "ejecucion",
         "observacion", "devolucion", "seguimiento"}
# Etapa en la que los dos casos deben estar respaldados por la fuente apropiada.
ALCANCES = {
    "diseno": (None, TIPOS),
    "uso": ("05", {"ejecucion", "observacion"}),
    "comprension": ("08", {"observacion"}),
    "agrado": ("09", {"devolucion"}),
    "mejora": ("08", {"observacion"}),
    "impacto": ("10", {"seguimiento"}),
}
VACIOS = {"", "n a", "na", "sin datos", "sin evidencia", "no aplica", "por definir",
          "pendiente", "ok", "todo", "tbd", "ninguno", "ninguna", "prueba", "ejemplo",
          "por verificar", "sin verificar", "a verificar", "a confirmar", "por confirmar",
          "pendiente de verificar", "pendiente de prueba", "a determinar", "sin comprobar",
          "sin datos todavía", "por completar", "por comprobar", "sin determinar"}


def exigir(valor, motivo):
    if not valor:
        raise ValueError(motivo)


def normal(s):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", s).casefold()))


def texto(s, campo):
    exigir(type(s) is str and normal(s) not in VACIOS and len(set(normal(s))) >= 3,
           "Falta contenido concreto en " + campo)
    return s.strip()


def objeto(pares):
    datos = {}
    for clave, valor in pares:
        exigir(clave not in datos, "Campo JSON duplicado: " + clave)
        datos[clave] = valor
    return datos


def leer(ruta):
    exigir(ruta.is_file() and 0 < ruta.stat().st_size <= MAXIMO,
           "Archivo ausente, vacío o demasiado grande: " + ruta.name)
    datos = ruta.read_bytes()
    exigir(b"\0" not in datos, "Se necesita texto UTF-8")
    return datos


def json_seguro(datos):
    return json.loads(datos.decode("utf-8-sig"), object_pairs_hook=objeto,
                      parse_constant=lambda c: exigir(False, "Número inválido: " + c))


def fuente(registro, ruta):
    nombre = texto(registro["archivo"], "archivo")
    partes = PureWindowsPath(nombre)
    exigir(not partes.anchor and ".." not in partes.parts and ":" not in nombre
           and not Path(nombre).is_absolute(), "Se requiere una ruta relativa interna")
    archivo = (ruta.parent / nombre).resolve(strict=True)
    exigir(archivo.is_relative_to(ruta.parent) and not archivo.samefile(ruta),
           "La fuente debe pertenecer al expediente y ser distinta del registro")
    exigir(archivo.suffix.lower() in {".txt", ".md", ".json", ".csv", ".tsv", ".jsonl"},
           "Usá una fuente de texto permitida")
    datos = leer(archivo)
    exigir(hashlib.sha256(datos).hexdigest() == registro["sha256"],
           "La huella no coincide con " + archivo.name)
    return datos


def plan(etapas, hasta, alcance):
    ids = list(ETAPAS) if etapas == "todas" else etapas.split(",")
    exigir(ids and all(i in ETAPAS for i in ids) and sorted(set(ids)) == ids,
           "Etapas desconocidas, duplicadas o desordenadas")
    ancla = ALCANCES[alcance][0]
    exigir(ancla is None or ancla in ids, "El alcance exige la etapa " + str(ancla))
    if hasta is not None:
        exigir(hasta in ids, "El límite debe ser una etapa solicitada")
        ids = ids[:ids.index(hasta) + 1]
    return ids


def plantilla(caso, alcance, ids):
    caso_prueba = dict(tipo="", archivo="", sha256="", linea=0, esperado="", observado="")
    pasos = [dict(id=i, prueba=ETAPAS[i]["prueba"], supuesto="", fuera="", rival="",
                  base=caso_prueba.copy(), contraste=caso_prueba.copy(), hallazgo="",
                  decision="", limite="", estado="pendiente", criticos=[], faltantes=[])
             for i in ids]
    datos = dict(version=VERSION, caso=caso, alcance=alcance, etapas=pasos)
    if alcance == "mejora":
        datos["comparacion"] = dict(archivo="", sha256="")
    return datos


def estructura(actual, esperado, donde="registro"):
    exigir(type(actual) is type(esperado), "Tipo incorrecto en " + donde)
    if isinstance(esperado, dict):
        exigir(actual.keys() == esperado.keys(),
               "Campos distintos en " + donde + ": " + ", ".join(sorted(actual.keys() ^ esperado.keys())))
        for k, v in esperado.items():
            estructura(actual[k], v, donde + "." + k)
    elif isinstance(esperado, list) and esperado:
        exigir(len(actual) == len(esperado), "Faltan o sobran etapas en el plan")
        for a, b in zip(actual, esperado):
            estructura(a, b, donde + "." + b["id"])


def observar(prueba, ruta, permitidos, usados, caso):
    tipo = prueba["tipo"]
    exigir(tipo in permitidos, "La evidencia no corresponde al alcance. Se admite " +
           ", ".join(sorted(permitidos)))
    datos = fuente(prueba, ruta)
    lineas = datos.decode("utf-8-sig").splitlines()
    pos = prueba["linea"]
    exigir(lineas[:2] == ["origen=" + tipo, "caso=" + caso],
           "El origen o caso del acta no coincide con el registro")
    exigir(3 <= pos <= len(lineas), "Línea de resultado inexistente o de cabecera")
    literal = lineas[pos-1].strip()
    real = texto(prueba["observado"], "observado")
    previsto = texto(prueba["esperado"], "esperado")
    exigir(literal == real, "La observación no coincide con la línea completa")
    exigir(previsto == real, "El resultado se aparta del esperado. Revisar y repetir")
    clave = normal(real)
    exigir(clave not in usados, "La misma observación no acredita dos casos")
    usados.add(clave)
    return tipo


def comparar(registro, ruta):
    # Se admite sólo este desenlace binario. Otras métricas requieren revisión específica.
    d = json_seguro(fuente(registro["comparacion"], ruta))
    grupo = dict(intentos=0, correctos_sin_ayuda=0, asistidos=0, abandonos=0, errores=0, criticos=0)
    estructura(d, dict(caso="", tarea="", metodo="", referencia=grupo, alternativa=grupo), "comparación")
    exigir(d["caso"] == registro["caso"], "La comparación pertenece a otro caso")
    texto(d["tarea"], "tarea")
    texto(d["metodo"], "método de comparación")
    a, b = d["referencia"], d["alternativa"]
    for g in (a, b):
        exigir(g["intentos"] > 0 and min(g.values()) >= 0, "Conteos o denominador inválidos")
        exigir(sum(g[k] for k in ("correctos_sin_ayuda", "asistidos", "abandonos", "errores"))
               == g["intentos"], "Los desenlaces no cubren todos los intentos")
        exigir(g["criticos"] <= g["intentos"], "Conteo crítico imposible")
    exigir(b["criticos"] == 0, "Fallo crítico en la alternativa")
    exigir(b["correctos_sin_ayuda"] * a["intentos"] > a["correctos_sin_ayuda"] * b["intentos"],
           "No aumentó la proporción de aciertos sin ayuda")


def verificar(ruta, caso, alcance, plan_completo, ids):
    ruta = ruta.resolve(strict=True)
    registro = json_seguro(leer(ruta))
    modelo = plantilla(caso, alcance, plan_completo)
    estructura(registro, modelo)
    for k in ("version", "caso", "alcance"):
        exigir(registro[k] == modelo[k], "No coincide " + k)
    for e, patron in zip(registro["etapas"], modelo["etapas"]):
        exigir((e["id"], e["prueba"]) == (patron["id"], patron["prueba"]),
               "Secuencia o prueba distintas del plan solicitado")
    usados = set()
    ancla, admitidos = ALCANCES[alcance]
    for e in registro["etapas"][:len(ids)]:
        i = e["id"]
        try:
            exigir(e["estado"] == "sostenido", "Estado pendiente o en revisión")
            exigir(not e["criticos"] and not e["faltantes"], "Hay fallos o evidencia pendiente")
            campos = ("supuesto", "fuera", "rival", "hallazgo", "decision", "limite")
            frases = {normal(texto(e[c], c)) for c in campos}
            exigir(len(frases) == len(campos), "Control copiado entre campos")
            for k in ("base", "contraste"):
                observar(e[k], ruta, admitidos if i == ancla else TIPOS, usados, caso)
            if i == ancla and alcance == "mejora":
                comparar(registro, ruta)
        except (ValueError, KeyError, TypeError, OSError) as error:
            raise ValueError(f"Etapa {i}: {error}") from error
    estado = "Parcial" if ids != plan_completo else "Registro consistente"
    print(f"{estado} · {caso} · {alcance} · {','.join(ids)}")
    print("Revisá la fuente, la interpretación y las voces ausentes. No acredita validez humana ni causalidad.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    cli = argparse.ArgumentParser(description=__doc__)
    acciones = cli.add_subparsers(dest="accion", required=True)
    for nombre in ("iniciar", "verificar"):
        p = acciones.add_parser(nombre)
        p.add_argument("--caso", required=True)
        p.add_argument("--alcance", choices=tuple(ALCANCES), required=True)
        p.add_argument("--etapas", default="todas")
        if nombre == "verificar":
            p.add_argument("registro", type=Path)
            p.add_argument("--hasta")
    h = acciones.add_parser("huella")
    h.add_argument("archivo", type=Path)
    args = cli.parse_args()
    try:
        if args.accion == "huella":
            print(hashlib.sha256(leer(args.archivo)).hexdigest())
            return 0
        caso = texto(args.caso, "caso")
        exigir(len(caso.splitlines()) == 1, "El identificador debe ocupar una sola línea")
        ids = plan(args.etapas, None, args.alcance)
        if args.accion == "iniciar":
            print(json.dumps(plantilla(caso, args.alcance, ids), ensure_ascii=False, indent=2))
        else:
            verificar(args.registro, caso, args.alcance, ids,
                      plan(args.etapas, args.hasta, args.alcance))
        return 0
    except (ValueError, OSError, RuntimeError, TypeError, KeyError, RecursionError) as error:
        print(f"Sin cierre · {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
