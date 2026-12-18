"""Core of ARA 1750 Surf Session Log.

Scores logged sessions 0-100 from swell height/period, wind and tide with
a transparent model, then compares spots and days. It fetches no forecast:
a memory aid over numbers you logged. Standard library only, offline.
"""
from collections import defaultdict

WINDS = {"offshore", "cross", "onshore"}
TIDES = {"low", "mid", "high"}

def score_session(s):
    swell = float(s["swell_m"]); period = float(s["period_s"])
    wind_kmh = float(s["wind_kmh"]); wind = str(s["wind"]).lower(); tide = str(s["tide"]).lower()
    # swell: sweet spot 1.0-2.0 m
    if swell < 0.3:
        swell_pts = swell / 0.3 * 8
    elif swell < 1.0:
        swell_pts = 8 + (swell - 0.3) / 0.7 * 24
    elif swell <= 2.0:
        swell_pts = 32 + (swell - 1.0) * 8
    else:
        swell_pts = max(18.0, 40 - (swell - 2.0) * 14)
    period_pts = min(25.0, max(0.0, (period - 5.0) / 9.0 * 25.0))
    wind_base = {"offshore": 20.0, "cross": 11.0, "onshore": 3.0}[wind]
    wind_pts = max(0.0, wind_base - max(0.0, wind_kmh - 12.0) * 0.45)
    tide_pts = {"mid": 15.0, "low": 9.0, "high": 9.0}[tide]
    return round(min(100.0, swell_pts + period_pts + wind_pts + tide_pts))

def classify(score):
    return "epic" if score >= 85 else "good" if score >= 65 else "fair" if score >= 45 else "poor"

def board_for(swell_m):
    if swell_m < 0.8: return "longboard"
    if swell_m < 1.3: return "fish"
    if swell_m <= 2.2: return "shortboard"
    return "stepup"

def validate(sessions):
    if not sessions:
        raise ValueError("no sessions")
    for s in sessions:
        if not s.get("spot"):
            raise ValueError("session without spot")
        if str(s.get("wind", "")).lower() not in WINDS:
            raise ValueError(f"wind must be offshore|cross|onshore: {s.get('spot')}")
        if str(s.get("tide", "")).lower() not in TIDES:
            raise ValueError(f"tide must be low|mid|high: {s.get('spot')}")
        if not 0 <= float(s["swell_m"]) <= 8:
            raise ValueError("swell_m must be 0..8")
        if not 3 <= float(s["period_s"]) <= 25:
            raise ValueError("period_s must be 3..25")
        if float(s.get("waves", 0)) < 0 or float(s.get("wind_kmh", 0)) < 0:
            raise ValueError("waves/wind_kmh cannot be negative")

