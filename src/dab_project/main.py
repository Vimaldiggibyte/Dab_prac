
import argparse


def build_table_name(catalog, schema, table):
    return f"{catalog}.{schema}.{table}"


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--catalog", required=True)
    parser.add_argument("--schema", required=True)

    args = parser.parse_args()

    catalog = args.catalog
    schema = args.schema

    table_name = build_table_name(
        catalog, schema, "employees"
    )

    print("Catalog:", catalog)
    print("Schema:", schema)
    print("Table:", table_name)

    from pyspark.sql import SparkSession

    spark = SparkSession.builder.getOrCreate()

    data = [
        (1, "Vimal"),
        (2, "Rahul"),
        (3, "Arun")
    ]

    df = spark.createDataFrame(
        data, ["id", "name"]
    )

    df.write.mode("overwrite").saveAsTable(table_name)

    print("Table created successfully!")


if __name__ == "__main__":
    main()
