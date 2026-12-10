"""Compare two event readers on the same preserved capture and verify selective replay."""

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from urllib.parse import parse_qs, urlsplit

from comcat import read_capture


EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
DAY_MS = 86_400_000


def utc_milliseconds(value):
    syntax = r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,3})?Z"
    if not isinstance(value, str) or not re.fullmatch(syntax, value):
        raise ValueError("Use ISO 8601 UTC timestamps with a Z suffix and at most milliseconds")
    distance = datetime.fromisoformat(value) - EPOCH
    return distance.days * DAY_MS + distance.seconds * 1_000 + distance.microseconds // 1_000


def parse_study(config):
    bbox = config["bbox"]
    if not isinstance(bbox, list) or len(bbox) != 4 or any(type(value) not in (int, float) for value in bbox):
        raise ValueError("The bounding box needs four numeric coordinates")
    west, south, east, north = bbox
    if not (-180 <= west < east <= 180 and -90 <= south < north <= 90):
        raise ValueError("Use a nonwrapping bounding box in [west, south, east, north] order")
    thresholds = config["thresholds"]
    if not thresholds or any(type(value) not in (int, float) or not math.isfinite(value) for value in thresholds):
        raise ValueError("Magnitude thresholds must be finite numbers")
    if len(set(thresholds)) != len(thresholds):
        raise ValueError("Magnitude thresholds must be distinct")
    windows = []
    for window in config["windows"]:
        name, start, end = window["id"], window["start"], window["end"]
        if not re.fullmatch(r"[a-z0-9-]+", name):
            raise ValueError("Window IDs must contain lowercase ASCII letters, digits or hyphens")
        start_ms, end_ms = utc_milliseconds(start), utc_milliseconds(end)
        if end_ms <= start_ms or (windows and start_ms < windows[-1]["end_ms"]):
            raise ValueError("Windows must have positive duration and be ordered without overlap")
        windows.append({"id": name, "start": start, "end": end, "start_ms": start_ms, "end_ms": end_ms})
    if len(windows) != 2 or len({window["id"] for window in windows}) != 2:
        raise ValueError("The comparison requires two distinct windows")
    return {"bbox": bbox, "thresholds": sorted(thresholds), "windows": windows}


def belongs(row, bbox, window, threshold):
    if row is None:
        return False
    west, south, east, north = bbox
    return (west <= row["lon"] <= east and south <= row["lat"] <= north
            and window["start_ms"] <= row["time_ms"] < window["end_ms"] and row["mag"] >= threshold)


def verify_query_scope(url, study, rows):
    source = urlsplit(url)
    parameters = parse_qs(source.query, strict_parsing=True, keep_blank_values=True)
    coordinates = ("minlongitude", "minlatitude", "maxlongitude", "maxlatitude")
    required = {*coordinates, "starttime", "endtime", "minmagnitude", "eventtype", "format"}
    if (source.scheme != "https" or source.netloc != "earthquake.usgs.gov"
            or source.path != "/fdsnws/event/1/query" or not required <= parameters.keys()
            or set(parameters) - required - {"orderby"} or any(len(values) != 1 for values in parameters.values())
            or parameters["eventtype"] != ["earthquake"] or parameters["format"] != ["geojson"]):
        raise ValueError("Unsupported source query coverage contract")
    west, south, east, north = (float(parameters[key][0]) for key in coordinates)
    minimum = float(parameters["minmagnitude"][0])
    start, end = (parameters[key][0].removesuffix("Z") + "Z" for key in ("starttime", "endtime"))
    source_start, source_end = utc_milliseconds(start), utc_milliseconds(end)
    a, b, c, d = study["bbox"]
    first, second = study["windows"]
    if not (-180 <= west <= a < c <= east <= 180 and -90 <= south <= b < d <= north <= 90
            and source_start <= first["start_ms"] < second["end_ms"] <= source_end
            and math.isfinite(minimum) and min(study["thresholds"]) >= minimum):
        raise ValueError("Study exceeds source query coverage in space, time or magnitude")
    source_bbox = [west, south, east, north]
    inclusive_end = {"start_ms": source_start, "end_ms": source_end + 1}
    for row in rows.values():
        if row["event_type"] != "earthquake" or not belongs(row, source_bbox, inclusive_end, minimum):
            raise ValueError(f"Event {row['id']} does not match source query coverage")
    return {"bbox": source_bbox, "start": start, "end": end, "min_magnitude": minimum,
            "event_type": "earthquake", "meaning": "query_scope_only"}


def cells(study):
    for window in study["windows"]:
        for threshold in study["thresholds"]:
            yield f"{window['id']}:{threshold}", window, threshold


def full_membership(study, rows):
    return {cell: {event_id for event_id, row in rows.items() if belongs(row, study["bbox"], window, threshold)}
            for cell, window, threshold in cells(study)}


def ids_sha256(sorted_ids):
    if any("\n" in event_id or "\r" in event_id for event_id in sorted_ids):
        raise ValueError("Event identifiers must not contain line breaks")
    canonical = "".join(event_id + "\n" for event_id in sorted_ids).encode("utf-8")
    return sha256(canonical).hexdigest()


