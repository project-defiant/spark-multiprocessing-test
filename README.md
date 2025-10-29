# pyspark with multiprocessing

This repository attempts to visualize that if one attempts to 
ruun pyspark by running `SparkSession.builder.getOrCreate()` from 
multiple processes, each process will spawn a **separate** JVM.

## running

```
uv sync
uv run multi.py

```
```
