# Swiss Wind & Precipitation Analysis

**Does wind direction predict how much it rains in Switzerland?**

An exploratory data analysis on ~15 years of hourly MeteoSwiss weather observations, with a focused look at the Valais canton — where valley vs. mountain stations show strikingly different precipitation patterns.

Full analysis: [`analysis.ipynb`](./analysis.ipynb)

## Highlights

- **Data**: hourly observations from MeteoSwiss stations (Polars LazyFrame, ~370 MB parquet cached locally)
- **Variables**: wind direction (`dkl010h0`, degrees) and precipitation (`rre150h0`, mm/hour)
- **Method**: cleaning → categorisation (N/E/S/W) → group-level aggregation → ANOVA + t-tests → station-level breakdown → altitude join
- **Stack**: Polars, matplotlib, seaborn, scipy

## Key findings

1. **Wind direction matters.** ANOVA across the four cardinal directions returns a vanishingly small p-value — the differences in mean precipitation per direction are statistically significant.
2. **North vs. South split in Valais.** A targeted t-test on Valais (VS canton) shows north-wind precipitation differs significantly from south-wind precipitation, consistent with Alpine foehn dynamics.
3. **Altitude amplifies the effect.** Splitting Valais stations into Valley (<1000 m) vs. Mountain (≥1000 m) bins reveals that mountain stations receive far more total precipitation and respond more strongly to specific wind directions.
4. **Dominant direction varies by station.** No single wind direction dominates everywhere — local topography reshapes the picture station-by-station.

## Repo layout

```
analysis.ipynb          # the full analysis, with embedded outputs and plots
data.py                 # downloads & caches the MeteoSwiss parquet from S3
station_metadata.csv    # station metadata (canton, altitude, coordinates)
pyproject.toml          # dependencies
```

## Running it locally

```bash
# 1. install deps (uv recommended)
uv sync         # or: pip install -e .

# 2. open the notebook
jupyter notebook analysis.ipynb
```

The first cell that calls `get_meteosuisse_data()` will download and cache the parquet under `data/` (~370 MB).

> **Note on data access:** the original parquet lives in a Switch (Swiss academic cloud) S3 bucket and was accessed via a course-specific credentialed profile (`302-read-only`). If you don't have that profile configured, the cached outputs in `analysis.ipynb` still let you read the full analysis end-to-end without re-running it.

## Context

This was originally written as a coursework exercise; I extracted and polished it as a standalone portfolio piece because the analytical pattern (categorising a circular variable, group-level aggregation, ANOVA + targeted t-tests, joining station metadata for a topographical lens) is a useful template for any geospatial-meteorological question.
