"""Read a frozen USGS ComCat GeoJSON query response."""

from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
from urllib.parse import urlsplit


def read_capture(path: Path) -> tuple[dict, dict[str, dict]]:
    """Return a raw-byte manifest and normalized rows keyed by exact feature ID.

    Both time fields are integer UTC milliseconds since the Unix epoch. ``time_ms``
    gives the earthquake's origin time and ``updated_ms`` gives the catalog record's
    last update time. ``generated_ms`` is when the catalog generated the response.
    A row's ``source_index`` gives its zero-based position in the raw features array.

    The count check establishes that this response matches its declared row count.
    Each feature ID is used as recorded by ComCat, including when aliases overlap.
    Invalid input raises ValueError. File access errors are propagated as OSError.
    """
    raw = path.read_bytes()
    try:
        capture = json.loads(raw, object_pairs_hook=_unique_keys, parse_constant=_reject_constant)
    except ValueError as exc:
        raise ValueError(f"{path}: invalid ComCat JSON: {exc}") from exc

    capture = _object(capture, "capture")
    if capture.get("type") != "FeatureCollection":
        raise ValueError("capture.type must be FeatureCollection")
    features = capture.get("features")
    if not isinstance(features, list):
        raise ValueError("features must be an array")

    metadata = _object(capture.get("metadata"), "metadata")
    count = _integer(metadata.get("count"), "metadata.count")
    if count != len(features):
        raise ValueError(f"metadata.count is {count}, but features contains {len(features)} rows")
    if "status" in metadata and _integer(metadata["status"], "metadata.status") != 200:
        raise ValueError("metadata.status must be 200 for a successful response")
    manifest = {
        "sha256": sha256(raw).hexdigest(),
        "source_url": _source_url(metadata.get("url")),
        "generated_ms": _integer(metadata.get("generated"), "metadata.generated"),
        "row_count": count,
        "api_version": _text(metadata.get("api"), "metadata.api"),
    }

    rows = {}
    for index, feature in enumerate(features):
        row = _read_feature(feature, index)
        event_id = row["id"]
        if event_id in rows:
            previous_index = rows[event_id]["source_index"]
            raise ValueError(f"features[{index}].id is a duplicate of features[{previous_index}].id: {event_id!r}")
        rows[event_id] = row
    return manifest, rows


def _read_feature(value: object, index: int) -> dict:
    location = f"features[{index}]"
    feature = _object(value, location)
    if feature.get("type") != "Feature":
        raise ValueError(f"{location}.type must be Feature")
    event_id = _text(feature.get("id"), f"{location}.id")
    geometry = _object(feature.get("geometry"), f"{location}.geometry")
    if geometry.get("type") != "Point":
        raise ValueError(f"{location}.geometry.type must be Point")
    coordinates = geometry.get("coordinates")
    if not isinstance(coordinates, list) or len(coordinates) != 3:
        raise ValueError(f"{location}.geometry.coordinates must contain longitude, latitude and depth")
    lon = _number(coordinates[0], f"{location}.geometry.coordinates[0] (lon)")
    lat = _number(coordinates[1], f"{location}.geometry.coordinates[1] (lat)")
    if not -180 <= lon <= 180:
        raise ValueError(f"{location}.geometry.coordinates[0] (lon) must be between -180 and 180")
    if not -90 <= lat <= 90:
        raise ValueError(f"{location}.geometry.coordinates[1] (lat) must be between -90 and 90")

    properties = _object(feature.get("properties"), f"{location}.properties")
    fields = f"{location}.properties"
    return {
        "id": event_id,
        "time_ms": _integer(properties.get("time"), f"{fields}.time"),
        "updated_ms": _integer(properties.get("updated"), f"{fields}.updated"),
        "lon": lon,
        "lat": lat,
        "depth_km": _number(coordinates[2], f"{location}.geometry.coordinates[2] (depth_km)"),
        "mag": _number(properties.get("mag"), f"{fields}.mag"),
        "mag_type": _text(properties.get("magType"), f"{fields}.magType"),
        "status": _text(properties.get("status"), f"{fields}.status"),
        "event_type": _text(properties.get("type"), f"{fields}.type"),
        "source_index": index,
    }


def _source_url(value: object) -> str:
    url = _text(value, "metadata.url")
    message = "metadata.url must be an absolute HTTP or HTTPS URL"
    try:
        parts = urlsplit(url)
    except ValueError as exc:
        raise ValueError(message) from exc
    if parts.scheme not in {"http", "https"} or not parts.hostname or any(char.isspace() for char in url):
        raise ValueError(message)
    return url


def _object(value: object, location: str) -> dict:
    if not isinstance(value, dict):
        raise ValueError(f"{location} must be an object")
    return value


def _integer(value: object, location: str) -> int:
    if type(value) is not int:
        raise ValueError(f"{location} must be an integer")
    return value


def _number(value: object, location: str) -> int | float:
    message = f"{location} must be a finite number"
    if type(value) not in (int, float):
        raise ValueError(message)
    try:
        finite = isfinite(value)
    except OverflowError as exc:
        raise ValueError(message) from exc
    if not finite:
        raise ValueError(message)
    return value


def _text(value: object, location: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{location} must be a nonempty string")
    return value


def _unique_keys(pairs: list[tuple[str, object]]) -> dict:
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"duplicate JSON key: {key!r}")
        fields[key] = value
    return fields


def _reject_constant(value: str) -> None:
    raise ValueError(f"invalid numeric constant: {value}")
