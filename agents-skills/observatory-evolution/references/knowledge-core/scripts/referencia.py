"""Local traversal and regression checks for the Observatory reference."""

import argparse
from collections import deque
from datetime import date
from graphlib import TopologicalSorter
from hashlib import file_digest, sha256
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit


INDEX = Path(__file__).resolve().parents[1] / "reference" / "indice.json"
ID = re.compile(r"[a-z][a-z0-9-]*")
CARD_FIELDS = ("titulo", "referencia", "pregunta", "criterio", "detencion")


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"clave JSON duplicada: {key}")
        result[key] = value
    return result


def read_record(path):
    data = path.read_bytes()
    record = json.loads(data, object_pairs_hook=unique_pairs)
    if not isinstance(record, dict):
        raise ValueError(f"{path.name} requiere un objeto JSON")
    return record, sha256(data).hexdigest()


def tokens(value):
    simplified = unicodedata.normalize("NFKD", value.casefold())
    return re.findall(r"[a-z0-9]+", "".join(ch for ch in simplified if not unicodedata.combining(ch)))


def slug(value):
    return re.sub(r"[^\w -]", "", value.lower()).replace(" ", "-")


def meaningful(value):
    return isinstance(value, str) and bool(value.strip())


def named_mapping(value):
    return isinstance(value, dict) and bool(value) and all(ID.fullmatch(key) for key in value)


def string_list(value):
    return isinstance(value, list) and all(meaningful(item) for item in value) and len(value) == len(set(value))


def headings(path):
    return {slug(heading) for heading in re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), flags=re.M)}


def load_index(path):
    index, digest = read_record(path)
    concepts, cards = index.get("conceptos"), index.get("fichas")
    if not meaningful(index.get("version")) or not named_mapping(concepts) or not named_mapping(cards):
        raise ValueError("el índice requiere versión, conceptos y fichas con IDs estables")
    for concept, aliases in concepts.items():
        if not string_list(aliases) or not aliases or any(not tokens(alias) for alias in aliases):
            raise ValueError(f"alias inválido o duplicado: {concept}")
    patterns = index.get("patrones", {})
    if not isinstance(patterns, dict) or set(patterns) - concepts.keys():
        raise ValueError("cada patrón requiere un concepto registrado")
    for name, rules in patterns.items():
        if not isinstance(rules, list) or not rules or any(
            not isinstance(rule, list) or len(rule) < 2 or any(
                not string_list(group) or not group or any(not tokens(term) for term in group)
                for group in rule
            ) for rule in rules
        ):
            raise ValueError(f"patrón inválido: {name}")
    specific = index.get("terminos_especificos", [])
    aliases = {tuple(tokens(alias)) for values in concepts.values() for alias in values}
    if not string_list(specific) or any(tuple(tokens(term)) not in aliases for term in specific):
        raise ValueError("los términos específicos deben ser alias registrados")
    root = path.resolve().parent
    known_headings = {}
    for name, card in cards.items():
        if not isinstance(card, dict) or any(not meaningful(card.get(field)) for field in CARD_FIELDS):
            raise ValueError(f"ficha incompleta: {name}")
        for field, registry in (("conceptos", concepts), ("requiere", cards), ("complementa", cards)):
            links = card.get(field)
            if not string_list(links) or set(links) - registry.keys() or name in links:
                raise ValueError(f"referencia inválida en {name}.{field}")
        if not card["conceptos"]:
            raise ValueError(f"ficha sin conceptos: {name}")
        reference, _, anchor = card["referencia"].partition("#")
        source = (root / reference).resolve()
        if not reference or not anchor or not source.is_relative_to(root) or source.suffix != ".md" or not source.is_file():
            raise ValueError(f"la ficha {name} requiere un destino Markdown local con sección")
        if source not in known_headings:
            known_headings[source] = headings(source)
        if anchor not in known_headings[source]:
            raise ValueError(f"sección no encontrada para {name}: {anchor}")
    families = index.get("familias")
    if not named_mapping(families):
        raise ValueError("el índice requiere familias de problemas")
    surfaced = set()
    for family, group in families.items():
        if not isinstance(group, dict) or not meaningful(group.get("alcance")):
            raise ValueError(f"familia sin alcance: {family}")
        members = group.get("fichas")
        if not string_list(members) or not members or set(members) - cards.keys():
            raise ValueError(f"familia con fichas inválidas: {family}")
        surfaced.update(members)
    if surfaced != cards.keys():
        raise ValueError("hay fichas sin puerta de entrada por familia")
    TopologicalSorter({name: card["requiere"] for name, card in cards.items()}).prepare()
    return index, digest


