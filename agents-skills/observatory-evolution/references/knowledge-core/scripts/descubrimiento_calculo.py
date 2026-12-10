"""Pure calculations for the Observatory discovery instrument."""

from collections import Counter, defaultdict
from itertools import combinations
from math import comb, isfinite
from statistics import mean


def names(value, label, *, required=False):
    if not isinstance(value, list) or (required and not value):
        raise ValueError(f"{label}: se espera una lista de columnas")
    if any(not isinstance(item, str) or not item.strip() for item in value):
        raise ValueError(f"{label}: nombre de columna inválido")
    if len(set(value)) != len(value):
        raise ValueError(f"{label}: columnas repetidas")
    return value


def count(value, label, minimum, maximum):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{label}: entero esperado entre {minimum} y {maximum}")
    return value


def fraction(value, label, *, include_zero=False):
    if type(value) not in (int, float) or not isfinite(value) or not 0 <= value <= 1:
        raise ValueError(f"{label}: fracción esperada entre 0 y 1")
    if value == 0 and not include_zero:
        raise ValueError(f"{label}: se espera una fracción positiva")
    return value


def checked_keys(obj, allowed, label):
    if not isinstance(obj, dict):
        raise ValueError(f"{label}: se espera un objeto")
    if obj.keys() - allowed:
        raise ValueError(f"{label}: claves no reconocidas: {sorted(obj.keys() - allowed)}")


def normalize_plan(source):
    defaults = {
        "segmentos": [], "rezagos": None, "rivales": [], "separar_por": [],
        "minimo_por_grupo": 20, "minimo_por_estrato": 2, "minimo_bloques": 8,
        "minimo_cobertura": .60, "profundidad": 2, "max_evaluaciones": 200,
        "finalistas": 3, "alfa": .05, "sentido": "ambos",
    }
    required = {"id", "resultado", "bloques", "efecto_minimo"}
    checked_keys(source, defaults.keys() | required, "plan")
    if missing := required - source.keys():
        raise ValueError(f"plan: faltan {sorted(missing)}")
    plan = defaults | source
    names([plan["id"], plan["resultado"]], "id / resultado", required=True)
    for key in ("bloques", "segmentos", "separar_por"):
        names(plan[key], key, required=key == "bloques")
    if plan["rezagos"] is not None:
        lag = plan["rezagos"]
        checked_keys(lag, {"grupo", "tiempo", "variables", "pasos", "cuantiles"}, "rezagos")
        if not {"grupo", "tiempo", "variables", "pasos"} <= lag.keys():
            raise ValueError("rezagos: faltan grupo, tiempo, variables o pasos")
        names(lag["grupo"], "rezagos.grupo", required=True)
        names([lag["tiempo"]], "rezagos.tiempo", required=True)
        names(lag["variables"], "rezagos.variables", required=True)
        if not isinstance(lag["pasos"], list) or not lag["pasos"]:
            raise ValueError("rezagos.pasos: se requieren pasos positivos")
        steps = sorted(set(count(value, "paso", 1, 1000000) for value in lag["pasos"]))
        quantiles = lag.get("cuantiles", [.5, .75])
        if not isinstance(quantiles, list) or not quantiles:
            raise ValueError("rezagos.cuantiles: se requiere al menos un cuantil")
        quantiles = sorted(set(fraction(value, "cuantil", include_zero=True) for value in quantiles))
        plan["rezagos"] = lag | {"pasos": steps, "cuantiles": quantiles}
    if not plan["segmentos"] and not plan["rezagos"]:
        raise ValueError("plan: se requieren segmentos o rezagos")
    if not isinstance(plan["rivales"], list):
        raise ValueError("rivales: se espera una lista")
    for rival in plan["rivales"]:
        checked_keys(rival, {"nombre", "estratos"}, "rival")
        names([rival.get("nombre")], "nombre de rival")
        names(rival.get("estratos"), "estratos", required=True)
    names(["por_bloque", *(rival["nombre"] for rival in plan["rivales"])], "nombres de variantes")
    non_outcome = set(plan["bloques"] + plan["segmentos"] + plan["separar_por"])
    for rival in plan["rivales"]:
        non_outcome.update(rival["estratos"])
    if lag := plan["rezagos"]:
        non_outcome.update([*lag["grupo"], lag["tiempo"], *lag["variables"]])
    if non_outcome & {plan["id"], plan["resultado"]}:
        raise ValueError("id y resultado no pueden usarse como predictores, estratos o claves de partición")
    for key, lo, hi in (
        ("minimo_por_grupo", 1, 1000000), ("minimo_por_estrato", 1, 1000000),
        ("minimo_bloques", 2, 100000), ("profundidad", 1, 2), ("max_evaluaciones", 1, 5000),
        ("finalistas", 1, 3),
    ):
        count(plan[key], key, lo, hi)
    fraction(plan["minimo_cobertura"], "minimo_cobertura")
    fraction(plan["alfa"], "alfa")
    if plan["alfa"] >= .5:
        raise ValueError("alfa: debe ser menor que 0,5")
    if (type(plan["efecto_minimo"]) not in (int, float) or not isfinite(plan["efecto_minimo"])
            or plan["efecto_minimo"] <= 0):
        raise ValueError("efecto_minimo: se requiere un número positivo y finito")
    if plan["sentido"] not in ("positivo", "negativo", "ambos"):
        raise ValueError("sentido: positivo, negativo o ambos")
    return plan


