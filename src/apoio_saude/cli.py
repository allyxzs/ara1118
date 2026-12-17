"""CLI of ARA 1118 Mental Health Support (Apoio de Saúde Mental).

  bin/ara1118 demo [--json] [--lang en|pt|es]
  bin/ara1118 support exemplo/checkin.json [--json]
  bin/ara1118 grafico [assets/grafico.svg]
  bin/ara1118 serve | --version
Not therapy, diagnosis or treatment. In crisis, seek professional help
or your local emergency services.
"""
import argparse
import json
import sys

from . import __version__
from .core import chart_svg, demo, support
from .server import serve

TITLES = {"en": "ARA 1118 Mental Health Support — demo (fictional check-in) (2026-12-17)",
          "pt": "ARA 1118 Apoio de Saúde Mental — demo (registro fictício) (2026-12-17)",
          "es": "ARA 1118 Apoyo de Salud Mental — demo (registro ficticio) (2026-12-17)"}


def show(result, lang="en", title=None):
    print(title or TITLES.get(lang, TITLES["en"]))
    c = result["checkin"]
    print(f"Stress {c['stress']:.0f} · Overwhelm {c['overwhelm']:.0f} · Sleep quality "
          f"{c['sleepQuality']:.0f} · Energy {c['energy']:.0f} · Support {c['socialSupport']:.0f} "
          f"· {c['minutesAvailable']:.0f} min available")
    print(f"Load today: {result['loadIndex']}/100 ({result['band']})")
    print("Strategy cards:")
    for s in result["strategies"]:
        fits = "fits" if s["fits"] else "longer than your time"
        print(f"  {s['score']:>3}  {s['id']:<16} {s['minutes']:>2} min  {s['category']:<9} {fits}")
    print("Practical support only — not therapy, diagnosis or treatment. "
          "In crisis, seek professional help or local emergency services.")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "-v", "version"):
        print(f"ara1118 {__version__}")
        return 0
    ap = argparse.ArgumentParser(prog="ara1118")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "support", "grafico", "serve", "help"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "help":
            ap.print_help()
        elif a.cmd == "demo":
            r = demo()
            print(json.dumps(r, indent=2)) if a.json else show(r, a.lang)
        elif a.cmd == "support":
            if not a.arg:
                print("usage: ara1118 support exemplo/checkin.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                r = support(json.load(f))
            if a.json:
                print(json.dumps(r, indent=2))
            else:
                show(r, a.lang, f"ARA 1118 Mental Health Support — {a.arg} (2026-12-17)")
        elif a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif a.cmd == "serve":
            serve()
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0
