"""Post-hoc descriptive numbers for the corrected manuscript and slides (D-46).

Reads saved, verified artefacts only (no fitting, no TEST labels) and writes
manuscript/corrected/generated/review_macros.tex, review_provenance.csv, tab_swap.tex, fig_f1.pdf.

Usage: python notebooks/build_review_macros.py
"""
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from phishresearch import nbviz, reporting
from phishresearch.common import Paths, load_yaml, read_json
from phishresearch.extensions.dagafs import latest_dagafs
from phishresearch.features import FEATURE_NAMES
from phishresearch.freeze import verify_freeze


def tt(ids):
    return ", ".join(r"\texttt{%s}" % FEATURE_NAMES[f].replace("_", r"\_") for f in ids) or "none"


def main():
    paths = Paths.from_config(load_yaml(ROOT / "configs/protocol.yaml"), ROOT)
    verify_freeze(paths.freeze, ROOT)
    out = ROOT / "manuscript/corrected/generated"
    A = paths.analysis
    mac = []

    def add(key, value, prov):
        mac.append((key, value, prov))

    # (a) selector swaps
    sw = nbviz.selector_swaps(paths)
    rows, last = [], None
    for r in sw.itertuples():
        if last and r.source != last:
            rows.append(r"\midrule")
        last = r.source
        rows.append(f"{r.source} & {r.seed} & {tt(r.stable_only)} & {tt(r.mean_only)} & {r.delta_rf:+.3f} & {r.delta_lgbm:+.3f} " + r"\\")
    head = [r"\begin{tabular}{llllcc}", r"\toprule",
            r"Source & Seed & STABLE-PI only & MEAN-PI only & $\Delta$F1 RF & $\Delta$F1 LGBM \\", r"\midrule"]
    (out / "tab_swap.tex").write_text("\n".join(head + rows + [r"\bottomrule", r"\end{tabular}"]) + "\n", encoding="utf-8")
    add("rvMaxSwap", str(int(max(max(len(a), len(b)) for a, b in zip(sw.stable_only, sw.mean_only)))), "bundle metadata feature_ids")

    # (b) trivial all-positive F1 on the target, and what STABLE/MEAN add in F1, AP, MCC (HP -> EBBU)
    s = pd.read_csv(A / "summary.csv")
    s = s[(s.policy == "f1_max") & (s.source == "B") & (s.target == "A")].set_index(["model", "config"])
    p = s.prevalence.iloc[0]
    triv = 2 * p / (1 + p)
    add("rvTrivA", f"{triv:.3f}", "summary.csv prevalence, 2p/(1+p)")
    for m, tag in (("RF", "RF"), ("LGBM", "L")):
        st, me = s.loc[(m, "STABLE_PI@matched")], s.loc[(m, "MEAN_PI@matched")]
        add(f"rvStGap{tag}", f"{st.f1_mean - triv:+.3f}", "summary.csv f1_mean minus trivial")
        add(f"rvMean{tag}", f"{me.f1_mean:.3f}", "summary.csv f1_mean")
        add(f"rvStable{tag}", f"{st.f1_mean:.3f}", "summary.csv f1_mean")
        add(f"rvDAP{tag}", f"{st.average_precision_mean - me.average_precision_mean:+.3f}", "summary.csv AP STABLE-MEAN")
        add(f"rvDMCC{tag}", f"{st.mcc_mean - me.mcc_mean:+.3f}", "summary.csv MCC STABLE-MEAN")

    # (c) domain-group sizes per partition (label-free columns)
    g = nbviz.largest_groups_by_partition(
        pd.read_parquet(paths.processed / "splits.parquet", columns=["dataset_id", "group_id", "partition"]))
    for src, tag in (("EBBU", "A"), ("HP", "B")):
        fit, test = g.loc[(src, "FIT")], g.loc[(src, "TEST")]
        add(f"rvMaxFit{tag}", f"{int(fit.largest):,}", "splits.parquet FIT largest group")
        add(f"rvMaxTest{tag}", f"{int(test.largest):,}", "splits.parquet TEST largest group")
        add(f"rvShareFit{tag}", f"{fit.largest_share_pct:.1f}", "splits.parquet FIT largest group share (%)")

    # (d) latency savings of reduced subsets versus ALL (microseconds per URL)
    b = pd.read_csv(A / "benchmark.csv")

    def savings(threads, batch, stage):
        q = b[(b.threads == threads) & (b.batch == batch) & (b.stage == stage)].set_index(["source", "model", "selector"]).median_us_per_url
        d = q.drop("ALL", level="selector")
        return pd.Series([q.loc[(i[0], i[1], "ALL")] - v for i, v in d.items()], index=d.index)

    ex = savings(4, "batch1024", "extract")
    e2e = savings(4, "batch1024", "end_to_end")
    add("rvBkExtMin", f"{ex.min():.0f}", "benchmark.csv t4 batch1024 extract saving")
    add("rvBkExtMax", f"{ex.max():.0f}", "benchmark.csv t4 batch1024 extract saving")
    add("rvBkPredMed", f"{savings(4, 'batch1024', 'predict').median():.1f}", "benchmark.csv t4 batch1024 predict saving, median")
    add("rvBkEeMin", f"{e2e.min():.0f}", "benchmark.csv t4 batch1024 end_to_end saving")
    add("rvBkEeMax", f"{e2e.max():.0f}", "benchmark.csv t4 batch1024 end_to_end saving")
    k = ("A", "LGBM", "STABLE_PI")
    add("rvOneExt", f"{savings(1, 'batch1', 'extract')[k]:.0f}", "benchmark.csv t1 batch1 A LGBM STABLE extract saving")
    add("rvOneEe", f"{savings(1, 'batch1', 'end_to_end')[k]:.0f}", "benchmark.csv t1 batch1 A LGBM STABLE e2e saving")

    # (e) what separates DA-GAFS from XS-IS at the matched budget
    dg = latest_dagafs(paths)
    ft = pd.read_csv(dg / "features.csv")
    kk = read_json(dg / "results.json")["k"]
    isd, is_ = set(ft.feature[ft.rank_ISD <= kk]), set(ft.feature[ft.rank_IS <= kk])
    add("rvGateOut", tt(sorted(is_ - isd)), "features.csv: kept by XS-IS, dropped by DA-GAFS")
    add("rvGateIn", tt(sorted(isd - is_)), "features.csv: kept by DA-GAFS, dropped by XS-IS")

    # (f) top corrected-SHAP features of the seed-17 ALL models; both classifiers must agree
    shap = nbviz.verify_shap_correction(paths, verify_freeze(paths.freeze, ROOT))[0]
    ss = pd.read_csv(shap / "shap_summary.csv").set_index(["bundle_id", "cohort"]).top10.str.split()
    for src, kk_ in (("A", 37), ("B", 37)):
        for cohort, tag, n in (("source", "Src", 3), ("target", "Tgt", 1)):
            top = [ss[(f"{src}-{m}-ALL-k{kk_}-s17", cohort)][:n] for m in ("RF", "LGBM")]
            if set(top[0]) != set(top[1]):
                raise RuntimeError("RF and LightGBM top features differ; rewrite the RQ4 sentence")
            add(f"rvShap{tag}{src}", tt(top[1]), "corrected shap_summary.csv top10")
    sc = pd.read_csv(shap / "shap_compare.csv")
    add("rvRhoSeedMin", f"{sc[sc.kind == 'seed_stability_source'].spearman.min():.3f}", "corrected shap_compare.csv")

    # (c) D-47: Table IV with prevalence-normalised F1 and FPR at the F1-max threshold, all-phishing reference rows
    sm = pd.read_csv(A / "summary.csv", dtype={"k_per_seed": str})
    ci = pd.read_csv(A / "config_ci.csv")
    f1m = sm[sm.policy == "f1_max"].merge(ci, on=["source", "target", "model", "config"], how="left")
    lo = sm[sm.policy == "fpr_le"].set_index(["source", "target", "model", "config"])
    name = {"A": r"A$\rightarrow$", "B": r"B$\rightarrow$"}
    tl = []
    for src in ("A", "B"):
        for tgt in (src, "B" if src == "A" else "A"):
            p_ = f1m[(f1m.source == src) & (f1m.target == tgt)].prevalence.iloc[0]
            tr = 2 * p_ / (1 + p_)
            tl.append(f"{name[src]}{tgt} & -- & All-phishing & -- & {tr:.3f} & 0.000 & {p_:.3f} & 0.000 & 100 & 1.00 & 100 " + r"\\")
            for model in ("RF", "LGBM"):
                for conf in ("ALL", "MEAN_PI@budget", "STABLE_PI@budget", "MEAN_PI@matched"):
                    r = f1m[(f1m.source == src) & (f1m.target == tgt) & (f1m.model == model) & (f1m.config == conf)]
                    if r.empty:
                        continue
                    r = r.iloc[0]
                    if conf == "MEAN_PI@matched" and r.k_per_seed == f1m[(f1m.source == src) & (f1m.target == tgt) & (f1m.model == model) & (f1m.config == "MEAN_PI@budget")].iloc[0].k_per_seed:
                        continue
                    q = lo.loc[(src, tgt, model, conf)]
                    if conf == "ALL":
                        k_ = f"{src}{tgt}{model}"
                        add(f"rvNorm{k_}", f"{(r.f1_mean - tr) / (1 - tr):.3f}", "summary.csv f1_mean, (F1-2p/(1+p))/(1-2p/(1+p))")
                        add(f"rvMcc{k_}", f"{r.mcc_mean:.3f}", "summary.csv f1_max mcc_mean")
                        add(f"rvFpr{k_}", f"{100 * r.fpr_mean:.1f}", "summary.csv f1_max fpr_mean (%)")
                    tl.append(f"{name[src]}{tgt} & {model} & {reporting.CONF_LABEL[conf]} & {r.k_per_seed.replace(' ', '/')} & "
                              f"{r.f1_mean:.3f} [{r.ci_low:.3f}, {r.ci_high:.3f}] & {(r.f1_mean - tr) / (1 - tr):.3f} & {r.average_precision_mean:.3f} & "
                              f"{r.mcc_mean:.3f} & {100 * r.fpr_mean:.1f} & {q.recall_mean:.3f} & {100 * q.fpr_mean:.1f} " + r"\\")
            tl.append(r"\midrule")
    tl.pop()
    head = (r"\begin{tabular}{lllcccccccc}" + "\n" + r"\toprule" + "\n"
            r"Cell & Model & Features & $k$ & F1 [95\% CI] & F1$_{\mathrm{norm}}$ & AP & MCC & FPR & Rec$_{1\%}$ & FPR$_{1\%}$ \\" + "\n"
            r"\midrule" + "\n")
    (out / "tab_main.tex").write_text(head + "\n".join(tl) + "\n" + r"\bottomrule" + "\n" + r"\end{tabular}" + "\n", encoding="utf-8")

    # (d) D-47: pooled-training baseline rows for the DA-GAFS table (FIT/VAL only)
    from phishresearch.extensions.analysis import latest_run
    pm = pd.read_csv(latest_run(paths, "pooled") / "metrics.csv").groupby(["target", "model"]).mean(numeric_only=True)
    prow = []
    for m, lab in (("RF", "RF"), ("LGBM", "LightGBM")):
        a, b = pm.loc[("A", m)], pm.loc[("B", m)]
        prow.append(lab + r" pooled FIT EBBU+HP$^\ddagger$ & 37 & -- & " + f"{a.f1:.3f} & {b.f1:.3f} & {b.ap:.3f} & {b.f1:.3f} & {a.f1:.3f} & {a.ap:.3f} " + r"\\")
        for t, tag in (("A", "Ebbu"), ("B", "Hp")):
            add(f"rvPool{m}{tag}F1", f"{pm.loc[(t, m)].f1:.3f}", "pooled/metrics.csv target-VAL F1, mean of seeds")
            add(f"rvPool{m}{tag}Mcc", f"{pm.loc[(t, m)].mcc:.3f}", "pooled/metrics.csv target-VAL MCC")
    dg = paths.root / "manuscript/corrected/generated/tab_dagafs.tex"
    txt = "\n".join(x for x in dg.read_text(encoding="utf-8").split("\n") if "pooled FIT" not in x)   # idempotent
    txt = txt.replace("\\midrule\n\\midrule\n", "\\midrule\n")
    mark = "\\midrule\nC5 choice"
    assert mark in txt
    dg.write_text(txt.replace(mark, "\\midrule\n" + "\n".join(prow) + "\n\\midrule\nC5 choice", 1), encoding="utf-8")

    lines = ["% AUTO-GENERATED by notebooks/build_review_macros.py (D-46) - do not edit", r"\makeatletter"]
    lines += [r"\@namedef{r@" + key + "}{" + v + "}" for key, v, _ in mac] + [r"\makeatother"]
    (out / "review_macros.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    pd.DataFrame(mac, columns=["key", "value", "provenance"]).to_csv(out / "review_provenance.csv", index=False)

    # Fig. 1 without in-bar value labels (values are in the main table); same fonts as the paper
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    reporting._style(plt)
    plt.rcParams.update({"font.serif": ["Times New Roman", "STIXGeneral"], "mathtext.fontset": "stix"})
    reporting._fig_f1(plt, nbviz.main_frame(A), out)
    for key, v, _ in mac:
        print(f"{key:12s} {v}")


if __name__ == "__main__":
    main()