def compare_views(study, before, after):
    added = after.keys() - before.keys()
    removed = before.keys() - after.keys()
    modified = {event_id for event_id in before.keys() & after.keys() if before[event_id] != after[event_id]}
    changed = added | removed | modified
    baseline = full_membership(study, before)
    recomputed = full_membership(study, after)
    result = []
    for cell, window, threshold in cells(study):
        old = baseline[cell]
        entering = {event_id for event_id in changed - old
                    if belongs(after.get(event_id), study["bbox"], window, threshold)}
        leaving = {event_id for event_id in changed & old
                   if not belongs(after.get(event_id), study["bbox"], window, threshold)}
        replayed = (old - leaving) | entering
        if replayed != recomputed[cell]:
            raise RuntimeError(f"Selective replay disagrees with full recomputation for {cell}")
        revised = modified & old & replayed
        refresh = "reuse"
        if entering or leaving:
            refresh = "membership"
        elif revised:
            refresh = "details"
        control_ids = sorted(old)
        member_ids = sorted(replayed)
        result.append({
            "id": cell, "window": window["id"], "start": window["start"], "end": window["end"],
            "duration_ms": window["end_ms"] - window["start_ms"], "threshold": threshold,
            "control_count": len(old), "count": len(replayed), "member_ids": member_ids,
            "control_member_ids": control_ids, "control_member_ids_sha256": ids_sha256(control_ids),
            "member_ids_sha256": ids_sha256(member_ids),
            "entered_members": sorted(entering), "exited_members": sorted(leaving),
            "revised_members": sorted(revised), "refresh": refresh,
            "types": dict(sorted(Counter(after[event_id]["mag_type"] for event_id in replayed).items())),
        })
    return {"views": result, "replay_matches_full_membership": True, "membership_changes": {
        "added_count": len(added), "removed_count": len(removed),
        "added": sorted(added), "removed": sorted(removed), "modified": sorted(modified),
    }}


def descriptive_contrasts(views, thresholds):
    contrasts = []
    for threshold in thresholds:
        first, second = [view for view in views if view["threshold"] == threshold]
        first_rate = Fraction(first["count"] * DAY_MS, first["duration_ms"])
        second_rate = Fraction(second["count"] * DAY_MS, second["duration_ms"])
        late_additions_to_match = max(0, math.ceil(first_rate * second["duration_ms"] / DAY_MS) - second["count"])
        early_additions_to_match = max(0, math.ceil(second_rate * first["duration_ms"] / DAY_MS) - first["count"])
        contrasts.append({"threshold": threshold, "counts": [first["count"], second["count"]],
                          "catalog_records_per_day": [str(first_rate), str(second_rate)],
                          "late_to_early_catalog_rate_ratio": str(second_rate / first_rate) if first_rate else None,
                          "late_only_additions_to_reach_early_rate": late_additions_to_match,
                          "early_only_additions_to_reach_late_rate": early_additions_to_match})
    return contrasts


def evaluate_case(directory, plan_path=None):
    plan = (plan_path or directory / "plan.json").read_bytes()
    config = json.loads(plan)
    study = parse_study(config)
    manifest, candidate = read_capture(directory / "comcat.json")
    if manifest["sha256"] != config["capture_sha256"] or manifest["source_url"] != config["source_url"]:
        raise ValueError("Capture bytes or source URI differ from the case contract")
    scope = verify_query_scope(manifest["source_url"], study, candidate)
    wrong_type_filter = config["control_mag_type"]
    if not isinstance(wrong_type_filter, str) or not wrong_type_filter:
        raise ValueError("The simulated control requires a magnitude type")
    control = {event_id: row for event_id, row in candidate.items() if row["mag_type"] == wrong_type_filter}
    result = compare_views(study, control, candidate)
    return {"capture": manifest, "query_scope": scope, "study": study, "plan_sha256": sha256(plan).hexdigest(),
            "execution": {"analysis_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                          "reader_sha256": sha256(Path(__file__).with_name("comcat.py").read_bytes()).hexdigest()},
            "control": {"mag_type": wrong_type_filter, "kind": "simulated_instrument_filter"},
            "events": [candidate[event_id] for event_id in sorted(candidate)],
            "descriptive_contrasts": descriptive_contrasts(result["views"], study["thresholds"]), **result}


def write_output(destination, data):
    """Publish a complete derived artifact without editing any hard-linked input."""
    staging = NamedTemporaryFile(dir=destination.parent, delete=False)
    staged = Path(staging.name)
    try:
        with staging:
            staging.write(data)
        staged.replace(destination)
    finally:
        staged.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path, help="Directory with plan.json and the pinned comcat.json capture")
    parser.add_argument("--plan", type=Path, help="Use a separate study plan on the same pinned capture")
    parser.add_argument("--output", type=Path, help="Write the JSON receipt to this file")
    args = parser.parse_args()
    try:
        plan_path = args.plan or args.case / "plan.json"
        inputs = (plan_path, args.case / "comcat.json")
        if args.output and any(args.output.resolve() == path.resolve() for path in inputs):
            raise ValueError("The receipt must not overwrite the preserved capture or its plan")
        payload = json.dumps(evaluate_case(args.case, plan_path), indent=2, ensure_ascii=True, allow_nan=False) + "\n"
        if args.output:
            write_output(args.output, payload.encode("utf-8"))
        else:
            print(payload, end="")
    except (KeyError, TypeError, ValueError, OSError, RuntimeError) as error:
        parser.exit(2, f"Study could not be verified: {error}\n")


if __name__ == "__main__":
    main()
