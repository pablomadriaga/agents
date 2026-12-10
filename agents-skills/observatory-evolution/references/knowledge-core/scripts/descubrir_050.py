"""Explore segments and exact lags, then confirm a sealed shortlist."""

import argparse
import csv
import hashlib
import io
from itertools import zip_longest
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

import descubrimiento_calculo as calc


VERSION = "0.5.0"


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def instrument_hash():
    parts = [Path(__file__), Path(calc.__file__)]
    return checksum("".join(checksum(p.read_bytes()) for p in parts).encode("ascii"))


def decode_json(payload):
    def unique_pairs(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("No se admiten claves JSON repetidas")
        return result
    return json.loads(payload, object_pairs_hook=unique_pairs)


def read_json(path):
    return decode_json(path.read_bytes())


def write_new(path, value):
    payload = json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
    with NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
        staged = Path(temporary.name)
    try:
        staged.write_bytes(payload.encode("utf8"))
        if os.name == "nt":
            staged.rename(path)
        else:
            os.link(staged, path)
    finally:
        staged.unlink(missing_ok=True)
    print(path)


def read_capture(path, plan):
    capture = path.read_bytes()
    reader = csv.reader(io.StringIO(capture.decode("utf-8-sig"), newline=""), strict=True)
    columns = next(reader, [])
    if not all(columns) or len(columns) != len(set(columns)):
        raise ValueError("El CSV necesita nombres de columna únicos")
    rows = []
    for line, fields in enumerate(reader, 2):
        if len(fields) != len(columns):
            raise ValueError(f"Fila CSV {line}: número incorrecto de campos")
        rows.append(dict(zip(columns, fields)))
    if not rows:
        raise ValueError("El CSV no contiene filas")
    return calc.Data(rows, columns, plan), checksum(capture)


def hypotheses(data):
    # Alternate the two families so excess categorical cardinality cannot starve lags.
    for pair in zip_longest(data.segment_hypotheses(), data.lag_hypotheses()):
        yield from (hypothesis for hypothesis in pair if hypothesis is not None)


def mask_fingerprint(membership):
    forward = bytes(2 if flag is True else 1 if flag is False else 0 for flag in membership)
    reverse = bytes(1 if flag is True else 2 if flag is False else 0 for flag in membership)
    return min(checksum(forward), checksum(reverse))


def explore(args):
    plan = calc.normalize_plan(read_json(args.plan))
    data, fingerprint = read_capture(args.datos, plan)
    evaluations = []
    ranked = []
    exhausted = True
    for hypothesis in hypotheses(data):
        if len(evaluations) >= plan["max_evaluaciones"]:
            exhausted = False
            break
        membership = data.membership(hypothesis)
        result = calc.contrast(data, membership)
        effect = calc.stable_effect(result, plan)
        calc.strip_block_effects(result)
        evaluated = {"hipotesis": hypothesis, "contraste": result, "efecto_conservador": effect}
        evaluations.append(evaluated)
        if effect is not None and abs(effect) >= plan["efecto_minimo"]:
            breadth = min(v["cobertura"] for v in calc.decision_variants(result, plan))
            order = (-abs(effect), -breadth, effect < 0, json.dumps(hypothesis, sort_keys=True))
            ranked.append((order, hypothesis, "positivo" if effect > 0 else "negativo",
                           mask_fingerprint(membership)))
    finalists = []
    seen = set()
    for _, hypothesis, direction, equivalent in sorted(ranked, key=lambda row: row[0]):
        if equivalent in seen:
            continue
        seen.add(equivalent)
        result = calc.contrast(data, data.membership(hypothesis), with_ids=True)
        calc.strip_block_effects(result)
        finalists.append({"hipotesis": hypothesis, "sentido": direction, "contraste": result})
        if len(finalists) == plan["finalistas"]:
            break
    write_new(args.salida, {"tipo": "exploracion", "version": VERSION, "instrumento_sha256": instrument_hash(),
              "captura_sha256": fingerprint, "plan": plan, "ids": sorted(data.ids),
              "intervalo_tiempo": data.time_range, "grupos_particion": data.group_keys,
              "busqueda_agotada": exhausted, "evaluaciones": evaluations, "finalistas": finalists})


def validate_exploration(payload):
    report = decode_json(payload)
    if (not isinstance(report, dict) or report.get("tipo") != "exploracion"
            or report.get("version") != VERSION or report.get("instrumento_sha256") != instrument_hash()):
        raise ValueError("Se requiere una exploración producida por esta revisión del instrumento")
    return report


def seal(args):
    payload = args.exploracion.read_bytes()
    validate_exploration(payload)
    record = {"tipo": "sello_custodia", "version": VERSION,
              "exploracion_sha256": checksum(payload)}
    if args.reserva_sha256:
        if not re.fullmatch("[a-f0-9]{64}", args.reserva_sha256):
            raise ValueError("reserva_sha256: se requiere un SHA-256 hexadecimal")
        record["reserva_sha256"] = args.reserva_sha256
    write_new(args.salida, record)


def check_partitions(exploration, data):
    if not set(exploration["ids"]).isdisjoint(data.ids):
        raise ValueError("Exploración y reserva comparten IDs")
    if not set(map(tuple, exploration["grupos_particion"])).isdisjoint(data.group_keys):
        raise ValueError("Exploración y reserva comparten unidades de la partición")
    if data.time_range and data.time_range[0] <= exploration["intervalo_tiempo"][1]:
        raise ValueError("La reserva temporal debe empezar después de toda la exploración")


def confirm(args):
    seal_payload = args.sello.read_bytes()
    exploration_payload = args.exploracion.read_bytes()
    seal_record = decode_json(seal_payload)
    if (not isinstance(seal_record, dict) or seal_record.get("tipo") != "sello_custodia"
            or seal_record.get("version") != VERSION
            or seal_record.get("exploracion_sha256") != checksum(exploration_payload)):
        raise ValueError("La exploración no coincide con el sello de custodia")
    exploration = validate_exploration(exploration_payload)
    plan = calc.normalize_plan(exploration["plan"])
    reserved, fingerprint = read_capture(args.reserva, plan)
    if seal_record.get("reserva_sha256", fingerprint) != fingerprint:
        raise ValueError("La reserva no coincide con el sello de custodia")
    check_partitions(exploration, reserved)
    finalists = exploration["finalistas"]
    results = [calc.confirm_candidate(reserved, candidate, len(finalists)) for candidate in finalists]
    write_new(args.salida, {"tipo": "confirmacion", "version": VERSION,
              "instrumento_sha256": instrument_hash(), "exploracion_sha256": seal_record["exploracion_sha256"],
              "sello_sha256": checksum(seal_payload), "reserva_sha256": fingerprint,
              "n_filas": len(reserved.rows), "plan": plan, "resultados": results})


def parser():
    app = argparse.ArgumentParser(description=__doc__)
    commands = app.add_subparsers(required=True)
    inputs = {
        "explorar": (explore, ("datos", "plan")),
        "sellar": (seal, ("exploracion",)),
        "confirmar": (confirm, ("exploracion", "sello", "reserva")),
    }
    for name, (handler, paths) in inputs.items():
        command = commands.add_parser(name)
        command.set_defaults(handler=handler)
        for label in (*paths, "salida"):
            command.add_argument(f"--{label}", type=Path, required=True)
        if name == "sellar":
            command.add_argument("--reserva-sha256")
    return app


if __name__ == "__main__":
    cli = parser()
    opts = cli.parse_args()
    try:
        opts.handler(opts)
    except (OSError, ValueError, KeyError, csv.Error, ArithmeticError) as exc:
        cli.exit(2, f"{exc}\n")
