"""D-47: pooled baseline on FIT/VAL. Usage: python notebooks/run_pooled.py"""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from phishresearch.common import Paths, load_yaml
from phishresearch.extensions.pooled import run_pooled

cfg = load_yaml(ROOT / "configs/protocol.yaml")
print(run_pooled(Paths.from_config(cfg, ROOT), cfg))
