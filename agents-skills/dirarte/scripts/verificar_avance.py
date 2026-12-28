"""Comprobación local de Dirarte. Solo 'verificar' con código 0 acredita el registro."""
import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
import sys
import unicodedata

EDICION = "3.9.4"
NORMAS = {
    "SKILL.md": "80e5c7698a8ee5d03c46db549de9930bc654aa5540925cff43afb0b07d7ce3ea",
    "references/biblioteca/motion/escenas/ejemplos/escena/contraste.md": "d6b395d54f72dfb3b1fffb860cdd790627758972cf7b8f9962f504bf2cc9265c",
    "references/biblioteca/produccion/modos-y-calidad.md": "585fed7a509c1929bb3ee58dd3a16ec5a030042c03c0cd3d76a74b6c081515c4",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/01-punto-de-partida.md": "50b6b82d3c4d1801ce5a6d98ff5ffbafc55689a60b3e272b4130cdf71079fdcf",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/02-herramientas-y-cuentas.md": "8c9ef767e3aec353beaf52ab5a0f7ce776cf209a5f7f1e1dadf93e628cf2ac9a",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/03-referencias-y-apuesta-visual.md": "615c68d8fac00942d6906896b24da4f02c505ae36ae2c857a3cf03e422286428",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/04-composicion.md": "b328fa2f27a99e137337142fbb622aba26666c27f69445fbae2a0fff719e2f9a",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/05-activos-y-material.md": "e878ae1750b0252d067ae5cf5e3028e62c24f93b65535476030bbdacff86ce6b",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/06-interaccion-y-movimiento.md": "e90a026f191c7b6bf1f07fa8c81fba0695b9adc898809a797ae4ee677950d0f0",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/07-montaje.md": "0a4966e409233889a77432ef25421c6dc986f0c3dafa1adc8ea3e42c190a021b",
    "references/biblioteca/arte/direccion/metodo/etapas/01-a-08/08-revision-y-entrega.md": "c376a8270873c948df21b35bb40e6291e3dd9f6e38a29a455ed9414f5f7b4a3a",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/09-segunda-apuesta.md": "e6c5d7124cc0fc36aee6768517f43f418c3d5c34bd928ea0ee2eebb6fbffd2fa",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/10-tratamiento-editorial.md": "1ec84b31710b95439d5e01cba0c79030140b891619af18ccf6561a8ee0d9bace",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/11-escena-cinematografica.md": "d08bf18b53d41af9358a16fb788c427985c185b28b3706509b46806323cf2cfc",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/12-situaciones-de-uso-dificiles.md": "7943ba512c1480ccdc28c04ed3c8925f17b4e9da1e38abe38f79888b66194448",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/13-rendimiento-y-variantes.md": "1daf5cb905f2b87acb8fbe7a87bbd26b0c3ab66cd947d0b591e1c7bbd4b252e6",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/14-sistema-de-diseno.md": "b710e069f8f4c14bf23bc8d6be3b57feae4dca031eb2e47c6675d5328c95b593",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/15-evaluacion.md": "81b3d3137ff1f433df541aa9ed9461ae28d4ae73c53227403726b3fab6fa8a31",
    "references/biblioteca/arte/direccion/metodo/etapas/09-a-16/16-entrega-ampliada.md": "2b1892eddc2b5b4164938aea354e723c8c70addd8e0323f369e4ca252a5dfbf7"
}
EJES = ("atencion", "expectativa", "curiosidad", "comprension")
META = ("plan.json", "criterios.json", "registro.json")


class Bloqueo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Bloqueo(causa)


def huella(datos):
    return hashlib.sha256(datos).hexdigest()


def integridad():
    raiz = Path(__file__).resolve().parents[1]
    for nombre, aprobado in NORMAS.items():
        contenido = (raiz / nombre).read_bytes().replace(b"\r\n", b"\n")
        exigir(huella(contenido) == aprobado, f"instrucción distinta de la revisada en {nombre}")


def unico(pares):
    obj = {}
    for k, v in pares:
        exigir(k not in obj, f"clave duplicada {k}")
        obj[k] = v
    return obj


