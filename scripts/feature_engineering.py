import pandas as pd
import os

def feature_engineer(input_path, output_path):
    """
    Simulates feature engineering process.
    """
    print(f"Performing feature engineering on data from {input_path}")
    df = pd.read_csv(input_path)

    # Example feature engineering: create a new feature
    df["feature3"] = df["feature1"] * df["feature2"]
    df["feature4"] = df["feature1"] + df["feature2"]

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Feature engineered data saved to {output_path}")

if __name__ == "__main__":
    feature_engineer("data/processed_data.csv", "data/featured_data.csv")