def search(index, query, limit):
    normalized = " ".join(tokens(query))
    padded = f" {normalized} "
    specific = {" ".join(tokens(term)) for term in index.get("terminos_especificos", [])}

    def strongest(aliases):
        found = [phrase for term in aliases if (phrase := " ".join(tokens(term))) and f" {phrase} " in padded]
        return max(found, key=lambda alias: (len(alias.split()), alias), default=None)

    matches = {}
    for concept, aliases in index["conceptos"].items():
        direct = strongest(aliases)
        if direct:
            size = len(direct.split())
            matches[concept] = (min(size, 4), size > 1 or direct in specific, direct)
        for rule in index.get("patrones", {}).get(concept, []):
            evidence = [strongest(group) for group in rule]
            if all(evidence):
                score = 2 * len(evidence) + sum(min(len(term.split()), 3) for term in evidence)
                previous = matches.get(concept)
                if previous is None or score > previous[0]:
                    matches[concept] = (score, True, " + ".join(evidence))
    results = []
    for name, card in index["fichas"].items():
        hit = {concept: matches[concept] for concept in card["conceptos"] if concept in matches}
        exact = normalized == " ".join(tokens(card["pregunta"]))
        if exact or any(match[1] for match in hit.values()) or len(hit) >= 2:
            strength = sum(match[0] for match in hit.values()) + (100 if exact else 0)
            results.append({"ficha": name, "titulo": card["titulo"], "referencia": card["referencia"],
                            "conceptos": {concept: match[2] for concept, match in hit.items()},
                            "pregunta_exacta": exact, "criterio": card["criterio"], "detencion": card["detencion"],
                            "puntaje": strength})
    results.sort(key=lambda row: (-row["puntaje"], row["ficha"]))
    if not results:
        status = "sin_ruta"
    elif len(results) > 1 and results[0]["puntaje"] == results[1]["puntaje"]:
        status = "ambiguo"
    else:
        status = "candidatos"
    return {"estado": status, "candidatos": results[:limit]}


def orient(index, family):
    families = index["familias"]
    if family is None:
        return {"familias": [{"familia": name, "alcance": group["alcance"]} for name, group in families.items()]}
    if family not in families:
        raise ValueError(f"familia desconocida: {family}")
    cards = index["fichas"]
    group = families[family]
    return {"familia": family, "alcance": group["alcance"], "rutas": [
        {"ficha": name} | {field: cards[name][field] for field in ("pregunta", "criterio", "detencion")}
        for name in group["fichas"]
    ]}


def load_decisions(index, root):
    catalog, digest = read_record(root / "decisiones.json")
    if not meaningful(catalog.get("version")):
        raise ValueError("el catálogo de decisiones necesita una versión")
    families, routes = catalog.get("familias"), catalog.get("fichas")
    if not named_mapping(families) or set(families) != set(index["familias"]):
        raise ValueError("el catálogo de decisiones debe mantener las familias del índice")
    if not named_mapping(routes) or set(routes) != set(index["fichas"]):
        raise ValueError("el catálogo de decisiones debe cubrir todas las fichas del índice")
    for name, family in families.items():
        if not isinstance(family, dict) or not all(meaningful(family.get(field))
                                                   for field in ("decision", "limite")):
            raise ValueError(f"familia sin decisión o límite: {name}")
        if len(index["familias"][name]["fichas"]) > 3:
            raise ValueError(f"familia con más de tres decisiones: {name}")
    core = root.parent
    for name, route in routes.items():
        if not isinstance(route, dict) or not meaningful(route.get("decision")):
            raise ValueError(f"ficha sin decisión: {name}")
        for field in ("insumos", "evidencia"):
            if not string_list(route.get(field)) or not route[field]:
                raise ValueError(f"ficha sin {field}: {name}")
        if "recurso" in route:
            resource = route["recurso"]
            if not isinstance(resource, dict) or not all(meaningful(resource.get(field))
                                                         for field in ("ruta", "uso")):
                raise ValueError(f"recurso incompleto de {name}")
            script = (core / resource["ruta"]).resolve()
            if not script.is_relative_to(core / "scripts") or not script.is_file() or script.suffix != ".py":
                raise ValueError(f"recurso fuera de alcance o ausente: {name}")
        followups = route.get("continuar", [])
        if not isinstance(followups, list) or any(
            not isinstance(item, dict) or not meaningful(item.get("si"))
            or not meaningful(item.get("ficha")) or item["ficha"] == name or item["ficha"] not in routes
            for item in followups
        ):
            raise ValueError(f"continuación inválida: {name}")
    return catalog, digest


def read_section(root, reference):
    path, _, fragment = reference.partition("#")
    content = (root / path).read_text(encoding="utf-8")
    matches = list(re.finditer(r"^(#{1,6}) +(.+)$", content, flags=re.M))
    found = [i for i, match in enumerate(matches) if slug(match[2]) == fragment]
    if len(found) != 1:
        raise ValueError(f"la sección debe tener un destino único: {reference}")
    position = found[0]
    start = matches[position]
    end = next((match.start() for match in matches[position + 1:] if len(match[1]) <= len(start[1])),
               len(content))
    section = content[start.start():end].rstrip()
    return {"ruta": path, "ancla": fragment, "contenido": section,
            "sha256": sha256(section.encode("utf-8")).hexdigest()}


