"""Generate a self-contained, linked explorer for an accepted seismic report."""

import argparse
import json
import math
from pathlib import Path

from event_study import belongs, ids_sha256, utc_milliseconds, write_output


def unique_id(item, seen, kind):
    identifier = item["id"]
    if not isinstance(identifier, str) or not identifier or identifier in seen:
        raise ValueError(f"ID de {kind} vacío o duplicado: {identifier!r}")
    return identifier


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def validate(report):
    capture = report["capture"]
    checksum = capture["sha256"]
    if not isinstance(checksum, str) or len(checksum) != 64 or any(
        digit not in "0123456789abcdefABCDEF" for digit in checksum
    ):
        raise ValueError("SHA-256 de la captura inválido")
    if not isinstance(capture["source_url"], str) or not capture["source_url"]:
        raise ValueError("Falta la URL de origen de la captura")

    west, south, east, north = report["study"]["bbox"]
    if not all(map(finite_number, (west, south, east, north))) or not (
        -180 <= west < east <= 180 and -90 <= south < north <= 90
    ):
        raise ValueError("La caja del estudio debe contener longitudes y latitudes crecientes")

    if not isinstance(report["events"], list):
        raise ValueError("Se esperaba una lista de eventos")
    events = {}
    for event in report["events"]:
        identifier = unique_id(event, events, "evento")
        if not all(finite_number(event[key]) for key in ("time_ms", "mag", "lon", "lat")):
            raise ValueError(f"Tiempo, magnitud o coordenadas inválidos en {identifier!r}")
        if type(event["time_ms"]) is not int or abs(event["time_ms"]) > 8_640_000_000_000_000:
            raise ValueError(f"Tiempo fuera del rango representable en {identifier!r}")
        if type(event["source_index"]) is not int or not 0 <= event["source_index"] < 2**53:
            raise ValueError(f"Índice de origen inválido en {identifier!r}")
        if event["mag_type"] is not None and not isinstance(event["mag_type"], str):
            raise ValueError(f"Tipo de magnitud inválido en {identifier!r}")
        events[identifier] = event

    if not isinstance(report["views"], list) or not report["views"]:
        raise ValueError("Se esperaba al menos una vista en el informe")
    view_ids = set()
    for view in report["views"]:
        identifier = unique_id(view, view_ids, "vista")
        view_ids.add(identifier)
        if not isinstance(view["window"], str) or not finite_number(view["threshold"]):
            raise ValueError(f"Ventana o umbral inválidos en {identifier!r}")
        members = view["member_ids"]
        if not isinstance(members, list) or not all(isinstance(member, str) for member in members):
            raise ValueError(f"Se esperaba una lista de IDs en {identifier!r}")
        if len(set(members)) != len(members) or type(view["count"]) is not int or view["count"] != len(members):
            raise ValueError(f"Conteo o IDs duplicados en {identifier!r}")
        unknown = set(members) - events.keys()
        if unknown:
            raise ValueError(f"{identifier!r} contiene IDs ausentes del informe: {sorted(unknown)!r}")
        start, end = utc_milliseconds(view["start"]), utc_milliseconds(view["end"])
        if start >= end:
            raise ValueError(f"Intervalo vacío o invertido en {identifier!r}")
        window = {"start_ms": start, "end_ms": end}
        expected = {event_id for event_id, event in events.items()
                    if belongs(event, (west, south, east, north), window, view["threshold"])}
        if set(members) != expected:
            raise ValueError(f"Membresía incompatible con el alcance de {identifier!r}")
        if "member_ids_sha256" in view and view["member_ids_sha256"] != ids_sha256(sorted(members)):
            raise ValueError(f"Huella de membresía incorrecta en {identifier!r}")


PAGE = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'">
<title>Explorador de eventos · Observatorio</title>
<style>
:root {
  color-scheme: light;
  --paper: #f5f3eb;
  --panel: #fffdf6;
  --ink: #143335;
  --muted: #455957;
  --line: #bfc8be;
  --grid: #d8dfd4;
  --event: #146b63;
  --active: #a63b25;
  --mono: ui-monospace, Consolas, "Courier New", monospace;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 1rem/1.55 system-ui, sans-serif; }
