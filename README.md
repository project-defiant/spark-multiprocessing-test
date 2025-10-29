# pyspark with multiprocessing

This repository attempts to visualize that if one attempts to 
ruun pyspark by running `SparkSession.builder.getOrCreate()` from 
multiple processes, each process will spawn a **separate** JVM.

## running

```
uv sync
uv run multi.py

```

You can check the jobs running via the spark UI `localhost:4040` by default for the main session object

> [!NOTE]
> In case of submitting multiple spark jobs to a single cluster (or session) I recommend using `ThreadPoolExecutor` instead.


