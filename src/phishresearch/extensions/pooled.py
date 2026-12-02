"""Pooled-training baseline (D-47). Exploratory, FIT/VAL only; TEST is never loaded.

RF/LightGBM on all 37 features, fitted on FIT(EBBU) + FIT(HP), threshold f1_max on pooled VAL,
measured on each collection's VAL. Same VAL as the DA-GAFS (D-41) transfer numbers.
"""
from __future__ import annotations

import datetime as dt
import uuid

import pandas as pd

from ..common import Paths, effective_threads, sha256_file, write_json
from ..features import FEATURE_IDS
from ..freeze import verify_freeze
from ..models import MODELS, fit_model
from ..prepare import load_dev
from ..thresholds import choose_threshold
from .analysis import _metrics


def run_pooled(paths: Paths, cfg: dict):
    frozen = verify_freeze(paths.freeze, paths.root)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    out = paths.artifacts / "extensions" / "pooled" / f"run_{stamp}_{uuid.uuid4().hex[:8]}"
    out.mkdir(parents=True)
    manifest = {"status": "running", "decision": "D-47", "research_status": "exploratory extension of frozen v1",
                "parent_freeze_hash": frozen["freeze_hash"], "partitions_used": ["FIT", "VAL"],
                "test_features_read": False, "test_labels_read": False, "dataset_urls_opened": False,
                "code_sha256": {"pkg/extensions/pooled.py": sha256_file(__file__)}}
    write_json(out / "manifest.json", manifest)
    try:
        threads, f = effective_threads(cfg), list(FEATURE_IDS)
        d = {s: {p: load_dev(paths, s, p) for p in ("FIT", "VAL")} for s in ("A", "B")}
        fit, val = pd.concat([d["A"]["FIT"], d["B"]["FIT"]]), pd.concat([d["A"]["VAL"], d["B"]["VAL"]])
        yf, yv = fit.label.to_numpy().astype(int), val.label.to_numpy().astype(int)
        rows = []
        for model in MODELS:
            for seed in cfg["models"]["seeds"]:
                b = fit_model(model, fit[f], yf, seed, cfg, threads)
                thr = choose_threshold(yv, b.score(val[f]), "f1_max")["threshold"]
                for s in ("A", "B"):
                    y = d[s]["VAL"].label.to_numpy().astype(int)
                    rows.append({"target": s, "model": model, "seed": seed, "config": f"{model}-POOLED",
                                 **_metrics(y, b.score(d[s]["VAL"][f]), thr)})
        pd.DataFrame(rows).to_csv(out / "metrics.csv", index=False)
        verify_freeze(paths.freeze, paths.root)
        manifest.update(status="passed", output_sha256={"metrics.csv": sha256_file(out / "metrics.csv")})
        write_json(out / "manifest.json", manifest)
        write_json(out.parent / "latest.json", {"artifact": out.relative_to(paths.root).as_posix(),
                                                 "manifest_sha256": sha256_file(out / "manifest.json")})
    except Exception as exc:          # failed runs are kept (AGENTS.md rule 4)
        manifest.update(status="failed", error=str(exc))
        write_json(out / "manifest.json", manifest)
        raise
    return out