main { width: min(78rem, 100%); padding: clamp(1rem, 4vw, 3.2rem); margin: auto; }
h1, h2 { margin: 0; font-family: Georgia, serif; font-weight: 500; line-height: 1.12; }
h1 { font-size: clamp(2rem, 5.6vw, 4.35rem); letter-spacing: -.035em; }
h2 { font-size: clamp(1.3rem, 2.5vw, 1.85rem); }
p { margin: .5rem 0 0; }
header { border-top: .32rem solid var(--ink); padding: 1rem 0 1.3rem; }
header p, .description { color: var(--muted); }
fieldset { border: 0; margin: 0 0 1rem; padding: 0; min-width: 0; }
.controls { display: flex; align-items: end; flex-wrap: wrap; gap: .65rem 1rem; }
label { display: block; font-weight: 650; }
select, button { font: inherit; color: var(--ink); }
select, #export { padding: .53rem .8rem; min-height: 2.75rem; }
select { border: 1px solid var(--muted); background: var(--panel); max-width: 100%; }
button { cursor: pointer; }
#export { border: 1px solid var(--ink); background: var(--ink); color: var(--panel); }
button:focus-visible, select:focus-visible, a:focus-visible, .table-scroll:focus-visible {
  outline: 3px solid var(--active); outline-offset: 3px;
}
#view-summary { min-height: 1.55em; }
.charts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
figure { margin: 0; min-width: 0; background: var(--panel); border: 1px solid var(--line); }
figcaption { padding: .95rem 1rem 0; }
figcaption p { font-size: .91rem; }
svg { display: block; width: 100%; height: auto; }
svg text { fill: var(--muted); }
.tick { font: 12px var(--mono); }
.axis-name { font: 13px system-ui, sans-serif; }
.gridline { stroke: var(--grid); stroke-width: 1; }
.axis { stroke: var(--muted); stroke-width: 1; }
.point { fill: var(--event); stroke: var(--panel); stroke-width: 1.2; cursor: pointer; }
.point:hover { stroke: var(--ink); stroke-width: 2.7; }
.point.selected { fill: var(--active); stroke: var(--ink); stroke-width: 2; }
#evidence { margin-top: 1.45rem; padding-top: 1rem; border-top: 1px solid var(--line); }
dl { display: grid; grid-template-columns: max-content 1fr; gap: .25rem .7rem; margin: .75rem 0; }
dd { margin: 0; min-width: 0; }
code { font: .9em var(--mono); overflow-wrap: anywhere; }
#selected-details { overflow-wrap: anywhere; }
.table-scroll { overflow-x: auto; margin: .75rem 0; background: var(--panel); border: 1px solid var(--line); }
table { border-collapse: collapse; text-align: left; width: 100%; font-size: .91rem; }
th, td { padding: .48rem .65rem; border-bottom: 1px solid var(--grid); vertical-align: top; }
th { white-space: nowrap; background: var(--grid); }
td { font-variant-numeric: tabular-nums; }
td button { background: none; border: 0; text-decoration: underline; padding: .15rem; text-align: left; }
td button[aria-pressed="true"] { color: var(--active); font-weight: 700; }
tr.selected { background: #f8e7dd; }
.jump { color: var(--event); }
@media (max-width: 49rem) { .charts { grid-template-columns: 1fr; } }
@media (max-width: 32rem) { dl { grid-template-columns: 1fr; gap: 0; } dt { margin-top: .35rem; } }
</style>
</head>
<body>
<main>
  <header>
    <h1>Explorador de eventos</h1>
    <p>La vista muestra los eventos registrados en la celda elegida. La proximidad entre puntos es una observación visual, insuficiente para establecer un grupo o una causa.</p>
  </header>
  <noscript>Activá JavaScript para seleccionar una vista y consultar su evidencia.</noscript>
  <fieldset>
    <div class="controls">
      <div><label for="view">Celda del estudio</label><select id="view"></select></div>
      <button type="button" id="export">Descargar selección (JSON)</button>
      <a href="#evidence" class="jump">Ir a la evidencia</a>
    </div>
    <p id="view-summary" class="description" role="status"></p>
  </fieldset>
  <section aria-label="Gráficos enlazados" class="charts">
    <figure>
      <figcaption id="time-title">
        <h2>Tiempo y magnitud</h2>
        <p class="description">Hora UTC y magnitud reportada. Los tipos se detallan en la tabla.</p>
      </figcaption>
      <svg id="time-chart" viewBox="0 0 500 290" role="img" aria-labelledby="time-title"></svg>
    </figure>
    <figure>
      <figcaption id="space-title">
        <h2>Longitud y latitud</h2>
        <p class="description">Dispersión en grados, sin proyección geográfica. Las escalas son fijas entre celdas.</p>
      </figcaption>
      <svg id="space-chart" viewBox="0 0 500 290" role="img" aria-labelledby="space-title"></svg>
    </figure>
  </section>
  <section id="evidence" aria-labelledby="evidence-title">
    <h2 id="evidence-title">Evidencia de la captura</h2>
    <p class="description">Elegí un punto o el ID de un registro para resaltarlo en ambos gráficos. Si hay puntos superpuestos, podés seleccionar cada evento en la tabla.</p>
    <dl>
      <dt>Origen</dt><dd><code id="source-url"></code></dd>
      <dt>SHA-256</dt><dd><code id="source-hash"></code></dd>
    </dl>
    <p id="selected-details" role="status"></p>
    <div class="table-scroll" tabindex="0" role="region" aria-label="Eventos de la celda seleccionada">
      <table aria-label="Registros de la captura seleccionada">
        <thead><tr><th scope="col">ID</th><th scope="col">Fecha y hora UTC</th>
          <th scope="col">Magnitud</th><th scope="col">Tipo</th><th scope="col">Longitud (°)</th>
          <th scope="col">Latitud (°)</th><th scope="col">Índice original (base 0)</th></tr></thead>
        <tbody id="evidence-rows"></tbody>
      </table>
    </div>
  </section>
</main>
<script type="application/json" id="report">@@REPORT@@</script>
<script>
"use strict";
const byId = (id) => document.getElementById(id);
const report = JSON.parse(byId("report").textContent);
const byEvent = new Map(report.events.map((event) => [event.id, event]));
const byView = new Map(report.views.map((view) => [view.id, view]));
const visibleIds = new Set(report.views.flatMap((view) => view.member_ids));
const plottedEvents = [...visibleIds].map((id) => byEvent.get(id));
const select = byId("view");
const rows = byId("evidence-rows");
const utc = (value) => new Date(value).toISOString();
const tickNumber = (value) => value.toLocaleString("es-AR", {maximumFractionDigits: 5});
const timeTick = (value) => utc(value).slice(5, 16).replace("T", " ");
const [west, south, east, north] = report.study.bbox;
const {capture} = report;
let view;
let selection;
let elements;

for (const cell of report.views) {
  select.add(new Option(`${cell.window} · M ≥ ${cell.threshold} · ${cell.count} eventos`, cell.id));
}
byId("source-url").textContent = capture.source_url;
byId("source-hash").textContent = capture.sha256;

function extent(values, fallback, minimumSpan) {
  if (!values.length) return fallback;
  const [low, high] = values.reduce(
    ([min, max], value) => [Math.min(min, value), Math.max(max, value)],
    [values[0], values[0]],
  );
  return high - low < minimumSpan
    ? [(high + low - minimumSpan) / 2, (high + low + minimumSpan) / 2]
    : [low, high];
}

const studyDates = report.views
  .flatMap((cell) => [Date.parse(cell.start), Date.parse(cell.end)])
  .filter(Number.isFinite);
const timeExtent = extent(studyDates.concat(plottedEvents.map((event) => event.time_ms)), [0, 43200000], 7200000);
const magExtent = extent(plottedEvents.map((event) => event.mag), [0, 1], 0.5);
const axes = {
  time: { x: timeExtent, y: magExtent, xKey: "time_ms", yKey: "mag",
    xLabel: "Fecha y hora (mes-día, UTC)", yLabel: "Magnitud reportada",
    xFormat: timeTick, yFormat: tickNumber },
  space: { x: [west, east], y: [south, north], xKey: "lon", yKey: "lat",
    xLabel: "Longitud (°)", yLabel: "Latitud (°)", xFormat: tickNumber, yFormat: tickNumber },
};

function vector(tag, attrs = {}, value = "") {
  const element = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, field] of Object.entries(attrs)) element.setAttribute(key, field);
  if (value) element.textContent = value;
  return element;
}

