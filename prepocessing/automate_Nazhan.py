import pandas as pd
from pathlib import Path

def preprocess_data(input_path, output_path):
    df = pd.read_csv(input_path)

    # Timestamp processing
    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        utc=True,
        errors="coerce"
    )
    df["timestamp_local"] = df["timestamp"].dt.tz_convert("Asia/Jakarta")

    # Feature engineering
    df["hour"] = df["timestamp_local"].dt.hour

    # Duration transformation
    df["duration_sec"] = df["duration_ms"] / 1000

    # Handle missing values
    df["track_name"] = df["track_name"].fillna("UNKNOWN")
    df["artist"] = df["artist"].fillna("UNKNOWN")
    df["album"] = df["album"].fillna("UNKNOWN")
    df["track_uri"] = df["track_uri"].fillna("UNKNOWN")

    # Filter invalid data
    df = df[df["duration_ms"] > 0]
    df = df[df["track_uri"] != "UNKNOWN"]

    df.reset_index(drop=True, inplace=True)
    df.to_csv(output_path, index=False)

    return df


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    raw_dir = base_dir / "namadataset_raw"
    input_file = raw_dir / "listening_history.csv"
    if not input_file.exists():
        # Fallback to the raw file name used in this project.
        input_file = raw_dir / "listening_history_raw.csv"
    if not input_file.exists():
        raise FileNotFoundError(
            f"Missing input file. Expected {raw_dir / 'listening_history.csv'} "
            f"or {raw_dir / 'listening_history_raw.csv'}."
        )
    output_file = Path(__file__).resolve().parent / "listening_history_preprocessed.csv"

    preprocess_data(input_file, output_file)
    print("Preprocessing selesai")