def leer(ruta):
    exigir(ruta.is_file(), f"falta {ruta.parent.name}/{ruta.name}")
    datos = ruta.read_bytes()
    obj = json.loads(datos.decode("utf-8-sig"), object_pairs_hook=unico)
    exigir(type(obj) is dict, f"{ruta.name} debe ser un objeto")
    return obj, huella(datos)


def campos(obj, nombres, lugar):
    exigir(type(obj) is dict, f"{lugar} sin datos")
    diferencia = set(obj) ^ set(nombres)
    exigir(not diferencia, f"{lugar}, faltan o sobran campos {sorted(diferencia)}")


def normal(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", s.casefold()) if not unicodedata.combining(c))
    return " ".join(re.findall(r"[^\W_]+", s))


def texto(s, lugar, minimo=3):
    exigir(type(s) is str, f"{lugar} exige texto")
    valor = normal(s)
    exigir(len(valor) >= minimo and not re.fullmatch(
        r"(?:ok|si|no|true|false|aprobado|rechazado|todo bien|revisa que quede bien|"
        r"pendiente|por completar|completar|sin evidencia|sin datos|todo|tbd|"
        r"prueba|ejemplo|placeholder|null|ninguno|n a|no aplica|nada|x+|test)", valor),
        f"{lugar} vacío o genérico")
    return valor


def identificador(s):
    exigir(type(s) is str and re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", s), f"identificador inválido {s!r}")


def archivo(directorio, nombre):
    # También rechazar rutas Windows si el registro se comprueba en otro sistema.
    exigir(type(nombre) is str and nombre and "\\" not in nombre and ":" not in nombre
           and not PureWindowsPath(nombre).drive and not nombre.startswith("/")
           and all(p not in ("", ".", "..") and p.rstrip(" .") == p for p in nombre.split("/")),
           f"ruta inválida {nombre!r}")
    raiz = directorio.resolve(strict=True)
    actual = raiz
    for parte in nombre.split("/"):
        actual = actual / parte
        exigir(not actual.is_symlink() and not getattr(actual, "is_junction", lambda: False)(),
               f"enlace no permitido {nombre}")
    exigir(actual.resolve().is_relative_to(raiz), f"ruta fuera de la etapa {nombre}")
    return actual


def inventario(plan, n, anteriores):
    campos(plan, ("proyecto", "edicion", "etapa", "camino", "decisiones", "escenas"), "plan")
    identificador(plan["proyecto"])
    identificador(plan["edicion"])
    exigir(type(plan["etapa"]) is int and plan["etapa"] == n, "etapa incorrecta")
    exigir(plan["camino"] in list("ABCDE"), "falta el camino elegido")
    for campo in ("decisiones", "escenas"):
        exigir(type(plan[campo]) is dict and plan[campo], f"faltan {campo}")
        for clave in plan[campo]:
            identificador(clave)
    if n in (8, 16):
        faltan = anteriores - set(plan["escenas"])
        exigir(not faltan, f"escenas omitidas en la entrega {sorted(faltan)}")
    ids = [f"etapa/R{n:02}"]
    for clave, decision in plan["decisiones"].items():
        texto(decision, clave, 10)
        ids.append("decision/" + clave)
    for nombre, escena in plan["escenas"].items():
        campos(escena, ("accion", "movimientos", "entradas", "omitir"), nombre)
        texto(escena["accion"], nombre, 10)
        mov = escena["movimientos"]
        exigir(type(mov) is list and len({texto(m, nombre, 5) for m in mov}) == len(mov) >= 2,
               f"{nombre} necesita al menos dos movimientos distintos")
        rutas = escena["entradas"]
        exigir(type(rutas) is list and rutas and all(r in ("directa", "explorar") for r in rutas)
               and len(set(rutas)) == len(rutas), f"{nombre} sin entradas válidas")
        omitir = escena["omitir"]
        exigir(type(omitir) is dict and set(omitir) <= set(EJES), f"{nombre} excluye un control obligatorio")
        for eje, motivo in omitir.items():
            texto(motivo, f"{nombre}/{eje} sin justificación", 18)
        ejes = ["relacion", "pertinencia", *(e for e in EJES if e not in omitir), *rutas]
        if n == 6:
            ejes += ["interrupcion"]
        if n == 7:
            ejes += ["vuelta"]
        if n in (8, 16):
            ejes += ["ruptura", "cambio-soporte", "apagado", "expresiva", "reducido"]
        ids.extend(f"escena/{nombre}/{eje}" for eje in ejes)
    return ids


def escribir(ruta, obj):
    # Un borrador nuevo nunca pisa una prueba o un fallo que se quiera conservar.
    with ruta.open("x", encoding="utf-8") as salida:
        json.dump(obj, salida, ensure_ascii=False, indent=2)
        salida.write("\n")
    return f"BORRADOR {ruta}. Etapa abierta."


def validar_criterios(criterios, ids):
    campos(criterios, ids, "criterios")
    vistos = set()
    for clave in ids:
        control = criterios[clave]
        campos(control, ("supuesto", "objecion", "criterio", "esperado", "al_fallar"), clave)
        frases = tuple(texto(control[k], clave + " " + k, 12) for k in ("supuesto", "objecion", "criterio"))
        exigir(len(set(frases)) == 3 and frases not in vistos, f"{clave} repite un control")
        vistos.add(frases)
        texto(control["esperado"], clave + " esperado", 1)
        texto(control["al_fallar"], clave + " al fallar", 1)
        exigir(control["esperado"].strip() != control["al_fallar"].strip(), f"{clave} no distingue los dos casos")


def requiere_tiempo(n, clave):
    return n >= 3 and clave.startswith("escena/") and clave.rsplit("/", 1)[1] in {
        "relacion", "interrupcion", "vuelta", "ruptura", "cambio-soporte", "apagado", "expresiva", "reducido"
    }


def plantilla(marca, temporal):
    dato = dict(marca=marca, archivo="", sha256="", cita="", valor="", observado="")
    if temporal:
        dato.update(video="", video_sha256="", tramo_ms=[])
    return dato


def soporte(raiz, nombre, firma, cache, video=False):
    exigir(type(nombre) is str, "ruta de evidencia inválida")
    if (nombre, video) not in cache:
        ruta = archivo(raiz, nombre)
        exigir(ruta.name.lower() not in META and ruta.is_file(), f"falta un soporte independiente en {nombre}")
        if video:
            with ruta.open("rb") as f:
                cabecera = f.read(1024)
                es_webm = cabecera.startswith(b"\x1aE\xdf\xa3") and b"webm" in cabecera
                es_mp4 = cabecera[4:8] == b"ftyp"
                exigir(es_webm or es_mp4, f"{nombre} sin contenedor WebM o MP4")
                h = hashlib.sha256()
                f.seek(0)
                marca = b"\x1fC\xb6u" if es_webm else b"mdat"
                tiene_datos = False
                cola = b""
                while bloque := f.read(1024 * 1024):
                    h.update(bloque)
                    tiene_datos |= marca in cola + bloque
                    cola = bloque[-3:]
                exigir(tiene_datos and f.tell() > 1024, f"{nombre} sin datos de video")
                cache[nombre, video] = (h.hexdigest(), None)
        else:
            datos = ruta.read_bytes()
            informe = datos.decode("utf-8-sig")
            exigir("\0" not in informe and informe.strip(), f"soporte vacío {nombre}")
            cache[nombre, video] = (huella(datos), informe)
    real, informe = cache[nombre, video]
    exigir(real == firma, f"huella incorrecta en {nombre}")
    return informe


def revisar(carpeta, n, ids, criterios, resultados, contexto):
    campos(resultados, ids, "resultados")
    cache, vistos, citas = {}, set(), set()
    usados = {"defecto": set(), "entrega": set()}
    for clave in ids:
        par = resultados[clave]
        campos(par, usados, clave)
        temporal = requiere_tiempo(n, clave)
        esperado = criterios[clave]["esperado"].strip()
        for caso in usados:
            marca = f"{contexto}/{clave}/{caso}"
            r = par[caso]
            campos(r, plantilla(marca, temporal), marca)
            exigir(r["marca"] == marca, f"{marca} corresponde a otro caso")
            observado = texto(r["observado"], marca + " observado", 12)
            exigir(observado not in vistos, f"{marca} observación repetida")
            vistos.add(observado)
            texto(r["valor"], marca + " valor", 1)
            valor = r["valor"].strip()
            cita = r["cita"]
            texto(cita, marca + " cita", 6)
            informe = soporte(carpeta, r["archivo"], r["sha256"], cache)
            exigir(informe.count(cita) == 1, f"{marca} cita ausente o ambigua")
            exigir(re.search(r"(?<!\w)" + re.escape(valor) + r"(?!\w)", cita), f"{marca} valor sin respaldo")
            referencia = (r["sha256"], cita.strip())
            exigir(referencia not in citas, f"{marca} cita ya usada como prueba de otro control")
            citas.add(referencia)
            usados[caso].add(r["sha256"])
            if temporal:
                soporte(carpeta, r["video"], r["video_sha256"], cache, True)
                usados[caso].add(r["video_sha256"])
                tramo = r["tramo_ms"]
                exigir(type(tramo) is list and len(tramo) == 2 and all(type(x) is int for x in tramo)
                       and 0 <= tramo[0] < tramo[1], f"{marca} intervalo inválido")
            if caso == "defecto":
                exigir(valor != esperado, f"{clave} el control dejó pasar el defecto")
                exigir(valor == criterios[clave]["al_fallar"].strip(), f"{clave} falló por otro motivo")
            else:
                exigir(valor == esperado, f"{clave} la entrega incumple el criterio")
    exigir(not usados["defecto"] & usados["entrega"], "se reutilizó el mismo soporte en ambos sentidos")


def ejecutar(raiz, hasta, accion):
    exigir(accion in ("iniciar", "preparar", "verificar"), "acción inválida")
    exigir(type(hasta) is int and 1 <= hasta <= 16, "etapa fuera de 01–16")
    integridad()
    identidad, anterior, escenas, total = None, "origen", set(), 0
    for n in range(1, hasta + 1):
        carpeta = archivo(raiz, f"{n:02}")
        exigir(carpeta.is_dir(), f"falta la carpeta {n:02} con plan.json")
        plan, firma = leer(archivo(carpeta, META[0]))
        ids = inventario(plan, n, escenas)
        escenas.update(plan["escenas"])
        actual = plan["proyecto"] + "/" + plan["edicion"]
        identidad = identidad or actual
        exigir(actual == identidad, f"{n:02} proyecto o edición distintos")
        contexto = f"{identidad}/{n:02}"
        datos = dict(dirarte=EDICION, contexto=contexto, anterior=anterior, plan_sha256=firma)
        ruta = archivo(carpeta, META[1])
        if n == hasta and accion == "iniciar":
            controles = {k: dict(supuesto="", objecion="", criterio="", esperado="", al_fallar="") for k in ids}
            return escribir(ruta, dict(**datos, controles=controles))
        criterios, sello = leer(ruta)
        campos(criterios, [*datos, "controles"], f"{n:02} criterios")
        controles = criterios.pop("controles")
        exigir(criterios == datos, f"{n:02} cambió el plan, el origen o la etapa anterior")
        validar_criterios(controles, ids)
        datos.update(criterios_sha256=sello)
        ruta = archivo(carpeta, META[2])
        if n == hasta and accion == "preparar":
            pruebas = {k: {caso: plantilla(f"{contexto}/{k}/{caso}", requiere_tiempo(n, k))
                            for caso in ("defecto", "entrega")} for k in ids}
            return escribir(ruta, dict(**datos, pendientes=None, resultados=pruebas))
        registro, anterior = leer(ruta)
        campos(registro, [*datos, "pendientes", "resultados"], f"{n:02} registro")
        resultados = registro.pop("resultados")
        exigir(registro.pop("pendientes") == [], f"{n:02} hay pendientes o falta revisarlos")
        exigir(registro == datos, f"{n:02} registro ajeno o criterios modificados")
        revisar(carpeta, n, ids, controles, resultados, contexto)
        total += len(ids)
    return f"REGISTRO VÁLIDO {contexto} · {total} controles acumulados · {anterior}"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("accion", choices=["iniciar", "preparar", "verificar"])
    p.add_argument("directorio", type=Path)
    p.add_argument("etapa", type=int)
    args = p.parse_args()
    try:
        print(ejecutar(args.directorio, args.etapa, args.accion))
    except (ValueError, OSError, RecursionError) as e:
        print(f"BLOQUEADO · {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
