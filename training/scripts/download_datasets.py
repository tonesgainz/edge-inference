#!/usr/bin/env python3
"""Prepare raw dataset folders and check manually downloaded datasets.

Nothing is downloaded automatically. Place Kaggle ZIPs in datasets/raw/kaggle/
and YOLO-format datasets in datasets/raw/custom/<name>/.

Usage:
    python scripts/download_datasets.py
    python scripts/download_datasets.py --config config/dataset_config.yaml
"""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

# Make utils importable when running from training/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.paths import DATASETS_DIR, CONFIG_DIR, ensure_dirs
from utils.yaml_io import load_yaml

log = logging.getLogger(__name__)

RAW_DIR = DATASETS_DIR / "raw"


def check_kaggle_datasets(cfg: dict) -> None:
    """Print instructions for any Kaggle datasets that need manual download."""
    kaggle_entries = cfg.get("kaggle", {}).get("datasets", [])
    if not kaggle_entries:
        return

    kaggle_raw = RAW_DIR / "kaggle"
    missing = []
    for entry in kaggle_entries:
        zip_name = entry.get("expected_zip")
        if zip_name and not (kaggle_raw / zip_name).exists():
            missing.append((entry["name"], zip_name))

    if missing:
        log.warning("The following Kaggle datasets are not present and must be downloaded manually:")
        for name, zip_name in missing:
            log.warning("  %s → place %s in %s", name, zip_name, kaggle_raw)
        log.warning(
            "Download from Kaggle and place ZIPs in %s, then run merge_datasets.py", kaggle_raw
        )
    else:
        log.info("All expected Kaggle ZIPs are present in %s", kaggle_raw)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Check manually downloaded IntelFactor training datasets")
    p.add_argument(
        "--config",
        default=str(CONFIG_DIR / "dataset_config.yaml"),
        help="Path to dataset_config.yaml",
    )
    p.add_argument(
        "--skip-kaggle",
        action="store_true",
        help="Skip Kaggle check step",
    )
    p.add_argument("--verbose", "-v", action="store_true")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )

    cfg = load_yaml(args.config)
    ensure_dirs(RAW_DIR / "kaggle", RAW_DIR / "custom")

    if not args.skip_kaggle:
        check_kaggle_datasets(cfg)

    log.info("Download step complete. Run merge_datasets.py next.")


if __name__ == "__main__":
    main()
