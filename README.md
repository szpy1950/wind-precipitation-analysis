# Swiss Wind & Precipitation Analysis

Does wind direction predict how much it rains in Switzerland? This repo is an exploratory analysis of about 15 years of hourly MeteoSwiss observations, with a closer look at the Valais canton, where valley and mountain stations behave very differently.

![Total Valais precipitation by wind direction, split by station altitude](./assets/valais_valley_vs_mountain.png)

*Valley stations are West-dominated (prevailing westerlies hitting the Alpine foothills). Mountain stations get rain from every direction, with East leading.*

The full write-up with plots is in [`analysis.ipynb`](./analysis.ipynb).

## What's in here

* Hourly observations from MeteoSwiss stations, read as a Polars LazyFrame from a roughly 370 MB parquet that gets cached locally on first run.
* Two variables of interest: wind direction (`dkl010h0`, degrees) and precipitation (`rre150h0`, mm/hour).
* The pipeline: clean, bucket wind direction into N/E/S/W, aggregate per group, run ANOVA and follow-up t-tests, then break it down by station and join altitude metadata.
* Stack: Polars, matplotlib, seaborn, scipy.

## What I found

1. Wind direction matters. ANOVA across the four cardinal directions produces a tiny p-value, so the mean precipitation really does differ by direction.
2. In Valais (VS canton), north-wind precipitation differs significantly from south-wind precipitation. That's consistent with foehn dynamics on either side of the Alps.
3. Altitude amplifies the effect. Splitting Valais stations into valley (<1000 m) and mountain (>=1000 m) bins, mountain stations get far more total rain and react more strongly to specific directions.
4. No single direction dominates everywhere. Local topography reshapes the picture station by station.

## Files

```
analysis.ipynb          full analysis with embedded outputs and plots
data.py                 downloads and caches the MeteoSwiss parquet from S3
station_metadata.csv    canton, altitude, coordinates
pyproject.toml          dependencies
uv.lock                 pinned versions for reproducible installs
```

## Running it

```bash
uv sync
uv run jupyter notebook analysis.ipynb
```

The first call to `get_meteosuisse_data()` will fetch and cache the parquet under `data/` (about 370 MB). Subsequent runs are local.

## A note on data access

The original parquet lives in a Switch (Swiss academic cloud) S3 bucket. I accessed it through a course-specific credentialed profile (`302-read-only`). If you don't have that profile set up, the cached outputs already saved inside `analysis.ipynb` let you read the whole thing without re-running anything.

## Background

Originally written for a course. I came back to it because the valley/mountain split in Valais turned out more interesting than the canton-level story I'd handed in.
