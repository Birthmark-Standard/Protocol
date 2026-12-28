"""The report of the G8 screen (GPLAN.md, "G8: relay release"): reads one output folder of sna.g and writes the numbers behind
RESULTS_G8_SCREEN.md. The rules are those written in GPLAN.md before the run.

    python screen_g8.py results/G8_screen
    python screen_g8.py results/G8_lead            the second screen, G8L

It writes screen.json and screen.md into the folder's tables. Run "python -m sna.g tables" on the folder first."""
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.stats import binom, norm

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import g as G
from sna import runner as RN

MARGIN = 0.2                 # of arm A's rate: how much worse an arm may still be in a cell that passes
KS = (20, 50)                # the linked photos that are judged
WINDOW_S = 1800.0            # the match window


def per_run(a):
    """What the report needs of one cell at one R, per run or per phone."""
    out, cid, R = a
    recs = sorted(RN.load(Path(out), G.rec_name(cid, R)), key=lambda r: r["run"])
    if not recs:
        return (cid, R), None
    lat, busy, late, lost, n, split, over, under, gap, past = [], [], 0, 0, 0, [], 0, 0, 0.0, []
    hit, link = {}, {}
    for r in recs:
        t = r["traffic"]
        rate = t["captures"] / t["hours"]
        x = (r["us"][r["batch"]] - r["t0"]) / 60
        lat.append(x)
        busy.append(rate[r["dev"]] > G.TOP1)
        q = r["release"]
        n += q["lost"].size
        lost += int(q["lost"].sum())
        late += int(t["unpublished"]) - int(q["lost"].sum())
        g = q["gap"][np.isfinite(q["gap"]).all(1)]
        over += int((g.max(1) > WINDOW_S).sum())
        under += int((g.min(1) < -WINDOW_S).sum())
        gap = max(gap, float(g.max(initial=0.0)))
        if "split" in q:
            split.append(q["split"])
        if "late" in q:
            past.append(q["late"])
        for v in r["v"]:
            c = G.GS.tally(r, v)
            hit.setdefault(v, []).append((float(np.sum(c[1])), float(np.sum(c[0]))))
        for v, by in r.get("linked", {}).items():
            for K, (_, _, d, h) in by.items():
                m = rate.size
                link.setdefault((v, K), []).append(np.stack([np.bincount(d, weights=h, minlength=m)[:m], np.bincount(d, minlength=m)[:m]], 1))
    lat, busy = np.concatenate(lat), np.concatenate(busy)
    return (cid, R), dict(runs=[r["run"] for r in recs], captures=n, lost=lost, late=late, over=over, under=under, gap_max_min=gap / 60,
                          split=float(np.concatenate(split).mean()) if split else None,
                          past_mark=float(np.concatenate(past).mean()) if past else None, mean=float(lat.mean()), p95=float(np.percentile(lat, 95)),
                          busy=float(lat[busy].mean()) if busy.any() else math.nan, longest=float(lat.max()), records=int(lat.size),
                          hit={v: np.array(x) for v, x in hit.items()}, link={k: np.stack(x) for k, x in link.items()})


def against_a(x, a, m):
    """The rate of an arm minus arm A's, with an interval widened for m comparisons. x, a: (clusters, 2) of hits and tries, the
    same runs or phones in the same rows."""
    e, p = np.zeros(x.shape[0]), []
    for y, sign in ((x, 1.0), (a, -1.0)):
        p.append(y[:, 0].sum() / y[:, 1].sum())
        e += sign * (y[:, 0] - p[-1] * y[:, 1]) / y[:, 1].sum()
    d, w = p[0] - p[1], norm.ppf(1 - 0.05 / (2 * m)) * math.sqrt((e ** 2).sum())
    lo, hi = d - w, d + w
    return dict(rate=p[0], a=p[1], diff=d, lo=lo, hi=hi, verdict="fail" if lo > 0 else "undecided" if hi > MARGIN * p[1] else "pass")


def records_verdict(x, a):
    k, n = x["lost"], x["lost"] + a["lost"]
    return "pass" if k <= a["lost"] else "fail" if binom.sf(k - 1, n, 0.5) < 0.05 else "undecided"


def worst(words):
    words = list(words)
    return next((w for w in ("fail", "undecided") if w in words), "pass" if words else "no data")


