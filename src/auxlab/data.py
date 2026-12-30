"""Load raw CSVs, clean copies, and write processed files.

Raw files in data/raw/ are never modified.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"

UNKNOWN = "unknown"
FILL_UNKNOWN_COLS = ["mix", "remixer", "record_label", "genre", "genre_source"]


def snapshot_raw(processed_dir: Path = PROCESSED_DIR) -> Path:
    """Copy the original CSVs into processed/raw_copies/ and return that folder."""
    copy_dir = processed_dir / "raw_copies"
    copy_dir.mkdir(parents=True, exist_ok=True)
    for name in ("tracks.csv", "features.csv"):
        src = RAW_DIR / name
        dst = copy_dir / name
        shutil.copy2(src, dst)
    return copy_dir


def load_raw_copies(copy_dir: Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load the copied CSVs, never the live raw files."""
    if copy_dir is None:
        copy_dir = snapshot_raw()
    tracks = pd.read_csv(copy_dir / "tracks.csv")
    features = pd.read_csv(copy_dir / "features.csv")
    return tracks.copy(), features.copy()


def clean_catalog(
    tracks: pd.DataFrame, features: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return cleaned track, feature, and joined catalog copies."""
    tracks = tracks.copy()
    features = features.copy()

    tracks = tracks.drop_duplicates(subset=["track_id"], keep="first")
    features = features.drop_duplicates(subset=["track_id"], keep="first")

    catalog = tracks.merge(features, on="track_id", how="inner")

    catalog["_mix_key"] = catalog["mix"].fillna("")
    catalog["_prefer_library_a"] = (catalog["source"] == "library_A").astype(int)
    catalog["_has_key"] = catalog["mik_key_camelot"].notna().astype(int)
    catalog["_confidence"] = catalog["harmoniq_confidence"].fillna(-1)
    catalog = catalog.sort_values(
        ["_prefer_library_a", "_has_key", "_confidence"],
        ascending=False,
    )
    catalog = catalog.drop_duplicates(subset=["artist", "title", "_mix_key"], keep="first")

    for col in FILL_UNKNOWN_COLS:
        catalog[col] = catalog[col].fillna(UNKNOWN)

    catalog["has_mik_key"] = catalog["mik_key_camelot"].notna()
    catalog["has_bpm"] = catalog["mik_bpm"].notna()
    catalog["has_genre"] = catalog["genre"].ne(UNKNOWN)

    catalog = catalog.drop(columns=["_mix_key", "_prefer_library_a", "_has_key", "_confidence"])
    catalog = catalog.sort_values("track_id").reset_index(drop=True)

    feature_cols = [c for c in features.columns if c != "track_id"]
    clean_tracks = catalog[tracks.columns.tolist() + ["has_mik_key", "has_bpm", "has_genre"]].copy()
    clean_features = catalog[["track_id", *feature_cols]].copy()
    return clean_tracks, clean_features, catalog


def write_processed(
    tracks: pd.DataFrame,
    features: pd.DataFrame,
    catalog: pd.DataFrame,
    processed_dir: Path = PROCESSED_DIR,
) -> None:
    """Write cleaned copies. Never writes into data/raw/."""
    processed_dir.mkdir(parents=True, exist_ok=True)
    tracks.to_csv(processed_dir / "tracks_clean.csv", index=False)
    features.to_csv(processed_dir / "features_clean.csv", index=False)
    catalog.to_csv(processed_dir / "catalog_clean.csv", index=False)


def build_processed_dataset() -> pd.DataFrame:
    """Snapshot raw CSVs, clean the copies, and write processed outputs."""
    copy_dir = snapshot_raw()
    tracks, features = load_raw_copies(copy_dir)
    clean_tracks, clean_features, catalog = clean_catalog(tracks, features)
    write_processed(clean_tracks, clean_features, catalog)
    return catalog