function plot(svg, axis, events) {
  const left = 71, right = 452, top = 20, bottom = 222;
  const scale = ([min, max], start, end) =>
    (value) => start + (end - start) * (value - min) / (max - min);
  const x = scale(axis.x, left, right);
  const y = scale(axis.y, bottom, top);
  svg.replaceChildren();
  for (let i = 0; i <= 4; i++) {
    const xValue = axis.x[0] + i * (axis.x[1] - axis.x[0]) / 4;
    const yValue = axis.y[0] + i * (axis.y[1] - axis.y[0]) / 4;
    svg.append(
      vector("line", {x1: x(xValue), y1: top, x2: x(xValue), y2: bottom, class: "gridline"}),
      vector("line", {x1: left, y1: y(yValue), x2: right, y2: y(yValue), class: "gridline"}),
      vector("text", {x: x(xValue), y: bottom + 21, "text-anchor": "middle", class: "tick"}, axis.xFormat(xValue)),
      vector("text", {x: left - 11, y: y(yValue) + 4, "text-anchor": "end", class: "tick"}, axis.yFormat(yValue)),
    );
  }
  svg.append(
    vector("line", {x1: left, y1: bottom, x2: right, y2: bottom, class: "axis"}),
    vector("line", {x1: left, y1: top, x2: left, y2: bottom, class: "axis"}),
    vector("text", {x: (left + right) / 2, y: 270, "text-anchor": "middle", class: "axis-name"}, axis.xLabel),
    vector("text", {transform: "translate(17 121) rotate(-90)", "text-anchor": "middle", class: "axis-name"}, axis.yLabel),
  );
  for (const event of events) {
    const point = vector("circle", {
      cx: x(event[axis.xKey]), cy: y(event[axis.yKey]), r: 4.8, class: "point", "data-event": event.id,
    });
    point.append(vector("title", {}, event.id));
    point.addEventListener("click", () => pick(event.id));
    elements.get(event.id).points.push(point);
    svg.append(point);
  }
}

