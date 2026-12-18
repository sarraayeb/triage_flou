import pandas as pd
import numpy as np

def load_and_clean(path='train.csv'):
    df = pd.read_csv(path)

    # 1. Pain score: -1 means "not recorded"
    df['pain_score'] = df['pain_score'].replace(-1, np.nan)

    # 2. Drop rows missing target
    df = df.dropna(subset=['triage_acuity'])

    # 3. Few missing -> drop (temperature)
    df = df.dropna(subset=['temperature_c'])

    # 4. Many missing -> fill with median
    for col in ['pain_score', 'respiratory_rate', 'spo2',
                'systolic_bp', 'gcs_total', 'heart_rate']:
        df[col] = df[col].fillna(df[col].median())

    # 5. Remove impossible BP / pulse pressure
    df = df[df['systolic_bp'].between(50, 250)]
    df = df[df['diastolic_bp'].between(20, 150)]
    df['pulse_pressure'] = df['pulse_pressure'].clip(lower=0)

    # 6. Clip SpO2 and age
    df['spo2'] = df['spo2'].clip(50, 100)
    df['age'] = df['age'].clip(0, 110)

    df = df.reset_index(drop=True)
    return df