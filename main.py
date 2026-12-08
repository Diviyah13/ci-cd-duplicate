import pandas as pd

def load_and_process_data(
    filepath="data/dataset.csv",
    output_path="data/processed_dataset.csv"
):
    df = pd.read_csv(filepath)
    print(f"Original shape: {df.shape}")

    df = df.drop_duplicates()
    print(f"Cleaned shape: {df.shape}")

    df.to_csv(output_path, index=False)
    return df

if __name__ == "__main__":
    load_and_process_data()