def decide(index, args):
    root = args.indice.resolve().parent
    catalog, digest = load_decisions(index, root)
    meta = {"navegacion_version": catalog["version"], "decisiones_sha256": digest}
    if args.fuera_de_alcance:
        return meta | {"estado": "fuera_de_alcance"}
    if args.ficha is not None:
        if args.ficha not in catalog["fichas"]:
            raise ValueError(f"ficha desconocida: {args.ficha}")
        card = index["fichas"][args.ficha]
        route = catalog["fichas"][args.ficha]
        return meta | {
            "estado": "procedimiento", "ficha": args.ficha, "referencia": card["referencia"],
            "seccion": read_section(root, card["referencia"]),
            "procedimiento": {field: route[field] for field in ("decision", "insumos", "evidencia")}
                | {field: card[field] for field in ("criterio", "detencion")},
            "continuar": route.get("continuar", []),
        } | ({"recurso": route["recurso"]} if "recurso" in route else {})
    families = catalog["familias"]
    if not args.familia:
        return meta | {"estado": "elegir_familia", "familias": [
            {"familia": name} | entry for name, entry in families.items()
        ]}
    if len(args.familia) > 2 or len(set(args.familia)) != len(args.familia):
        raise ValueError("elegí una o dos familias distintas")
    groups = []
    for family in args.familia:
        if family not in families:
            raise ValueError(f"familia desconocida: {family}")
        options = []
        for name in index["familias"][family]["fichas"]:
            route = catalog["fichas"][name]
            options.append({"ficha": name, "referencia": index["fichas"][name]["referencia"]}
                           | {field: route[field] for field in ("decision", "insumos", "evidencia")})
        groups.append({"familia": family, "rutas": options} | families[family])
    return meta | {"estado": "elegir_ficha", "familias": groups}


def dependents(cards, root):
    reverse = {name: [] for name in cards}
    for name, card in cards.items():
        for dependency in card["requiere"]:
            reverse[dependency].append(name)
    visited = {root}
    queue = deque([(root, [root])])
    result = []
    while queue:
        current, path = queue.popleft()
        for child in sorted(reverse[current]):
            if child in visited:
                continue
            visited.add(child)
            route = path + [child]
            result.append({"ficha": child, "ruta": route})
            queue.append((child, route))
    return result


def review_register(args, cards):
    ledger, ledger_sha = read_record(args.registros)
    entries = ledger.get("registros")
    if not named_mapping(entries):
        raise ValueError("el registro requiere objetos de evidencia identificados")
    today = date.fromisoformat(args.fecha)
    root = args.registros.resolve().parent
    result = []
    for name, entry in sorted(entries.items()):
        if not isinstance(entry, dict) or any(not meaningful(entry.get(field)) for field in ("ficha", "observado", "revisar")):
            raise ValueError(f"registro incompleto: {name}")
        card = entry["ficha"]
        observed, due = (date.fromisoformat(entry[field]) for field in ("observado", "revisar"))
        if card not in cards or observed > due or observed > today:
            raise ValueError(f"ficha o fechas inconsistentes: {name}")
        local, remote = entry.get("ruta"), entry.get("url")
        if meaningful(local) == meaningful(remote):
            raise ValueError(f"el registro {name} requiere exactamente ruta o URL")
        signals = ["revision_programada"] if today >= due else []
        if meaningful(local):
            target = (root / local).resolve()
            expected = entry.get("sha256")
            if not target.is_relative_to(root) or not meaningful(expected) or re.fullmatch(r"[0-9a-f]{64}", expected) is None:
                raise ValueError(f"ruta o SHA-256 local inválida: {name}")
            if not target.is_file():
                signals.append("archivo_ausente")
                verification = "local_ausente"
            else:
                with target.open("rb") as stream:
                    if expected != file_digest(stream, "sha256").hexdigest():
                        signals.append("hash_distinto")
                        verification = "local_discrepa"
                    else:
                        verification = "local_coincide"
        else:
            address = urlsplit(remote)
            if address.scheme not in ("http", "https") or not address.hostname or address.username is not None:
                raise ValueError(f"URL inválida: {name}")
            verification = "remota_no_ejecutada"
        result.append({"id": name, "ficha": card, "observado": observed.isoformat(), "revisar": due.isoformat(),
                       "verificacion": verification, "senales": signals,
                       "dependientes_potenciales": dependents(cards, card) if signals else []})
    return {"fecha": today.isoformat(), "registros_sha256": ledger_sha, "registros": result}