def analyze(data):
    sessions = data.get("sessions") if isinstance(data, dict) else data
    if not isinstance(sessions, list):
        raise ValueError('input must be {"sessions":[...]}')
    validate(sessions)
    scored = []
    for s in sessions:
        sc = score_session(s)
        scored.append({**s, "score": sc, "class": classify(sc)})
    best = max(scored, key=lambda s: s["score"])
    avg = round(sum(s["score"] for s in scored) / len(scored), 1)
    waves = sum(int(s.get("waves", 0)) for s in scored)
    avg_swell = round(sum(float(s["swell_m"]) for s in scored) / len(scored), 2)
    by_spot = defaultdict(list)
    for s in scored:
        by_spot[s["spot"]].append(s["score"])
    spot_avg = {k: round(sum(v) / len(v), 1) for k, v in sorted(by_spot.items())}
    best_spot = max(spot_avg, key=lambda k: spot_avg[k])
    epic = sum(1 for s in scored if s["score"] >= 85)
    good = sum(1 for s in scored if 65 <= s["score"] < 85)
    half = max(1, len(scored) // 2)
    early = sum(s["score"] for s in scored[:half]) / half
    late = sum(s["score"] for s in scored[-half:]) / half
    trend = "up" if late - early > 8 else "down" if early - late > 8 else "flat"
    board = board_for(float(best["swell_m"]))
    lines = [f"{s.get('date','')} {s['spot']:<16} {float(s['swell_m']):.1f} m/{float(s['period_s']):.0f}s "
             f"{s['wind']} {float(s['wind_kmh']):.0f} km/h {s['tide']} tide · {int(s.get('waves',0))} waves · "
             f"score {s['score']} ({s['class']})" for s in scored]
    lines.append(f"{len(scored)} sessions · {waves} waves · avg score {avg} · best {best['score']} at {best['spot']}")
    lines.append(f"best spot {best_spot} (avg {spot_avg[best_spot]}) · board for best day: {board} · trend {trend}")
    hero_sessions = scored[-6:]
    return {
        "agent": "ara1750", "date": "2026-12-18", "sessions": scored,
        "count": len(scored), "waves": waves, "avg_score": avg,
        "best_score": best["score"], "best_spot": best_spot, "spot_avg": spot_avg,
        "avg_swell_m": avg_swell, "epic_days": epic, "good_days": good,
        "board": board, "trend": trend, "lines": lines,
        "metrics": [
            {"k": "best", "v": f"{best['score']}/100"},
            {"k": "avg", "v": str(avg)},
            {"k": "waves", "v": str(waves)},
            {"k": "sessions", "v": str(len(scored))},
        ],
        "rows": [
            {"k": "best_spot", "v": f"{best_spot} · {spot_avg[best_spot]}"},
            {"k": "avg_swell", "v": f"{avg_swell} m"},
            {"k": "epic", "v": str(epic)},
            {"k": "good", "v": str(good)},
            {"k": "board", "v": "@rec_" + board},
            {"k": "trend", "v": "@rec_" + trend},
        ],
        "hero": {"values": [s["score"] for s in hero_sessions],
                 "labels": [f"s{i+1}" for i in range(len(hero_sessions))]},
    }

def demo_input():
    import copy
    return copy.deepcopy(DEMO)

DEMO = {"sessions": [
    {"spot": "Praia do Farol", "date": "2026-12-10", "swell_m": 1.4, "period_s": 11, "wind_kmh": 8, "wind": "offshore", "tide": "mid", "waves": 18, "rating": 5},
    {"spot": "Praia do Farol", "date": "2026-12-12", "swell_m": 0.7, "period_s": 7, "wind_kmh": 22, "wind": "onshore", "tide": "high", "waves": 6, "rating": 2},
    {"spot": "Ponta Verde", "date": "2026-12-14", "swell_m": 1.9, "period_s": 13, "wind_kmh": 6, "wind": "offshore", "tide": "mid", "waves": 24, "rating": 5},
    {"spot": "Ponta Verde", "date": "2026-12-15", "swell_m": 1.1, "period_s": 9, "wind_kmh": 14, "wind": "cross", "tide": "low", "waves": 12, "rating": 3},
    {"spot": "Baía Serena", "date": "2026-12-16", "swell_m": 0.5, "period_s": 8, "wind_kmh": 5, "wind": "offshore", "tide": "mid", "waves": 15, "rating": 4},
    {"spot": "Baía Serena", "date": "2026-12-17", "swell_m": 2.6, "period_s": 12, "wind_kmh": 30, "wind": "onshore", "tide": "low", "waves": 4, "rating": 1},
]}

def chart_svg(data=None):
    r = analyze(data or demo_input())
    sessions = r["sessions"]
    bw = 720 / max(len(sessions), 1)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Surf session scores">',
           '<rect width="880" height="460" fill="#03130c"/>',
           '<text x="40" y="46" font-family="sans-serif" font-size="24" font-weight="700" fill="#ecfdf5">ARA 1750 — Session condition scores</text>',
           f'<text x="40" y="76" font-family="sans-serif" font-size="15" fill="#9fd8bb">best {r["best_score"]}/100 · avg {r["avg_score"]} · {r["waves"]} waves · best spot {r["best_spot"]}</text>']
    for i, s in enumerate(sessions):
        x = 80 + i * bw
        h = s["score"] / 100 * 280
        color = "#4ade80" if s["score"] >= 65 else "#22d3ee" if s["score"] >= 45 else "#64748b"
        out.append(f'<rect x="{x:.1f}" y="{380-h:.1f}" width="{bw*0.62:.1f}" height="{h:.1f}" rx="10" fill="{color}"/>')
        out.append(f'<text x="{x:.1f}" y="{368-h:.1f}" font-family="sans-serif" font-size="16" font-weight="700" fill="#ecfdf5">{s["score"]}</text>')
        out.append(f'<text x="{x:.1f}" y="408" font-family="sans-serif" font-size="12" fill="#9fd8bb">{s["spot"][:14]}</text>')
        out.append(f'<text x="{x:.1f}" y="428" font-family="sans-serif" font-size="12" fill="#9fd8bb">{float(s["swell_m"]):.1f} m</text>')
    out.append('<path d="M60 380 C220 340 300 300 430 250 C560 200 700 170 830 150" fill="none" stroke="#4ade80" stroke-width="4" stroke-dasharray="8 8" opacity=".55"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
