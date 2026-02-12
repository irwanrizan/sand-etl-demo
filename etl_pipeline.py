import pandas as pd

def run_etl():
    print("Starting ETL pipeline..,")

    # fake demo data
    df = pd.DataFrame({
        "sensor_id": [1,2,3],
        "temperature": [72,75,70]
    })

    print("Processed data:")
    print(df)

if __name__ == "__main__":
    run_etl()