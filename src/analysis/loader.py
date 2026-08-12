import pandas as pd
from .config import MASTER_V4_PATH

def load_v4_dataset():
    if not MASTER_V4_PATH.exists():
        raise FileNotFoundError(f"V4.1 CSV not found at {MASTER_V4_PATH}")
    
    df = pd.read_csv(MASTER_V4_PATH, low_memory=False)
    print(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns.")
    return df