def key(row, columns):
    return tuple(row[column] for column in columns)


def present(value):
    return value not in ("", "NA", None)


def finite_number(value, column):
    if not present(value):
        return None
    try:
        number = float(value)
    except ValueError as error:
        raise ValueError(f"{column}: valor no numérico") from error
    if not isfinite(number):
        raise ValueError(f"{column}: valor no finito")
    return number


class Data:
    def __init__(self, rows, columns, plan):
        self.plan = plan
        required = {plan["id"], plan["resultado"], *plan["bloques"], *plan["segmentos"], *plan["separar_por"]}
        for rival in plan["rivales"]:
            required.update(rival["estratos"])
        lag = plan["rezagos"]
        if lag:
            required.update([*lag["grupo"], lag["tiempo"], *lag["variables"]])
        if missing := required - set(columns):
            raise ValueError(f"Faltan columnas en CSV: {sorted(missing)}")
        self.rows = rows
        self.ids = [row[plan["id"]] for row in rows]
        if not all(map(present, self.ids)) or len(set(self.ids)) != len(self.ids):
            raise ValueError("Los IDs deben ser únicos y conocidos")
        self.bloques = [key(row, plan["bloques"]) for row in rows]
        if any(not all(map(present, block)) for block in self.bloques):
            raise ValueError("Los bloques de inferencia deben estar identificados")
        self.outcomes = [finite_number(row[plan["resultado"]], plan["resultado"]) for row in rows]
        self.known = sum(value is not None for value in self.outcomes)
        self.group_keys = sorted({key(row, plan["separar_por"]) for row in rows}) if plan["separar_por"] else []
        if any(not all(map(present, group)) for group in self.group_keys):
            raise ValueError("La partición debe tener claves completas")
        self.lag_values = {}
        self.time_range = None
        if lag:
            self.load_lags(lag)

    def load_lags(self, lag):
        locators = []
        history = {}
        for row in self.rows:
            group = key(row, lag["grupo"])
            if not all(map(present, group)):
                raise ValueError("La serie de rezagos requiere entidad identificada")
            try:
                period = int(row[lag["tiempo"]])
            except ValueError as error:
                raise ValueError("El tiempo de rezagos debe ser un entero comparable") from error
            if (group, period) in history:
                raise ValueError("Se requiere una fila por entidad y período para rezagos")
            history[group, period] = tuple(finite_number(row[var], var) for var in lag["variables"])
            locators.append((group, period))
        self.time_range = [min(t for _, t in locators), max(t for _, t in locators)]
        empty = (None,) * len(lag["variables"])
        for step in lag["pasos"]:
            priors = [history.get((group, period - step), empty) for group, period in locators]
            for index, var in enumerate(lag["variables"]):
                self.lag_values[var, step] = [row[index] for row in priors]

    def segment_hypotheses(self):
        for depth in range(1, self.plan["profundidad"] + 1):
            for columns in combinations(self.plan["segmentos"], depth):
                counts = Counter(key(row, columns) for row in self.rows)
                for values, n in sorted(counts.items()):
                    if all(map(present, values)) and n >= self.plan["minimo_por_grupo"]:
                        yield {"terminos": dict(zip(columns, values))}

    def lag_hypotheses(self):
        for (var, step), series in self.lag_values.items():
            observed = sorted(value for value in series if value is not None)
            if not observed:
                continue
            thresholds = {observed[int((len(observed) - 1) * q)]
                          for q in self.plan["rezagos"]["cuantiles"]}
            for threshold in sorted(thresholds):
                yield {"variable": var, "paso": step, "operador": ">=", "umbral": threshold}

    def membership(self, hypothesis):
        if "terminos" in hypothesis:
            terms = hypothesis["terminos"]
            membership = []
            for row in self.rows:
                values = key(row, terms)
                membership.append(values == tuple(terms.values()) if all(map(present, values)) else None)
            return membership
        series = self.lag_values[hypothesis["variable"], hypothesis["paso"]]
        return [None if value is None else value >= hypothesis["umbral"] for value in series]


