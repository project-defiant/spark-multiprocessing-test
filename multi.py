# Run test to see if pyspark calls the same jvm instance in every process
import multiprocessing

from pyspark.sql import SparkSession

g = SparkSession.builder.getOrCreate()
df = g.createDataFrame(
    [
        ("A",),
        ("B",),
    ],
    schema="A STRING",
)
df.show()


def get_session(x):
    spark = SparkSession.builder.getOrCreate()
    spark_id = spark.sparkContext.applicationId

    df = spark.createDataFrame(
        [
            ("A",),
            ("B",),
        ],
        schema="A STRING",
    )
    df.show()
    print(f"Process: {x}, Session ID: {spark_id}")
    return (spark_id, x)


def pool_handler():
    pool = multiprocessing.Pool(processes=8)
    pool.map(get_session, range(8))


if __name__ == "__main__":
    pool_handler()