function tableRow(event) {
  const row = document.createElement("tr");
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = event.id;
  button.setAttribute("aria-pressed", "false");
  button.addEventListener("click", () => pick(event.id));
  row.insertCell().append(button);
  for (const value of [utc(event.time_ms), event.mag, event.mag_type || "—",
    event.lon, event.lat, event.source_index]) {
    row.insertCell().textContent = String(value);
  }
  elements.set(event.id, {row, button, points: []});
  return row;
}

function mark(id, selected) {
  if (id === null) return;
  const record = elements.get(id);
  record.button.setAttribute("aria-pressed", String(selected));
  record.row.classList.toggle("selected", selected);
  for (const point of record.points) {
    point.classList.toggle("selected", selected);
    point.setAttribute("r", selected ? 7 : 4.8);
    if (selected) point.parentNode.append(point);
  }
}

function pick(id) {
  mark(selection, false);
  selection = id;
  mark(selection, true);
  const event = byEvent.get(id);
  byId("selected-details").textContent = event
    ? `${event.id} · ${utc(event.time_ms)} · índice original ${event.source_index} (base 0)`
    : view.count ? "Elegí un evento para ver su registro de origen." : "La celda no contiene eventos.";
}

function showView() {
  const previous = selection;
  view = byView.get(select.value);
  elements = new Map();
  selection = null;
  const events = view.member_ids.map((id) => byEvent.get(id));
  const dateRange = view.start && view.end ? ` · ${view.start} → ${view.end} (UTC)` : "";
  byId("view-summary").textContent = `${view.count} eventos registrados${dateRange}`;
  rows.replaceChildren(...events.map(tableRow));
  plot(byId("time-chart"), axes.time, events);
  plot(byId("space-chart"), axes.space, events);
  pick(elements.has(previous) ? previous : null);
}

select.addEventListener("change", showView);
byId("export").addEventListener("click", () => {
  const record = {
    capture,
    study: report.study,
    plan_sha256: report.plan_sha256,
    view,
    selected_event: selection === null ? null : byEvent.get(selection),
  };
  const data = new Blob([JSON.stringify(record, null, 2)], {type: "application/json"});
  const url = URL.createObjectURL(data);
  const link = document.createElement("a");
  link.href = url;
  link.download = "seleccion-eventos.json";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
showView();
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Informe del estudio en JSON")
    parser.add_argument("--output", required=True, type=Path, help="Archivo HTML de salida")
    args = parser.parse_args()
    try:
        if args.report.resolve() == args.output.resolve():
            raise ValueError("El informe de entrada y la vista de salida deben ser archivos distintos")
        report = json.loads(args.report.read_text(encoding="utf-8"))
        validate(report)
        embedded = json.dumps(report, ensure_ascii=True, allow_nan=False, separators=(",", ":"))
        embedded = embedded.translate({ord("<"): r"\u003c", ord(">"): r"\u003e", ord("&"): r"\u0026"})
        write_output(args.output, PAGE.replace("@@REPORT@@", embedded).encode("utf-8"))
    except (KeyError, OSError, OverflowError, TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
