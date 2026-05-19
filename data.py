import s3fs
import pyarrow as pa
import pyarrow.dataset as ds
import os
import polars as pl

ENDPOINT_URL = "https://zhw-a.s3.cloud.switch.ch"
BUCKET_NAME = "302-data"
DATA_PATH = "data"


def get_meteosuisse_data() -> pl.LazyFrame:
    """Download the MeteoSwiss data from S3 and load it as a Polars LazyFrame.
    
    Data is cached locally in the `data/` directory.

    Returns:
        A Polars LazyFrame containing the MeteoSwiss data.
    """
    if not os.path.exists(os.path.join(DATA_PATH, "meteosuisse.parquet")):
        s3 = s3fs.S3FileSystem(
            client_kwargs={"endpoint_url": ENDPOINT_URL},
            config_kwargs={"s3": {"addressing_style": "path"}},
            profile="302-read-only",
        )

        # Define the partitioning schema
        partitioning = ds.partitioning(
            pa.schema(
                [("year", pa.int32()), ("month", pa.int32()), ("stn", pa.string())]
            ),
            flavor="hive",
        )

        # Create the dataset
        dset = ds.dataset(
            f"{BUCKET_NAME}/meteosuisse.parquet/",
            filesystem=s3,
            format="parquet",
            partitioning=partitioning,
        )

        os.makedirs(DATA_PATH, exist_ok=True)
        ds.write_dataset(
            dset,
            os.path.join(DATA_PATH, "meteosuisse.parquet"),
            format="parquet",
            partitioning=partitioning,
        )

    return pl.scan_parquet(os.path.join(DATA_PATH, "meteosuisse.parquet"))