def main(out):
    out = Path(out)
    rows = json.loads((out / "tables" / "g.json").read_text())
    sel = [x for x in G.select(["G8", "G8L"]) if (out / "raw" / f"{G.rec_name(*x)}.pkl.gz").exists()]
    with ProcessPoolExecutor(2) as ex:
        X = dict(ex.map(per_run, [(str(out), *x) for x in sel]))
    rate = {(r["cell"], r["R"], r["vantage"], r["group"]): r for r in rows if r["kind"] == "rate"}
    linked = {(r["cell"], r["R"], r["vantage"], r["K"], r["group"]): r for r in rows if r["kind"] == "linked"}
    res, L = {}, ["# G8 screen: every number", "", "A screening run on the dry-run seeds. No number here goes in a paper.", ""]
    pc = lambda r: G._p(r["caught"], r["caught_lo"], r["caught_hi"]) if r and r["caught"] is not None else "-"          # noqa: E731
    pt = lambda x: f"{100 * x:+.2f}"                                                          # noqa: E731
    for (cid, R), x in X.items():
        arm, cell = cid.split("_")[1], "_".join(cid.split("_")[2:])
        a = X.get((f"{cid.split('_')[0]}_A_{cell}", R))
        o = res[f"{cid}|{R}"] = {k: v for k, v in x.items() if k not in ("hit", "link")}
        o.update(arm=arm, cell=cell, R=R, checks={})
        L += [f"## {cid}, R = {R}", "", f"{len(x['runs'])} runs, {x['records']:,} records.", ""]
        if x["hit"] and not x["link"]:
            L += ["| Attacker | All phones | Busiest 1% | Pass bar | Minus arm A, all phones, points |", "|---|---|---|---|---|"]
            for v in x["hit"]:
                t = rate[(cid, R, v, "top 1%")]
                d = against_a(x["hit"][v], a["hit"][v], len(x["hit"])) if a and arm != "A" and a["runs"] == x["runs"] else None
                if cell == "one" and R >= 30:
                    o["checks"][v] = t["verdict"]
                elif cell == "one" and d:
                    o["checks"][v] = d["verdict"]
                o.setdefault("rates", {})[v] = dict(all=[rate[(cid, R, v, "all")][k] for k in ("caught", "caught_lo", "caught_hi")],
                                                    top=[t[k] for k in ("caught", "caught_lo", "caught_hi")], limit=t["limit"], bar=t["verdict"], diff=d)
                L.append(f"| {G.V_LABEL[v]} | {pc(rate[(cid, R, v, 'all')])} | {pc(t)} | {t['verdict']} | "
                         + (f"{pt(d['diff'])} [{pt(d['lo'])}, {pt(d['hi'])}] |" if d else "- |"))
        if x["link"]:
            m = len({v for v, _ in x["link"]}) * len(KS)
            L += ["| Attacker | K | All phones | Busiest 1% | Minus arm A, points | |", "|---|---|---|---|---|---|"]
            for (v, K), y in x["link"].items():
                d = against_a(y.reshape(-1, 2), a["link"][(v, K)].reshape(-1, 2), m) if a and arm != "A" and a["runs"] == x["runs"] else None
                if d and K in KS:
                    o["checks"][f"{v}, K = {K}"] = d["verdict"]
                q, t = linked[(cid, R, v, K, "all")], linked[(cid, R, v, K, "top 1%")]
                o.setdefault("linked", {})[f"{v}|{K}"] = dict(all=[q[k] for k in ("caught", "caught_lo", "caught_hi")],
                                                              top=[t[k] for k in ("caught", "caught_lo", "caught_hi")], diff=d)
                L.append(f"| {G.V_LABEL[v]} | {K} | {pc(q)} | {pc(t)} | " + (f"{pt(d['diff'])} [{pt(d['lo'])}, {pt(d['hi'])}] | {d['verdict'] if K in KS else ''} |" if d else "- | |"))
        o["records_check"] = records_verdict(x, a) if a and arm != "A" and cell != "control" else None
        o["rate_check"] = worst(o["checks"].values()) if o["checks"] else None
        L += ["", f"Capture to publication, minutes: mean {x['mean']:.1f}, 95% {x['p95']:.1f}, busiest 1% {x['busy']:.1f}, longest {x['longest']:.1f}. "
              f"Records lost: {x['lost']} of {x['captures']:,}. More than 30 minutes from the content's arrival to the quorum: {x['over']}. The other way round: "
              f"{x['under']}. The longest wait for the quorum: {x['gap_max_min']:.1f} minutes. Captures with no bundle by the end of the run: {x['late']}. "
              + (f"Different release times: {100 * x['split']:.2f}%." if x["split"] is not None else "")
              + (f"Credentials that reached C after the mark: {100 * x['past_mark']:.2f}%." if x["past_mark"] is not None else ""), ""]
    arms = {}
    for arm in dict.fromkeys(o["arm"] for o in res.values()):
        c = {k: (o["rate_check"], o["records_check"]) for k, o in res.items() if o["arm"] == arm and o["cell"] != "control"}
        arms[arm] = dict(verdict=worst(w for p in c.values() for w in p if w), cells=c)
        L += [f"**Arm {arm}: {arms[arm]['verdict']}.** " + "; ".join(f"{k.split('_', 2)[2]}: rates {p[0]}, records {p[1]}" for k, p in c.items()) + ".", ""]
    (out / "tables" / "screen.json").write_text(json.dumps(dict(cells=res, arms=arms), indent=1, default=float))
    (out / "tables" / "screen.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L[-2 * len(arms):]))


if __name__ == "__main__":
    main(sys.argv[1])
