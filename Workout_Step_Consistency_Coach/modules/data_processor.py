import pandas as pd

REQUIRED_COLUMNS = ["week", "steps", "workout_days", "workout_minutes"]
NUMERIC_COLUMNS = ["steps", "workout_days", "workout_minutes"]

def process_csv(source):
    """Read and validate a weekly fitness CSV from a path or uploaded file."""
    df = pd.read_csv(source)
    df.columns = [str(col).strip().lower() for col in df.columns]

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))

    df = df[REQUIRED_COLUMNS].copy()
    if df.empty:
        raise ValueError("The CSV has no data rows.")

    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if df[NUMERIC_COLUMNS].isnull().any().any():
        raise ValueError("Numeric columns contain blank or non-numeric values.")
    if (df[NUMERIC_COLUMNS] < 0).any().any():
        raise ValueError("Steps, workout days, and workout minutes cannot be negative.")
    if (df["workout_days"] > 7).any():
        raise ValueError("workout_days must be between 0 and 7.")
    if (df["workout_days"] % 1 != 0).any() or (df["steps"] % 1 != 0).any():
        raise ValueError("Steps and workout_days must be whole numbers.")
    if df["week"].isnull().any() or (df["week"].astype(str).str.strip() == "").any():
        raise ValueError("Every row must have a week label.")

    df["week"] = df["week"].astype(str)
    for col in ["steps", "workout_days", "workout_minutes"]:
        df[col] = df[col].astype(int)

    if df["week"].duplicated().any():
        raise ValueError("Week labels must be unique.")
    return df.reset_index(drop=True)

def load_sample_data():
    return process_csv("data/sample_fitness.csv")