def evaluation(args):
    policy, policy_sha = read_record(args.politica)
    corpus, corpus_sha = read_record(args.corpus)
    anchor, anchor_sha = read_record(args.ancla)
    frozen = {"politica_sha256": policy_sha, "corpus_sha256": corpus_sha}
    if not meaningful(anchor.get("protocolo")) or any(anchor.get(key) != value for key, value in frozen.items()):
        raise ValueError("la política o el corpus no coinciden con el ancla del protocolo aprobado")
    choices = corpus.get("casos")
    sentinels = policy.get("sentinelas")
    minimum = policy.get("mejoras_minimas")
    if not named_mapping(choices) or not all(
        isinstance(case, dict) and all(meaningful(case.get(field)) for field in ("entrada", "esperado"))
        for case in choices.values()
    ):
        raise ValueError("el corpus requiere IDs de caso, entradas y etiquetas esperadas")
    if not string_list(sentinels) or not sentinels or not set(sentinels) <= choices.keys():
        raise ValueError("la política requiere centinelas definidos en el corpus")
    if type(minimum) is not int or not 1 <= minimum <= len(choices):
        raise ValueError("mejoras_minimas debe ser un entero positivo dentro del tamaño del corpus")

    reports = []
    for file in (args.control, args.candidato):
        report, digest = read_record(file)
        if any(report.get(key) != value for key, value in frozen.items()):
            raise ValueError("protocolo o corpus distinto del registrado en una ejecución")
        observed = report.get("resultados")
        if (not meaningful(report.get("revision")) or not isinstance(observed, dict)
                or set(observed) != set(choices) or not all(meaningful(value) for value in observed.values())):
            raise ValueError("cada ejecución necesita revisión y los mismos casos completos")
        passed = {case for case, fixture in choices.items() if observed[case] == fixture["esperado"]}
        reports.append((report["revision"], digest, passed))
    old, new = reports
    if old[0] == new[0]:
        raise ValueError("control y candidato requieren revisiones distintas")
    regressions = old[2] - new[2]
    improvements = new[2] - old[2]
    sentinels_failed = set(sentinels) - new[2]
    eligible = not regressions and not sentinels_failed and len(improvements) >= minimum
    return frozen | {
        "estado": "elegible_para_revision" if eligible else "retenido",
        "protocolo": anchor["protocolo"], "ancla_sha256": anchor_sha,
        "control": {"revision": old[0], "sha256": old[1], "aciertos": sorted(old[2])},
        "candidato": {"revision": new[0], "sha256": new[1], "aciertos": sorted(new[2])},
        "mejoras": sorted(improvements), "regresiones": sorted(regressions),
        "centinelas_fallidos": sorted(sentinels_failed),
    }


def run(args):
    if args.command == "evaluar":
        return evaluation(args)
    index, digest = load_index(args.indice)
    cards = index["fichas"]
    if args.command == "validar":
        result = {"fichas": len(cards), "conceptos": len(index["conceptos"])}
    elif args.command == "buscar":
        result = search(index, args.pregunta, args.limite)
    elif args.command == "orientar":
        result = orient(index, args.familia)
    elif args.command == "decidir":
        result = decide(index, args)
    elif args.command == "auditar":
        result = review_register(args, cards)
    else:
        if args.ficha not in cards:
            raise ValueError(f"ficha desconocida: {args.ficha}")
        if args.command == "impacto":
            result = {"ficha": args.ficha, "alcance": "prerrequisitos_de_fichas",
                      "dependientes": dependents(cards, args.ficha)}
        else:
            result = {"ficha": args.ficha} | cards[args.ficha]
    return {"version": index["version"], "indice_sha256": digest} | result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--indice", type=Path, default=INDEX)
    commands = cli.add_subparsers(dest="command", required=True)
    commands.add_parser("validar")
    query = commands.add_parser("buscar")
    query.add_argument("pregunta")
    query.add_argument("--limite", type=int, default=3, choices=range(1, 11))
    commands.add_parser("orientar").add_argument("--familia")
    navigation = commands.add_parser("decidir")
    mode = navigation.add_mutually_exclusive_group()
    mode.add_argument("--familia", action="append")
    mode.add_argument("--ficha")
    mode.add_argument("--fuera-de-alcance", action="store_true")
    commands.add_parser("resolver").add_argument("ficha")
    commands.add_parser("impacto").add_argument("ficha")
    audit = commands.add_parser("auditar")
    audit.add_argument("--registros", type=Path, required=True)
    audit.add_argument("--fecha", required=True)
    gate = commands.add_parser("evaluar")
    for option in ("ancla", "politica", "corpus", "control", "candidato"):
        gate.add_argument(f"--{option}", type=Path, required=True)
    try:
        result = run(cli.parse_args())
    except (OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
