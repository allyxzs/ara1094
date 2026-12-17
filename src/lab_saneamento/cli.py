import argparse, json, sys
from .core import chart_svg, compare, demo_scenarios, simulate
from .server import serve

TITLES = {"en": "ARA 1094 — Sanitation Lab (demo, 2026-12-17)",
          "pt": "ARA 1094 — Laboratório de Saneamento (demo, 2026-12-17)",
          "es": "ARA 1094 — Laboratorio de Saneamiento (demo, 2026-12-17)"}

def show(result):
    for r in result["scenarios"]:
        print(f"- {r['name']:<14} water {r['water_coverage_pct']:>6}%  sewage {r['sewage_coverage_pct']:>6}%  "
              f"losses {r['losses_pct']:>6}%  score {r['score']:>5}  gap {r['funding_gap_million']}M")
    print(f"best: {result['best']} · estimated simulation, not an engineering study")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1094 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1094")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "simular", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        print(TITLES.get(a.lang, TITLES["en"])); show(compare(demo_scenarios())); return 0
    if a.cmd == "simular":
        if not a.arg:
            print("usage: ara1094 simular exemplo/cenario.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        if "scenarios" in data:
            print(TITLES.get(a.lang, TITLES["en"])); show(compare(data["scenarios"]))
        else:
            r = simulate(data.get("scenario", data))
            print(json.dumps(r, indent=2, ensure_ascii=False))
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