def contrast(data, membership, *, with_ids=False):
    plan = data.plan
    eligible = [(i, bool(flag), value) for i, (flag, value) in enumerate(zip(membership, data.outcomes))
                if flag is not None and value is not None]
    totals = {True: [], False: []}
    for _, flag, value in eligible:
        totals[flag].append(value)
    n_treated, n_control = map(len, (totals[True], totals[False]))
    result = {
        "n_filas": len(data.rows), "n_resultado_conocido": data.known,
        "n_sin_predictor": membership.count(None),
        "bruto": {"n_segmento": n_treated, "n_referencia": n_control,
                  "efecto": mean(totals[True]) - mean(totals[False]) if n_treated and n_control else None},
        "variantes": {},
    }
    variants = [{"nombre": "por_bloque", "estratos": []}, *plan["rivales"]]
    for variant in variants:
        result["variantes"][variant["nombre"]] = stratified(data, eligible, variant["estratos"],
                                                           with_ids=with_ids)
    if with_ids:
        result["ids_segmento"] = sorted(data.ids[i] for i, flag, _ in eligible if flag)
        result["ids_referencia"] = sorted(data.ids[i] for i, flag, _ in eligible if not flag)
    return result


def stratified(data, eligible, columns, *, with_ids=False):
    plan = data.plan
    cells = defaultdict(lambda: {True: [], False: []})
    for i, flag, value in eligible:
        strata = key(data.rows[i], columns)
        if all(map(present, strata)):
            cells[data.bloques[i], strata][flag].append((i, value))
    effects = defaultdict(list)
    treated_count = control_count = strata_count = 0
    treated_ids, control_ids = [], []
    for (block, _), sides in cells.items():
        treated, control = sides[True], sides[False]
        if min(len(treated), len(control)) < plan["minimo_por_estrato"]:
            continue
        treated_count += len(treated)
        control_count += len(control)
        strata_count += 1
        difference = mean(value for _, value in treated) - mean(value for _, value in control)
        effects[block].append((difference, len(treated) + len(control)))
        if with_ids:
            treated_ids.extend(data.ids[i] for i, _ in treated)
            control_ids.extend(data.ids[i] for i, _ in control)
    estimates = [sum(effect * weight for effect, weight in values) / sum(weight for _, weight in values)
                 for _, values in sorted(effects.items())]
    coverage = (treated_count + control_count) / data.known if data.known else 0.0
    supported = (min(treated_count, control_count) >= plan["minimo_por_grupo"]
                 and len(estimates) >= plan["minimo_bloques"] and coverage >= plan["minimo_cobertura"])
    result = {
        "n_segmento": treated_count, "n_referencia": control_count, "n_estratos": strata_count,
        "n_bloques": len(estimates), "cobertura": coverage, "soporte": supported,
        "efecto": mean(estimates) if estimates else None,
        "efectos_bloque": estimates,
    }
    if with_ids:
        result["ids_segmento"] = sorted(treated_ids)
        result["ids_referencia"] = sorted(control_ids)
    return result


def decision_variants(result, plan):
    selected = [rival["nombre"] for rival in plan["rivales"]] or ["por_bloque"]
    return [result["variantes"][name] for name in selected]


def stable_effect(result, plan):
    variants = decision_variants(result, plan)
    if not all(variant["soporte"] for variant in variants):
        return None
    effects = [variant["efecto"] for variant in variants]
    if min(effects) > 0 and plan["sentido"] != "negativo":
        return min(effects)
    if max(effects) < 0 and plan["sentido"] != "positivo":
        return max(effects)
    return None


def strip_block_effects(result):
    for variant in result["variantes"].values():
        variant.pop("efectos_bloque")


def confirm_candidate(data, candidate, family_size):
    result = contrast(data, data.membership(candidate["hipotesis"]), with_ids=True)
    plan = data.plan
    sign = 1 if candidate["sentido"] == "positivo" else -1
    variants = decision_variants(result, plan)
    if not all(variant["soporte"] for variant in variants):
        state, adjusted = "sin_soporte", None
    else:
        p_values = []
        for variant in variants:
            estimates = variant["efectos_bloque"]
            successes = sum(sign * effect > plan["efecto_minimo"] for effect in estimates)
            n = len(estimates)
            p_values.append(binomial_tail(n, successes))
        adjusted = min(1.0, family_size * max(p_values))
        sufficient = all(sign * v["efecto"] >= plan["efecto_minimo"] for v in variants)
        state = "confirmado" if sufficient and adjusted <= plan["alfa"] else "no_confirmado"
    strip_block_effects(result)
    return {**candidate, "contraste": result, "p_ajustado": adjusted, "estado": state}


def binomial_tail(n, successes):
    if not successes:
        return 1.0
    # Integer division avoids underflow from computing 2.0**n separately.
    return sum(comb(n, k) for k in range(successes, n + 1)) / (1 << n)
