"""Core of ARA 1118 Mental Health Support.

Practical strategies ranked by transparent rules over the person's own
ratings. NOT therapy, diagnosis, treatment or a risk assessment.
"""
PREFERENCES = ("quiet", "movement", "social", "writing", "nature")

# id, minutes, category, score function name key
CATALOG = [
    ("breathing", 5, "calm"), ("grounding", 5, "calm"), ("walk", 15, "movement"),
    ("sleep_winddown", 20, "rest"), ("talk", 15, "social"), ("journal", 10, "writing"),
    ("small_steps", 10, "routine"), ("nature_break", 15, "nature"),
    ("limit_news", 5, "calm"), ("professional", 30, "support"),
]

DEMO_CHECKIN = {"stress": 7, "overwhelm": 6, "sleepQuality": 4, "energy": 4,
                "socialSupport": 5, "minutesAvailable": 20,
                "preferences": ["quiet", "movement"]}


def _num(data, field, lo, hi):
    v = data.get(field)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not lo <= v <= hi:
        raise ValueError(f"{field} must be a number {lo}..{hi}")
    return float(v)


def parse_checkin(data):
    if isinstance(data, dict) and isinstance(data.get("checkin"), dict):
        data = data["checkin"]
    if not isinstance(data, dict):
        raise ValueError("expected a check-in object")
    prefs = data.get("preferences", [])
    if not isinstance(prefs, list) or any(p not in PREFERENCES for p in prefs):
        raise ValueError(f"preferences must be among {', '.join(PREFERENCES)}")
    return {
        "stress": _num(data, "stress", 0, 10),
        "overwhelm": _num(data, "overwhelm", 0, 10),
        "sleepQuality": _num(data, "sleepQuality", 0, 10),
        "energy": _num(data, "energy", 0, 10),
        "socialSupport": _num(data, "socialSupport", 0, 10),
        "minutesAvailable": _num(data, "minutesAvailable", 1, 120),
        "preferences": list(prefs),
    }


def _scores(c):
    p = set(c["preferences"])
    s, o = c["stress"], c["overwhelm"]
    return {
        "breathing": 30 + s * 4 + o * 3 + (10 if "quiet" in p else 0),
        "grounding": 25 + o * 5 + s * 2,
        "walk": 25 + (10 - c["energy"]) * 3 + (15 if "movement" in p else 0) + (10 if "nature" in p else 0),
        "sleep_winddown": 25 + (10 - c["sleepQuality"]) * 5 + (5 if "quiet" in p else 0),
        "talk": 25 + (10 - c["socialSupport"]) * 4 + (15 if "social" in p else 0),
        "journal": 30 + s * 2 + (20 if "writing" in p else 0),
        "small_steps": 25 + o * 4,
        "nature_break": 30 + s * 2 + (20 if "nature" in p else 0),
        "limit_news": 20 + s * 4,
        "professional": 20 + max(s, o) * 6,
    }


def support(data):
    c = parse_checkin(data)
    load = round((c["stress"] * 0.30 + c["overwhelm"] * 0.30
                  + (10 - c["sleepQuality"]) * 0.15 + (10 - c["energy"]) * 0.10
                  + (10 - c["socialSupport"]) * 0.15) * 10, 2)
    band = ("light" if load < 35 else "moderate" if load < 60
            else "heavy" if load < 80 else "very_heavy")
    scores = _scores(c)
    strategies = [{
        "id": sid, "minutes": minutes, "category": cat,
        "score": int(round(min(100, scores[sid]))),
        "fits": minutes <= c["minutesAvailable"],
    } for sid, minutes, cat in CATALOG]
    strategies.sort(key=lambda x: (-x["score"], x["minutes"], x["id"]))
    return {"checkin": c, "loadIndex": load, "band": band,
            "strategies": strategies[:6], "catalogSize": len(CATALOG)}


def demo():
    return support(DEMO_CHECKIN)


def chart_svg(result=None):
    r = result or demo()
    bars = []
    for i, s in enumerate(r["strategies"]):
        y = 110 + i * 38
        w = s["score"] * 5.6
        fill = "#38bdf8" if i % 2 else "#2dd4bf"
        bars.append(
            f'<text x="40" y="{y + 16}" fill="#e6fffb" font-size="15">{s["id"]}</text>'
            f'<rect x="220" y="{y}" width="{w:.0f}" height="22" rx="8" fill="{fill}"/>'
            f'<text x="{232 + w:.0f}" y="{y + 16}" fill="#93c5c0" font-size="14">{s["score"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 360" role="img" '
            'aria-label="Strategy scores">\n'
            '  <rect width="880" height="360" rx="20" fill="#061a1e"/>\n'
            '  <text x="40" y="46" fill="#e6fffb" font-size="22" font-weight="bold">'
            'ARA 1118 · Strategy scores (demo)</text>\n'
            f'  <text x="40" y="74" fill="#93c5c0" font-size="14">load {r["loadIndex"]}/100 · '
            f'{r["band"]} · fictional check-in</text>\n  '
            + "\n  ".join(bars) + "\n</svg>\n")
