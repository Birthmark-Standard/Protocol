"""The derived figures behind ANALYSIS_F1.md, from the committed F1 tables. Read only: no simulation, no raw files.

    python analyze_f1.py [--page DIR]

Reads archive/results/F1/TABLES_F.json and archive/results/F1/TABLES_F_groups_R100_R300.json. Writes archive/results/F1/analysis_f1.json (every
derived table) and archive/results/F1/analysis_f1.txt (the same, as text); with --page, one JSON file per table of the shareable page
into DIR. Nothing else.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F1 = ROOT / "archive" / "results" / "F1"
MAIN = ("F1_main", "F1_off_mixed", "F1_w0_bridge", "F1_off_w0")
CTL = ("F1_ctl_no_holds", "F1_ctl_first_relay_cred", "F1_ctl_first_relay_content", "F1_ctl_first_relay_f")
PAIRS = (("F1_main", "F1_off_mixed", "mixed"), ("F1_w0_bridge", "F1_off_w0", "W0"))
RS = (1, 100, 300)
PO, CS = "Passive observer", "Content server"


def clean(x):
    """JSON has no NaN: a value with no estimate (an interval over one run) is written as null."""
    if isinstance(x, float) and x != x:
        return None
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, list):
        return [clean(v) for v in x]
    return x


def main():
    T = json.loads((F1 / "TABLES_F.json").read_text())
    G = json.loads((F1 / "TABLES_F_groups_R100_R300.json").read_text())
    e1 = {(r["cell"], int(r["R"]), r["vantage"]): r for r in T if r["kind"] == "e1"}
    traffic = {(r["cell"], int(r["R"]), r["group"]): r for r in T if r["kind"] == "traffic"}
    g = {(r["kind"], r["cell"], int(r["R"]), r["vantage"], r["group"]): r for r in G
         if r["kind"] in ("group", "top", "decile", "cross")}
    conc = {(r["cell"], int(r["R"]), r["vantage"]): r for r in G if r["kind"] == "concentration"}
    cover = {(r["cell"], int(r["R"]), r["group"]): r for r in G if r["kind"] == "cover"}
    omo = {(r["on"], int(r["R"]), r["vantage"], r["group"]): r for r in G if r["kind"] == "on_minus_off"}
    out = {}

    # 1. headline: rate, chance and lift over chance, passive observer and content server
    out["headline"] = [dict(cell=c, R=R, vantage=v, rate=e1[(c, R, v)]["rate"], lo=e1[(c, R, v)]["lo"], hi=e1[(c, R, v)]["hi"],
                            chance=e1[(c, R, v)]["chance"], lift=e1[(c, R, v)]["rate"] / e1[(c, R, v)]["chance"],
                            right=e1[(c, R, v)]["right"], decisions=e1[(c, R, v)]["decisions"])
                       for c in MAIN for R in RS for v in (PO, CS)]

    # 2. the mechanism's effect, paired by run id (on minus off), whole cell
    out["mechanism"] = []
    for on, off, pop in PAIRS:
        for R in RS:
            for v in (PO, CS):
                d = omo[(on, R, v, "all")]
                out["mechanism"].append(dict(population=pop, R=R, vantage=v, on=d["on_rate"], off=d["off_rate"], diff=d["diff"],
                                             lo=d["lo"], hi=d["hi"], relative=d["diff"] / d["off_rate"] if d["off_rate"] else None))

    # 3. who is named: the tail of realized rate, mixed population
    out["tail"] = []
    for c in ("F1_main", "F1_off_mixed"):
        for R in RS:
            row = dict(cell=c, R=R)
            for key, kind, grp in (("all", "group", "all"), ("high_tertile", "group", "rate tertile 3 (high)"),
                                   ("top_decile", "decile", "decile 10"), ("top5", "top", "top 5% by realized rate"),
                                   ("top1", "top", "top 1% by realized rate"), ("other95", "top", "the other 95%"),
                                   ("sessions", "group", "sessions"), ("no_sessions", "group", "no sessions")):
                r = g.get((kind, c, R, PO, grp))
                if r:
                    row[key] = dict(rate=r["rate"], lo=r["lo"], hi=r["hi"], share_records=r["share_records"],
                                    share_right=r["share_right"], devices=r["devices"], right=r["right"], decisions=r["decisions"])
            row["cut_top1"] = g[("group", c, R, PO, "all")]["cut_points_per_hour"]["top1"]
            row["cut_top5"] = g[("group", c, R, PO, "all")]["cut_points_per_hour"]["top5"]
            out["tail"].append(row)

    # 4. exposure over devices
    out["exposure"] = [dict(cell=c, R=R, vantage=v, **{k: conc[(c, R, v)][k] for k in (
        "devices", "devices_with_records", "devices_named", "share_named", "share_right_top1", "share_right_top5",
        "devices_min_records", "share_half_or_more", "spearman_rate_naming")}) for c in MAIN for R in RS for v in (PO, CS)]

    # 5. the mechanism by group, paired by run id
    groups = ("all", "rate tertile 1 (low)", "rate tertile 2", "rate tertile 3 (high)", "sessions", "no sessions",
              "top 5% by realized rate", "top 1% by realized rate", "the other 95%")
    out["mechanism_by_group"] = [dict(population=pop, R=R, vantage=v, group=gr, **{k: omo[(on, R, v, gr)][k] for k in
                                                                                     ("on_rate", "off_rate", "diff", "lo", "hi")})
                                 for on, off, pop in PAIRS for R in RS for v in (PO, CS) for gr in groups
                                 if (on, R, v, gr) in omo]

    # 6. insiders against the passive observer: best vantage, gain in points and ratio
    out["insiders"] = []
    for c in MAIN + CTL:
        for R in RS:
            rows = [e1[(c, R, v)] for (cc, RR, v) in e1 if cc == c and RR == R]
            if not rows:
                continue
            p = e1[(c, R, PO)]
            best = max(rows, key=lambda r: r["rate"])
            out["insiders"].append(dict(cell=c, R=R, best=best["vantage"], best_rate=best["rate"], best_lo=best["lo"],
                                        best_hi=best["hi"], passive=p["rate"], passive_lo=p["lo"], passive_hi=p["hi"],
                                        gain=best["rate"] - p["rate"], ratio=best["rate"] / p["rate"] if p["rate"] else None,
                                        apart=best["lo"] > p["hi"]))

    # 7. E1's controls under the F mechanism: each against F1_main, passive observer and content server
    out["controls"] = []
    for c in CTL:
        for R in RS:
            for v in (PO, CS):
                if (c, R, v) not in e1:
                    continue
                a, m = e1[(c, R, v)], e1[("F1_main", R, v)]
                out["controls"].append(dict(cell=c, R=R, vantage=v, rate=a["rate"], lo=a["lo"], hi=a["hi"], main=m["rate"],
                                            main_lo=m["lo"], main_hi=m["hi"], runs=a["runs"],
                                            direction="up, apart" if a["lo"] > m["hi"] else ("down, apart" if a["hi"] < m["lo"] else "overlap")))

    # 8. confidence: ROC area of the calibrated confidence
    out["confidence"] = [dict(cell=c, R=R, vantage=v, auc=e1[(c, R, v)]["auc"]) for c in MAIN for R in RS for v in (PO, CS)]

    # 9. R = 1 in the mixed population: how much one device carries
    out["r1_spread"] = [dict(cell=c, share_right_top_run=conc[(c, 1, PO)]["share_right_top1"],
                             share_right_top5_runs=conc[(c, 1, PO)]["share_right_top5"], runs_named=conc[(c, 1, PO)]["devices_named"],
                             lo=e1[(c, 1, PO)]["lo"], hi=e1[(c, 1, PO)]["hi"]) for c in ("F1_main", "F1_off_mixed")]

    # 10. cost of the mechanism: packets and records an hour per identity, on against off, and the decoy share by tertile
    out["traffic"] = []
    for on, off, pop in PAIRS:
        for R in RS:
            for grp in ("real devices", "fillers"):
                a, b = traffic.get((on, R, grp)), traffic.get((off, R, grp))
                if a and b:
                    out["traffic"].append(dict(population=pop, R=R, group=grp, packets_on=a["packets_per_hour"], packets_off=b["packets_per_hour"],
                                               records_on=a["records_per_hour"], records_off=b["records_per_hour"],
                                               decoys_on=a["decoy_records_per_hour"]))
    out["cover"] = [dict(cell="F1_main", R=R, group=gr, **{k: cover[("F1_main", R, gr)][k] for k in
                                                           ("devices", "realized_rate_mean", "records_per_hour", "decoy_records_per_hour", "decoy_share")})
                    for R in RS for gr in ("all", "rate tertile 1 (low)", "rate tertile 2", "rate tertile 3 (high)")]

    out = clean(out)
    (F1 / "analysis_f1.json").write_text(json.dumps(out, indent=1, allow_nan=False))
    lines = []
    for k, rows in out.items():
        lines.append(f"== {k}")
        for r in rows:
            lines.append("  " + json.dumps(r))
    (F1 / "analysis_f1.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return out


LABEL = {"F1_main": "Mixed, mechanism on", "F1_off_mixed": "Mixed, mechanism off", "F1_w0_bridge": "W0, mechanism on",
         "F1_off_w0": "W0, mechanism off", "F1_ctl_no_holds": "No holds", "F1_ctl_first_relay_cred": "Credential path sets the record time",
         "F1_ctl_first_relay_content": "Content paths set the record time", "F1_ctl_first_relay_f": "F content path sets the record time"}
GROUP_ID = {"all": "all", "rate tertile 1 (low)": "t1", "rate tertile 2": "t2", "rate tertile 3 (high)": "t3", "sessions": "sess",
            "no sessions": "nosess", "top 5% by realized rate": "top5", "top 1% by realized rate": "top1", "the other 95%": "other95"}
VID = {PO: "po", CS: "cs"}


def page_datasets(out, folder):
    """One JSON file per table of the page, as {rows, meta}: each row has a short `key` to find it by, and meta carries
    this script's own text, so a reader can see how every number was made."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    meta = [dict(label="analyze_f1.py", value=Path(__file__).read_text(), type="code", lang="python"),
            dict(label="Input", value="archive/results/F1/TABLES_F.json and archive/results/F1/TABLES_F_groups_R100_R300.json, "
                                      "SNAExperiment in the Birthmark-Standard/Protocol repository (F1 full run, 100 runs per cell)")]
    sets = {}
    sets["headline"] = [dict(key=f"{r['cell']}|{r['R']}|{VID[r['vantage']]}", cell=r["cell"], label=LABEL[r["cell"]], R=r["R"],
                             vantage=r["vantage"], rate=r["rate"], lo=r["lo"], hi=r["hi"], chance=r["chance"], lift=r["lift"],
                             right=r["right"], decisions=r["decisions"]) for r in out["headline"]]
    sets["mechanism"] = [dict(key=f"{r['population']}|{r['R']}|{VID[r['vantage']]}", population=r["population"], R=r["R"],
                              vantage=r["vantage"], on=r["on"], off=r["off"], diff=r["diff"], lo=r["lo"], hi=r["hi"],
                              relative=r["relative"]) for r in out["mechanism"]]
    names = dict(all="All devices", high_tertile="High tertile", top_decile="Top decile", top5="Top 5%", top1="Top 1%",
                 other95="The other 95%", sessions="Sessions", no_sessions="No sessions")
    sets["tail"] = [dict(key=f"{r['cell']}|{r['R']}|{k}", cell=r["cell"], label=LABEL[r["cell"]], R=r["R"], group=k, group_label=names[k],
                         rate=v["rate"], lo=v["lo"], hi=v["hi"], share_right=v["share_right"], share_records=v["share_records"],
                         devices=v["devices"], right=v["right"], decisions=v["decisions"], top1_cut_per_hour=r["cut_top1"],
                         top5_cut_per_hour=r["cut_top5"])
                    for r in out["tail"] for k, v in r.items() if isinstance(v, dict)]
    sets["mech_group"] = [dict(key=f"{r['population']}|{r['R']}|{VID[r['vantage']]}|{GROUP_ID[r['group']]}", population=r["population"],
                               R=r["R"], vantage=r["vantage"], group=GROUP_ID[r["group"]], group_label=r["group"], on=r["on_rate"],
                               off=r["off_rate"], diff=r["diff"], lo=r["lo"], hi=r["hi"]) for r in out["mechanism_by_group"]]
    sets["exposure"] = [dict(key=f"{r['cell']}|{r['R']}|{VID[r['vantage']]}", cell=r["cell"], label=LABEL[r["cell"]], R=r["R"],
                             vantage=r["vantage"], devices=r["devices"], named=r["devices_named"],
                             share_devices_named=r["devices_named"] / r["devices"], top1_share_right=r["share_right_top1"],
                             devices_10_records=r["devices_min_records"], share_named_half=r["share_half_or_more"])
                        for r in out["exposure"]]
    sets["insiders"] = [dict(key=f"{r['cell']}|{r['R']}", cell=r["cell"], label=LABEL[r["cell"]], R=r["R"], best=r["best"],
                             best_rate=r["best_rate"], passive=r["passive"], gain=r["gain"], ratio=r["ratio"],
                             apart="yes" if r["apart"] else "no") for r in out["insiders"]]
    sets["confidence"] = [dict(key=f"{r['cell']}|{r['R']}|{VID[r['vantage']]}", cell=r["cell"], label=LABEL[r["cell"]], R=r["R"],
                               vantage=r["vantage"], auc=r["auc"]) for r in out["confidence"]]
    sets["cover"] = [dict(key=f"{r['R']}|{GROUP_ID[r['group']]}", R=r["R"], group=GROUP_ID[r["group"]], group_label=r["group"],
                          real_per_hour=r["records_per_hour"], decoys_per_hour=r["decoy_records_per_hour"], decoy_share=r["decoy_share"])
                     for r in out["cover"]]
    sets["traffic"] = [dict(key=f"{r['population']}|{r['R']}|{'real' if r['group'] == 'real devices' else 'fill'}", **r,
                            packet_ratio=r["packets_on"] / r["packets_off"], decoy_record_share=r["decoys_on"] / r["records_on"])
                       for r in out["traffic"]]
    pct = ("rate", "lo", "hi", "chance", "on", "off", "diff", "relative", "share_right", "share_records", "share_devices_named",
           "top1_share_right", "share_named_half", "best_rate", "passive", "gain", "decoy_share", "decoy_record_share")
    for name, rows in sets.items():                   # rates, shares and differences in percent (points for differences)
        rows = [{k: (100 * v if k in pct and isinstance(v, (int, float)) and v is not None else v) for k, v in r.items()} for r in rows]
        (folder / f"{name}.json").write_text(json.dumps(clean(dict(rows=rows, meta=meta)), allow_nan=False))
    return sets


if __name__ == "__main__":
    import sys
    res = main()
    if len(sys.argv) > 2 and sys.argv[1] == "--page":
        page_datasets(res, sys.argv[2])
