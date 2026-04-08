import pandas as pd
import os

def ingest_data(source_path, destination_path):
    """
    Simulates data ingestion from a source to a processed data store.
    """
    print(f"Ingesting data from {source_path} to {destination_path}")
    # In a real scenario, this would involve connecting to a database, API, or data lake
    # For demonstration, we create a dummy CSV file.
    data = {
        'feature1': [1, 2, 3, 4, 5],
        'feature2': [10, 20, 30, 40, 50],
        'target': [0, 1, 0, 1, 0]
    }
    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(destination_path), exist_ok=True)
    df.to_csv(destination_path, index=False)
    print(f"Data ingested and saved to {destination_path}")

if __name__ == "__main__":
    # Create a dummy source file if it doesn't exist
    if not os.path.exists("data/raw_data.csv"):
        os.makedirs("data", exist_ok=True)
        dummy_data = {
            'col1': [1, 2, 3],
            'col2': ['A', 'B', 'C']
        }
        pd.DataFrame(dummy_data).to_csv("data/raw_data.csv", index=False)

    ingest_data("data/raw_data.csv", "data/processed_data.csv")
