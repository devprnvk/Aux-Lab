# Data findings

## Rows and joins

- `tracks.csv`: 7,757 rows, 22 columns. `features.csv`: 7,706 rows, 73 columns (`track_id` + 72 features).
- `track_id` is unique in both files.
- Every feature row joins to a track. 51 tracks have no feature row (6 from `library_A`, 45 from `library_B`).
- Those 51 tracks are also missing every Harmoniq field, so they likely had no usable audio. Inner join on `track_id` is the usable modeling table: 7,706 rows.

## Missing values

- All 72 feature columns are complete.
- `mik_bpm` is not complete: 103 tracks missing (1.3%). Observed BPM range is 83–156, median 124.
- `mik_key` / `mik_key_camelot` missing on 132 tracks. Harmoniq key fields missing on 51 tracks.
- `library_B` is missing `year`, `isrc`, `duration_s`, and `mik_energy` on every row. Those fields exist only for `library_A`, and even there `isrc` and `year` are often empty.
- Other sparse metadata: `remixer` ~76%, `mix` ~27%, `record_label` ~23%.

## Duplicate tracks

- `track_id` does not identify a unique recording across the two libraries.
- 782 artist+title groups use more than one `track_id`. Some of those are different mixes.
- 567 artist+title+mix groups appear in both `library_A` and `library_B` (usually as a pair of ids). In at least some of those pairs the 72 feature values are identical.
- A library-based train/test split can leak the same recording unless cross-library duplicates are removed or grouped.

## Key labels

- Both Mixed In Key and Harmoniq are heavily minor-key. All 12 major keys are rare; several Harmoniq major labels have fewer than 10 tracks.
- Where both Camelot labels exist (7,621 tracks), exact agreement is 84.9%.
- Agreement is similar by library: `library_A` 84.5%, `library_B` 85.0%.
- The provided `key_agreement` column matches exact Camelot equality: `exact` = 6,472. The rest are musical near-misses, mostly `fifth` (759).
- Exact agreement rises with `harmoniq_confidence`: about 51% at confidence ≤60, about 98% above 95.

## Leakage risks

- The 72 features are 12 `chroma_*`, 12 `bass_chroma_*`, 24 `profile_*`, and 24 `cnn_*`.
- `cnn_*` rows sum to ~1 and look like a 24-class key model. CNN argmax matches `harmoniq_key` on 87.5% of joined tracks. These columns are the main leakage risk if the target is Harmoniq, and they still leak another key model's opinion if the target is Mixed In Key.
- `profile_*` scores also sum to ~1 and match Harmoniq less often (70.9%). Treat them as derived key features, not raw audio.
- Chroma and bass chroma are closer to raw audio features and are the safer starting point for a key classifier.
- `harmoniq_confidence`, `harmoniq_key`, `harmoniq_second_key_camelot`, and `key_agreement` are label-side fields, not inputs for a Mixed In Key model.

## Feature relationships

- The 72-feature correlation heatmap has four blocks: chroma, bass chroma, key profiles, and CNN scores.
- Within-block correlations are stronger than cross-block correlations. CNN columns behave like a peaked key classifier.

## Extra questions for the copilot

- When Harmoniq disagrees with Mixed In Key, the second Harmoniq key matches Mixed In Key about 60% of the time. Using either the first or second Harmoniq key raises agreement to about 94%.
- A typical keyed track has hundreds of Camelot-compatible partners, and still hundreds inside a ±2 BPM window. Only a handful of tracks have zero partners in that tight window.
- Chroma nearest neighbors share the exact Mixed In Key label about 71% of the time and are Camelot-compatible about 89% of the time, versus about 9% / 27% for a random pair.

## Cleaning copies

- Raw CSVs in `data/raw/` stay frozen. Cleaning reads copies in `data/processed/raw_copies/` and writes `tracks_clean.csv`, `features_clean.csv`, and `catalog_clean.csv`.
- Cleaning inner-joins on `track_id`, drops cross-library duplicate artist+title+mix rows (preferring `library_A`), fills sparse text fields with `unknown`, and keeps missing key/BPM as flags.
- Cleaned catalog: 7,136 rows. Do not drop rows just because `year`, `isrc`, `duration_s`, or `mik_energy` are missing; that would delete `library_B`.

## Decisions for the next step

- Build on the cleaned catalog copies, not the raw CSVs.
- Deduplicate or group cross-library copies before any evaluation split. Do not assume `library_A` vs `library_B` is leakage-free.
- Start key classification from chroma features; keep `cnn_*` out of the baseline.
- Report accuracy as agreement with Mixed In Key, and break results out by key rarity and Harmoniq confidence.
- Use Harmoniq's second key and confidence when explaining uncertain matches.
- BPM retrieval must tolerate missing tempos. Do not plan features that need duration or energy for `library_B`.
