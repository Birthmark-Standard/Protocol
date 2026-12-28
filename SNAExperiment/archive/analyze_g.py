"""The derived tables behind ANALYSIS_G.md, from the committed tables of G1 to G7. Read only: no simulation, no raw files.

    python analyze_g.py

Writes results/analysis_g.json (every derived row) and results/analysis_g.txt (the same, as text). Nothing else.
"""
import json
from pathlib import Path

RES = Path(__file__).resolve().parent / "results"
EXPS = ("G1", "G2", "G3", "G4", "G5", "G6", "G7")
FINAL = "G4_all15_p30"                                          # the final design, one photo at a time, 103 and 308 phones
ATTACKERS = ("observer", "every_link", "first_hop", "cred_processor", "gatekeeper", "content_server", "validator", "combined")
MISSED = ("all", "missed under 2%", "missed 2% to 10%", "missed over 10%")


def load():
    ix, runs = {}, {}
    for e in EXPS:
        for r in json.load(open(RES / e / "tables" / "g.json", encoding="utf-8")):
            k = r["kind"]
            who = r.get("vantage") or r.get("party")
            ix[k, r["cell"], r["R"], who, r.get("K", r.get("level")), r.get("group")] = r
            if k == "run":
                runs[e] = runs.get(e, 0) + r["runs"]
    return ix, runs


def rate(r, key="caught"):
    return dict(p=100 * r[key], lo=100 * r[key + "_lo"], hi=100 * r[key + "_hi"], guess=100 * r["guess"], times=r[key] / r["guess"])


def build():
    ix, runs = load()
    one = lambda c, R, v, g, key="caught": rate(ix["rate", c, R, v, None, g], key)
    lk = lambda c, R, v, K, g="all": rate(ix["linked", c, R, v, K, g])
    cost = lambda c, R, g="all": {k: ix["cost", c, R, None, None, g][k] for k in ("publish_min", "publish_median", "publish_p95", "mb_day", "checks_day")}
    out = {"runs": dict(runs, total=sum(runs.values()))}
    out["before_after"] = [dict(R=R, design=n, group=g, **one(c, R, "observer", g)) for R in (100, 300) for g in ("top 1%", "top 5%", "all")
                           for n, c in (("no mechanism", "G1_none_mixed"), ("F mechanism", "G1_fmech_mixed"), ("final design", FINAL))]
    out["final_attackers"] = [dict(R=R, attacker=v, group=g, verdict=ix["rate", FINAL, R, v, None, g]["verdict"], **one(FINAL, R, v, g))
                              for R in (100, 300) for g in ("top 1%", "all") for v in ATTACKERS]
    out["final_right"] = [dict(R=R, attacker=v, group="top 1%", **one(FINAL, R, v, "top 1%", "right")) for R in (100, 300) for v in ATTACKERS]
    out["small"] = [dict(R=R, decoys=d, attacker=v, **one(c, R, v, "all")) for c, d in (("G7_small", False), ("G7_small_decoys", True)) for R in (10, 30) for v in ATTACKERS]
    out["control"] = [dict(R=R, attacker=v, **one("G7_control", R, v, "top 1%")) for R in (100, 300) for v in ATTACKERS]
    out["mark"] = [dict(R=R, mark=m, **one(c, R, "content_server", "all")) for R in (10, 30, 100, 300) for m, c in ((True, "G5_unlinked"), (False, "G5_unlinked_no_mark"))]
    out["filler"] = [dict(R=k[2], party=k[3], level=k[4], auc=r["auc"], lo=r["auc_lo"], hi=r["auc_hi"]) for k, r in ix.items() if k[0] == "filler" and k[1] == "G7_filler"]
    sets = (("off", "5%", "G7_linked_off5_7d"), ("on", "5%", "G7_delay_off5_7d"), ("on", "20%", "G7_delay_off20_7d"))
    out["linked"] = [dict(setting=s, offline=o, R=R, attacker=v, K=K, **lk(c, R, v, K)) for s, o, c in sets for R in (30, 100, 300)
                     for v in ("observer", "observer_informed") for K in (1, 2, 5, 10, 20, 50)]
    out["linked_groups"] = [dict(setting=s, offline=o, R=R, K=K, group=g, devices=ix["linked", c, R, "observer_informed", K, g]["devices"], **lk(c, R, "observer_informed", K, g))
                            for s, o, c in sets for R in (30, 100, 300) for K in (1, 50) for g in MISSED]
    out["always_on"] = [dict(R=R, K=50, **lk("G2_on_7d", R, "observer", 50)) for R in (30, 100, 300)]
    out["cost"] = [dict(design=n, R=R, group=g, **cost(c, R, g)) for n, c, Rs in (
        ("no mechanism", "G1_none_mixed", (100, 300)), ("F mechanism", "G1_fmech_mixed", (100, 300)), ("30 minutes, hourly marks", "G4_p30", ()),
        ("bundle of G1", "G1_bundle_mixed", (100, 300)), ("final design", FINAL, (100, 300)), ("final design", "G7_small", (10, 30))) for R in Rs for g in ("all", "top 1%")]
    out["delay_cost"] = [dict(offline=o, R=R, hours=cost(c, R)["publish_min"] / 60) for s, o, c in sets if s == "on" for R in (30, 100, 300)]
    out["skip"] = [dict(R=R, skipped=n, attacker=v, verdict=ix["rate", c, R, v, None, "top 1%"]["verdict"], **one(c, R, v, "top 1%")) for R in (100, 300)
                   for n, c in (("none", "G1_bundle_mixed"), ("20%", "G4_skip20"), ("50%", "G4_skip50"), ("100%", "G4_skip100"))
                   for v in ("observer", "observer_informed", "validator", "validator_informed") if ("rate", c, R, v, None, "top 1%") in ix]
    return out


def text(out):
    L = []
    for name, rows in out.items():
        L.append(f"\n{name}")
        for r in rows if isinstance(rows, list) else [rows]:
            L.append("  " + "  ".join(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}" for k, v in r.items()))
    return "\n".join(L).strip() + "\n"


if __name__ == "__main__":
    out = build()
    (RES / "analysis_g.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    (RES / "analysis_g.txt").write_text(text(out), encoding="utf-8")
    print(text(out), end="")
